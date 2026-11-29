#!/bin/sh
# Kindle 端：开机/手动拉取 AI 新闻归档到 /mnt/us/documents/news/<日期>/。
#
# 仓库侧每天两次把 RSS 文章按日期归档并生成 manifest.txt（每行“日期/文件名”），
# 本脚本读 manifest，缺哪篇下哪篇，已有的跳过，重复执行无副作用。
#
# 用法：sh news_pull.sh          # 建议挂在开机流程里，开机联网后自动跑
set -u

BASE="https://raw.githubusercontent.com/Kevinlaptop/ai-news-daily/main/data/news"
DEST="/mnt/us/documents/news"
MANIFEST="/tmp/news_manifest.txt"

# 若直连不通，尝试局域网代理（本机 Clash 类代理开 allow-LAN 时可用）
PROXY="${NEWS_PROXY:-}"
fetch() {  # fetch <仓库内相对路径> <本地路径>
  _tmp="/tmp/.newspull.$$"
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL --max-time 30 ${PROXY:+-x "$PROXY"} "$BASE/$1" -o "$_tmp" 2>/dev/null
  elif command -v wget >/dev/null 2>&1; then
    wget -q -T 30 ${PROXY:+-e use_proxy=yes -e http_proxy="$PROXY"} -O "$_tmp" "$BASE/$1" 2>/dev/null
  fi
  if [ -s "$_tmp" ]; then
    mv "$_tmp" "$2"
    return 0
  fi
  rm -f "$_tmp" 2>/dev/null
  return 1
}

if ! fetch "manifest.txt" "$MANIFEST"; then
  echo "fail: manifest 拉不到（网络不通或仓库还没有数据）" >&2
  exit 1
fi

mkdir -p "$DEST"
n_new=0
n_skip=0
while IFS=/ read -r day file; do
  [ -z "${file:-}" ] && continue
  case "$day" in
    20*) ;;
    *) continue ;;
  esac
  mkdir -p "$DEST/$day"
  if [ -s "$DEST/$day/$file" ]; then
    n_skip=$((n_skip + 1))
    continue
  fi
  if fetch "$day/$file" "$DEST/$day/$file"; then
    n_new=$((n_new + 1))
  else
    rm -f "$DEST/$day/$file" 2>/dev/null
  fi
done < "$MANIFEST"

echo "ok: 新增 $n_new 篇，跳过 $n_skip 篇 -> $DEST"
