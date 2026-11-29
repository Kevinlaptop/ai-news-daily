#!/usr/bin/env python3
"""AI 新闻归档：把多源新闻按日期抓进仓库，供 Kindle 开机拉取。

源类型（写在 sources.json 的 type 字段）：
  rss           标准 RSS/Atom（量子位）
  jiqizhixin    机器之心 JSON 接口（其 RSS 已退役，/rss 会 302 到数据服务页）；
                站点对普通 TLS 指纹有反爬墙，必须走 curl_cffi 伪装 Chrome

规则：
  - 不接任何 LLM：只抓取、抽正文、按日期归档，标题原文照抄，不改写不杜撰。
  - 单源失败不阻断；同一文章重复抓取输出一致，git 提交幂等。
  - 输出：
      data/news/<日期>/<来源>-<标题片段>-<hash>.md  每篇一个文件
      data/news/manifest.txt                        每行“日期/文件名”，Kindle 端逐行下载
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

import feedparser
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "news"
SOURCES_FILE = ROOT / "sources.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
    )
}
TIMEOUT = 20
MAX_BODY = 20000  # 单篇正文截断，防个别页面抓出整站导航
MIN_FULL_BODY = 200  # RSS 摘要短于此长度才回源抓全文

JQZX_LIST = "https://www.jiqizhixin.com/api/article_library/articles.json?sort=time&page={page}&per=30"
JQZX_ITEM = "https://www.jiqizhixin.com/api/article_library/articles/{slug}.json"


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
    """文件名片段：保留中英文数字，空白和符号折叠成连字符。"""
    s = re.sub(r"[\\/:*?\"<>|\s]+", "-", title.strip())
    s = re.sub(r"-+", "-", s).strip("-")
    return s[:limit] or "untitled"


def html_to_text(raw: str) -> str:
    soup = BeautifulSoup(raw or "", "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
        tag.decompose()
    # 机器之心正文图片用 data-src 懒加载，归档时丢掉不影响阅读
    paras = [p.get_text(" ", strip=True) for p in soup.find_all("p")]
    text = "\n\n".join(p for p in paras if len(p) > 5)
    return text.strip() or soup.get_text("\n", strip=True).strip()


def extract_body_from_page(url: str) -> str:
    """回源抓正文：优先 <article> 和常见正文容器，取 <p> 最多的候选。"""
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


def save_article(src_id: str, src_name: str, title: str, link: str,
                 published: str, day: str, body: str) -> bool:
    """写入 data/news/<日期>/<来源>-<标题>-<hash>.md；已存在则跳过。返回是否新增。"""
    digest = hashlib.sha1(link.encode("utf-8")).hexdigest()[:6]
    fname = f"{src_id}-{slugify(title)}-{digest}.md"
    target = DATA_DIR / day / fname
    if target.exists():
        return False
    content = (
        f"# {title}\n\n"
        f"- 来源：{src_name}\n"
        f"- 时间：{published}\n"
        f"- 链接：{link}\n\n"
        f"{body[:MAX_BODY]}\n"
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return True


# ---------- 源类型：标准 RSS ----------

def collect_rss(src: dict) -> int:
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
        day = entry_date(entry)
        published = getattr(entry, "published", "") or getattr(entry, "updated", "")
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
        if save_article(src["id"], src["name"], title, link, published, day, body):
            new += 1
    print(f"ok: {src['name']} {len(entries)} 条")
    return new


def entry_date(entry) -> str:
    for attr in ("published_parsed", "updated_parsed"):
        t = getattr(entry, attr, None)
        if t:
            return dt.datetime(*t[:6], tzinfo=dt.timezone.utc).date().isoformat()
    return dt.datetime.now(dt.timezone.utc).date().isoformat()


# ---------- 源类型：机器之心 JSON 接口 ----------

def collect_jqzx(src: dict) -> int:
    new = 0
    total = 0
    for page in (1, 2):  # 两页 60 条，足够覆盖当天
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
            published = item.get("publishedAt") or ""
            m = re.match(r"(\d{4})/(\d{2})/(\d{2})", published)
            day = f"{m.group(1)}-{m.group(2)}-{m.group(3)}" if m \
                else dt.datetime.now(dt.timezone.utc).date().isoformat()
            link = f"https://www.jiqizhixin.com/articles/{slug}"
            try:
                detail = json.loads(fetch_text_stealth(JQZX_ITEM.format(slug=slug)))
                body = html_to_text(detail.get("content") or "")
            except Exception:
                body = html_to_text(item.get("content") or "")  # 接口失败退回列表摘要
            if save_article(src["id"], src["name"], title, link, published, day, body):
                new += 1
    print(f"ok: {src['name']} {total} 条")
    return new


COLLECTORS = {"rss": collect_rss, "jiqizhixin": collect_jqzx}


# ---------- 通用 ----------

def build_manifest() -> None:
    """按磁盘实际文件重建 manifest.txt，行格式：日期/文件名（新日期在前）。"""
    lines = []
    for day_dir in sorted(DATA_DIR.iterdir(), reverse=True):
        if not day_dir.is_dir():
            continue
        for f in sorted(day_dir.glob("*.md")):
            lines.append(f"{day_dir.name}/{f.name}")
    (DATA_DIR / "manifest.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    sources = json.loads(SOURCES_FILE.read_text(encoding="utf-8"))["sources"]
    ok_count = 0
    new_files = 0

    for src in sources:
        collector = COLLECTORS.get(src.get("type", "rss"))
        if collector is None:
            print(f"WARN: {src['name']} 未知源类型 {src.get('type')}", file=sys.stderr)
            continue
        try:
            new_files += collector(src)
            ok_count += 1
        except Exception as exc:  # noqa: BLE001 - 单源失败不阻断
            print(f"WARN: {src['name']} 抓取失败 {type(exc).__name__}: {exc}", file=sys.stderr)

    if ok_count == 0:
        print("ERROR: 所有源都抓取失败，未归档。", file=sys.stderr)
        return 1

    build_manifest()
    print(f"新增 {new_files} 篇 -> {DATA_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
