# ai-news-daily

把 AI 新闻源（RSS）每天两次抓进仓库、按日期归档，Kindle 开机自动拉到本地阅读。全程不接任何大模型 API，标题和正文都是原文。

## 数据源

写在 `sources.json`，当前两个：

- 量子位 <https://www.qbitai.com/feed>（标准 RSS）
- 机器之心 <https://www.jiqizhixin.com/articles>（官方 RSS 已退役，走其站内 JSON 接口 + TLS 指纹伪装）

加新源：在 `sources.json` 里补一条 `{"id": "拼音或英文", "name": "显示名", "type": "rss", "url": "RSS地址"}` 即可，不用改代码。

## 工作流

- GitHub Actions（`.github/workflows/news-daily.yml`）每天 UTC 01:00 / 13:00 各跑一次，代码推送也会触发：
  抓取 → 每篇存成 `data/news/<日期>/<来源>-<标题>-<hash>.md` →
  重建 `data/news/manifest.txt`（每行“日期/文件名”）→ 有新文章才提交。
- 重复抓取输出一致（同一篇只归档一次），单个源挂掉不影响其他源。

## Kindle 端

设备脚本 `scripts/news_pull.sh`：读 `manifest.txt`，把缺的文章下载到
`/mnt/us/documents/news/<日期>/`，已有的跳过。开机联网后自动执行，也可以手动跑：

```
sh /mnt/us/documents/news_pull.sh
```

读文章用 KOReader 打开对应日期文件夹即可。若设备直连 GitHub 不通，先在电脑上开代理的
allow-LAN，再 `NEWS_PROXY=192.168.x.x:7890 sh news_pull.sh`。
