#!/usr/bin/env python3
"""AI 新闻归档：把多源新闻按日期抓进仓库，供 Kindle / 其他程序消费。

源类型（写在 sources.json 的 type 字段）：
  rss           标准 RSS/Atom（量子位）
  jiqizhixin    机器之心 JSON 接口（其 RSS 已退役，/rss 会 302 到数据服务页）；
                站点对普通 TLS 指纹有反爬墙，必须走 curl_cffi 伪装 Chrome

规则：
  - 不接任何 LLM：只抓取、抽正文、按日期归档，标题原文照抄，不改写不杜撰。
  - 单源失败不阻断；同一篇文章重复抓取输出一致（按链接 hash 去重），git 提交幂等。

输出：
  data/news/<日期>/<来源>-<标题片段>-<hash>.md   每篇一个文件（人读）
  data/news/manifest.txt                        每行“日期/文件名”（Kindle 老脚本兼容）
  data/news/index.json                          全量索引（机读，字段见 schema/news-index.schema.json）
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional

import feedparser
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "news"
SOURCES_FILE = ROOT / "sources.json"

SCHEMA_VERSION = "1.0"
SCHEMA_URL = (
    "https://raw.githubusercontent.com/Kevinlaptop/ai-news-daily/"
    "main/schema/news-index.schema.json"
)
RAW_BASE = "https://raw.githubusercontent.com/Kevinlaptop/ai-news-daily/main"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
    )
}
TIMEOUT = 20
MAX_BODY = 20000
MIN_FULL_BODY = 200

# 中文媒体统一按东八区落日期，避免 00:00-08:00 发布被算到前一天
CN_TZ = dt.timezone(dt.timedelta(hours=8))

JQZX_LIST = "https://www.jiqizhixin.com/api/article_library/articles.json?sort=time&page={page}&per=30"
JQZX_ITEM = "https://www.jiqizhixin.com/api/article_library/articles/{slug}.json"

# 正文尾部常见的站点样板，归档时截掉
BOILERPLATE = ("扫码关注", "版权所有", "京ICP备", "未经授权", "本文经授权")


def fetch_text(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    resp.raise_for_status()
    resp.encoding = resp.apparent_encoding or "utf-8"
    return resp.text


def fetch_text_stealth(url: str) -> str:
    """curl_cffi 伪装 Chrome TLS 指纹，绕开机器之心的反爬墙。"""
    from curl_cffi import requests as creq

    resp = creq.get(url, impersonate="chrome131", timeout=TIMEOUT)
    resp.raise_for_status()
    return resp.text


def slugify(title: str, limit: int = 30) -> str:
    s = re.sub(r"[\\/:*?\"<>|\s]+", "-", title.strip())
    s = re.sub(r"-+", "-", s).strip("-")
    return s[:limit] or "untitled"


def html_to_text(raw: str) -> str:
    soup = BeautifulSoup(raw or "", "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
        tag.decompose()
    paras = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
    text = "\n\n".join(p for p in paras if len(p) > 5)
    text = text.strip() or soup.get_text("\n", strip=True).strip()

    # 去掉尾部站点样板
    for marker in BOILERPLATE:
        pos = text.find(marker)
        if pos > 200:  # 只在正文够长时截，避免误伤开头
            text = text[:pos].rstrip()
    return text


def extract_body_from_page(url: str) -> str:
    try:
        html = fetch_text(url)
    except Exception:
        return ""
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
        tag.decompose()
    candidates = []
    for sel in ("article", ".entry-content", ".article-content", ".post-content", "#content"):
        node = soup.select_one(sel)
        if node is not None:
            candidates.append(node)
    candidates.append(soup.body or soup)
    best, best_len = "", 0
    for node in candidates:
        paras = [p.get_text(" ", strip=True) for p in node.find_all("p")]
        text = "\n\n".join(p for p in paras if len(p) > 5)
        if len(text) > best_len:
            best, best_len = text, len(text)
    return best[:MAX_BODY]


# ---------- 时间与去重 ----------

def to_iso(value: dt.datetime) -> str:
    return value.astimezone(CN_TZ).isoformat(timespec="seconds")


def parse_published(text: str) -> Optional[dt.datetime]:
    """兼容历史的三种写法：ISO、2026/12/12 20:45、RFC822。解析不了返回 None。"""
    t = (text or "").strip()
    if not t:
        return None
    try:
        return dt.datetime.fromisoformat(t.replace("Z", "+00:00"))
    except ValueError:
        pass
    m = re.match(r"(\d{4})[/-](\d{1,2})[/-](\d{1,2})[ T](\d{1,2}):(\d{2})(?::(\d{2}))?", t)
    if m:
        return dt.datetime(
            int(m.group(1)), int(m.group(2)), int(m.group(3)),
            int(m.group(4)), int(m.group(5)), int(m.group(6) or 0), tzinfo=CN_TZ,
        )
    try:
        from email.utils import parsedate_to_datetime

        parsed = parsedate_to_datetime(t)
        if parsed is not None:
            return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)
    except Exception:
        pass
    return None


def article_hash(link: str) -> str:
    return hashlib.sha1(link.encode("utf-8")).hexdigest()[:6]


def scan_existing_hashes() -> set:
    """扫描已归档文件名里的 hash，跨日期去重，防止改日期口径后重复入库。"""
    seen = set()
    if not DATA_DIR.exists():
        return seen
    for f in DATA_DIR.glob("*/*.md"):
        seen.add(f.stem.rsplit("-", 1)[-1])
    return seen


def save_article(src_id: str, src_name: str, title: str, link: str,
                 published_at: dt.datetime, body: str, seen: set) -> bool:
    digest = article_hash(link)
    if digest in seen:
        return False
    day = published_at.astimezone(CN_TZ).date().isoformat()
    target = DATA_DIR / day / f"{src_id}-{slugify(title)}-{digest}.md"
    if target.exists():
        seen.add(digest)
        return False
    content = (
        f"# {title}\n\n"
        f"- 来源：{src_name}\n"
        f"- 时间：{to_iso(published_at)}\n"
        f"- 链接：{link}\n\n"
        f"{body[:MAX_BODY]}\n"
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    seen.add(digest)
    return True


# ---------- 源类型：标准 RSS ----------

def collect_rss(src: dict, seen: set) -> int:
    feed = feedparser.parse(fetch_text(src["url"]))
    entries = feed.entries or []
    if not entries:
        raise RuntimeError("feed 没有条目")
    new = 0
    for entry in entries:
        title = (getattr(entry, "title", "") or "").strip()
        link = (getattr(entry, "link", "") or "").strip()
        if not title:
            continue
        published_at = None
        for attr in ("published_parsed", "updated_parsed"):
            t = getattr(entry, attr, None)
            if t:
                published_at = dt.datetime(*t[:6], tzinfo=dt.timezone.utc)
                break
        if published_at is None:
            published_at = parse_published(
                getattr(entry, "published", "") or getattr(entry, "updated", "")
            )
        if published_at is None:
            published_at = dt.datetime.now(dt.timezone.utc)

        raw = ""
        if getattr(entry, "content", None):
            raw = entry.content[0].get("value", "")
        elif getattr(entry, "summary", None):
            raw = entry.summary
        body = html_to_text(raw)
        if len(body) < MIN_FULL_BODY and link:
            full = extract_body_from_page(link)
            if len(full) > len(body):
                body = full
        if save_article(src["id"], src["name"], title, link, published_at, body, seen):
            new += 1
    print(f"ok: {src['name']} {len(entries)} 条")
    return new


# ---------- 源类型：机器之心 JSON 接口 ----------

def collect_jqzx(src: dict, seen: set) -> int:
    new = 0
    total = 0
    for page in (1, 2):
        listing = json.loads(fetch_text_stealth(JQZX_LIST.format(page=page)))
        items = listing.get("articles") or []
        total += len(items)
        if not items:
            break
        for item in items:
            slug = item.get("slug") or ""
            title = (item.get("title") or "").strip()
            if not slug or not title:
                continue
            published_at = parse_published(item.get("publishedAt") or "")
            if published_at is None:
                published_at = dt.datetime.now(dt.timezone.utc)
            link = f"https://www.jiqizhixin.com/articles/{slug}"
            try:
                detail = json.loads(fetch_text_stealth(JQZX_ITEM.format(slug=slug)))
                body = html_to_text(detail.get("content") or "")
            except Exception:
                body = html_to_text(item.get("content") or "")
            if save_article(src["id"], src["name"], title, link, published_at, body, seen):
                new += 1
    print(f"ok: {src['name']} {total} 条")
    return new


COLLECTORS = {"rss": collect_rss, "jiqizhixin": collect_jqzx}


# ---------- 通用输出 ----------

def read_article(path: Path) -> Optional[dict]:
    """从 Markdown 文件反解元数据；格式认不出来就跳过，不猜。"""
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return None
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        return None
    title = lines[0][2:].strip()

    meta: Dict[str, str] = {}
    for line in lines[1:40]:
        if not line.startswith("- "):
            if line.strip() and meta:
                break
            continue
        for key in ("来源", "时间", "链接"):
            prefix = f"- {key}："
            if line.startswith(prefix):
                meta[key] = line[len(prefix):].strip()
    if "链接" not in meta:
        return None

    published_at = parse_published(meta.get("时间", ""))
    day = path.parent.name
    if published_at is None:
        published_at = dt.datetime.fromisoformat(day + "T00:00:00+08:00")

    return {
        "title": title,
        "source_name": meta.get("来源", ""),
        "published_at": published_at,
        "url": meta["链接"],
        "path": path,
        "day": day,
    }


def build_manifest(files: List[Path]) -> None:
    """Kindle 老脚本用：每行“日期/文件名”，新日期在前。"""
    lines = [f"{f.parent.name}/{f.name}" for f in sorted(files, key=lambda p: (p.parent.name, p.name), reverse=True)]
    (DATA_DIR / "manifest.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_index(sources: List[dict], files: List[Path]) -> None:
    """扫描磁盘重建 index.json —— 自愈，不依赖增量状态。"""
    name_to_id = {s["name"]: s["id"] for s in sources}
    articles: List[dict] = []
    seen_ids: set = set()

    for path in files:
        art = read_article(path)
        if art is None:
            continue
        rel = path.relative_to(ROOT).as_posix()
        source_id = name_to_id.get(art["source_name"], path.name.split("-", 1)[0])
        published_at: dt.datetime = art["published_at"]
        article_id = hashlib.sha1(art["url"].encode("utf-8")).hexdigest()[:12]
        # 同一篇文章可能因站点改标题而落成两个文件（同名 hash、不同标题），索引只保留一份
        if article_id in seen_ids:
            continue
        seen_ids.add(article_id)
        articles.append({
            "id": article_id,
            "title": art["title"],
            "source_id": source_id,
            "source_name": art["source_name"],
            "published_at": to_iso(published_at),
            "published_date": published_at.astimezone(CN_TZ).date().isoformat(),
            "url": art["url"],
            "path": rel,
            "raw_url": f"{RAW_BASE}/{rel}",
        })

    articles.sort(key=lambda a: (a["published_at"], a["id"]), reverse=True)

    counts_by_date: Dict[str, int] = {}
    counts_by_source: Dict[str, int] = {}
    for a in articles:
        counts_by_date[a["published_date"]] = counts_by_date.get(a["published_date"], 0) + 1
        counts_by_source[a["source_id"]] = counts_by_source.get(a["source_id"], 0) + 1

    dates = sorted(counts_by_date)
    payload = {
        "schema": SCHEMA_URL,
        "schema_version": SCHEMA_VERSION,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "article_count": len(articles),
        "date_range": {"from": dates[0] if dates else None, "to": dates[-1] if dates else None},
        "counts_by_date": dict(sorted(counts_by_date.items(), reverse=True)),
        "counts_by_source": counts_by_source,
        "sources": [
            {"id": s["id"], "name": s["name"], "url": s.get("url", "")} for s in sources
        ],
        "articles": articles,
    }
    (DATA_DIR / "index.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def main() -> int:
    sources = json.loads(SOURCES_FILE.read_text(encoding="utf-8"))["sources"]
    seen = scan_existing_hashes()
    ok_count = 0
    new_files = 0

    for src in sources:
        collector = COLLECTORS.get(src.get("type", "rss"))
        if collector is None:
            print(f"WARN: {src['name']} 未知源类型 {src.get('type')}", file=sys.stderr)
            continue
        try:
            new_files += collector(src, seen)
            ok_count += 1
        except Exception as exc:  # noqa: BLE001 - 单源失败不阻断
            print(f"WARN: {src['name']} 抓取失败 {type(exc).__name__}: {exc}", file=sys.stderr)

    if ok_count == 0:
        print("ERROR: 所有源都抓取失败，未归档。", file=sys.stderr)
        return 1

    files = sorted(DATA_DIR.glob("*/*.md"))
    build_manifest(files)
    build_index(sources, files)

    print(f"新增 {new_files} 篇，索引共 {len(files)} 篇 -> {DATA_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
