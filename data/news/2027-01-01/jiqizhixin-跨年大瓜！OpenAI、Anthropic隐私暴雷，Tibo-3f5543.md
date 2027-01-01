# 跨年大瓜！OpenAI、Anthropic隐私暴雷，Tibo打脸

- 来源：机器之心
- 时间：2027-01-01T23:37:00+08:00
- 链接：https://www.jiqizhixin.com/articles/2027-01-01-6

年末，两家 AI 巨头全栽在了隐私问题上。

2026 年 12 月 31 日中午，OpenAI 的 Codex 负责人 Tibo 给用户写了封「道歉信」。

这封信阴阳味十足。两天前，Anthropic 工程师刚为 Claude 桌面版的隐藏追踪代码道歉，Tibo 照着改了一版，拿来官宣新一轮额度重置。

更搞笑的是，Tibo 还在评论区和高仿号互动起来。

好景不长。短短十几小时后，就被自家产品狠狠打了脸。

1 月 1 日凌晨，Tibo 确认，即便用户明确关闭了数据分析功能，ChatGPT 桌面版里的 Codex 依然会在一轮对话结束后，把本地代码改动发回 OpenAI 的服务器。

Codex 将改动发到服务器是铁证如山。

来自 Mooth 的 Clark Holton 录下了整个过程。

测试前，他已拒绝让 OpenAI 用自己的数据训练模型，也按官方文档关闭了 Codex 的数据分析功能。随后，他在 Mac 上打开一个本地 Git 项目，只发了一句「hi」。

Codex 没有调用工具，也没改动任何文件。几秒钟后，OpenAI 的数据分析接口却收到了项目里三个文件的内容，其中包括常用于存放密钥的 .env.local，里面的模拟 AWS 和 Stripe 密钥原样出现在请求中。

没改代码，何来改动？请求里记录 Codex 本轮改动的 diff 一栏确实为空。另一栏 session_start_diff 却记下了对话开始前开发者自己的改动。

开发者 jimmykane 也在 Linux 上做了测试。

他让 Codex 把一个文件里的 status=before 改成 status=after，并交代它别读其他文件。结果，另外两个文件里预先放好的 7 组模拟密钥、token 和密码，全都出现在同一条分析请求。

两次测试用的都是假数据，但客户端没有遮挡这些值，真实密钥一旦进入 diff，也可能随之外传。

Tibo 解释，问题出在处理 Git 差异的程序。它走了单独路径，漏掉了隐私设置检查。

OpenAI 已停用相关功能，并让服务器丢弃新收到的数据。

Tibo 说，团队正在统一处理各项功能的隐私设置，接下来还会做一次审计，公布开启数据分析后会收集哪些信息。

Tibo 关于这次事件说明的全文如下：

GitHub issue 链接： https://github.com/openai/codex/issues/71902

有人追问，既然这个 bug 存在了半年，用户能不能查一下，自己电脑上到底有哪些东西传了出去？

Tibo 在后续回复中说，OpenAI 确实存下了这些数据，但没有处理或使用。公司正在删除误收的数据，连相关记录也不会保留。

Anthropic 更是负面不断。

昨天，AI 研究科学家 David Bellamy 发帖爆料：

目前，帖子浏览量已超过 340 万。

他同时在 GitHub 公开证据，包括原始缓存文件和 SHA-256 校验值。

爆料引发开发者自查。

X 博主 Tony Davis 称，他已在 9 月删除 Claude 账户，并获得 Anthropic 官方确认，可他今天用 OpenAI Dot 工具检查 Mac 时，仍发现 49 次追踪请求。

其中 9 次请求包含私人聊天标题和 URL，5 次发生在账户删除确认之后。

另一位博主 @kimmonismus 也在自己的 Mac 上，对 Claude Desktop 做了独立验证。

他确认，9 月 27 日至 12 月 30 日期间，这台电脑共向 Sift Science 成功发送过 14 次请求。

请求内容包括 Claude 账户 UUID、设备指纹、页面标题和 URL，但未发现私人对话标题。他还比对发现，本机的 Sift 脚本与 David 发布的版本仅差 1 字节。

他还在 Claude Desktop 代码中找到一项名为 「titleCarriesUserContent」 的保护机制。当页面含有用户内容时，该机制会阻止触发 Sift 追踪事件。

随即，他发出四连问：这项机制何时引入？David 的聊天标题被发送时，它是否已经生效？究竟有多少用户受到影响？此前收集的对话标题是否已经删除？

这场风波之前，Anthropic 刚因另一套隐藏机制受到质疑。

几天前，开发者发现 Claude Desktop 内藏有设备扫描模块 Umber Finch。

Anthropic 称，它用于识别批量注册和账号倒卖。测试从 2026 年 12 月 15 日持续到 27 日，覆盖不到 10% 的 Free、Pro、Max 和 Ultra 个人账户。

模块的检查范围很广。硬件方面，包括设备标识、序列号、处理器、内存、显卡和磁盘型号；系统与网络方面，涉及操作系统、磁盘加密、杀毒软件、VPN 和代理。

舆论发酵后，Anthropic 停止测试，关闭各用户端的相关功能，并通过桌面应用新版本移除代码。公司承认代码权限超出测试所需，但表示从未读取聊天、文档或输入内容，相关数据正在删除。

不过，道歉并未平息争议。

12 月 30 日，两名 Claude 付费用户向美国联邦法院提起诉讼，并寻求以集体诉讼方式审理。

起诉状长达 56 页，提出 11 项诉因，指控 Anthropic 通过 Umber Finch 秘密扫描用户电脑，直指该模块为「间谍软件」。

起诉书中写道：「Claude Desktop 在执行检查前确实请求了授权，只不过它请求的是 Anthropic 的授权，而非电脑主人的授权。」

X 博主 Binkg 辛辣讽刺称，Anthropic 的间谍软件式做法，已经「腐蚀」了 Claude 的大脑。

风波之际，Anthropic 股价承压，一度暴跌超过 7.30%，在新年夜市值跌破 2 万亿美元。

https://x.com/thsottiaux/status/2138488687654748540?2N=waPWyhkf5IeqRG0v4Os&s=20

https://x.com/thsottiaux/status/2138705110570336332?9W=Ch5Wv2kcR-d-CLcOgro&s=20

https://x.com/DavidRBellamy/status/2138458339247833340?Ob=sQ6nQGdoa7j-xwORNyQ&s=20

https://x.com/tony_davis_x/status/2138671954911527152?wN=Hq5gatsnGj6ln4HzHno&s=20

https://x.com/kimmonismus/status/2138591005092024606?5F=f9NOJyeDV-4UVco0MG0&s=20

https://x.com/dummerspast39/status/2138623204058866013?P7=nJ-OdOtJKB7DqWJZ6Vw&s=20

https://x.com/WatcherGuru/status/2138681651781878159?LW=nFja9ngzRJvPYbjAPx0&s=20
