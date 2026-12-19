# 刚刚，Gemini Helium来了！

- 来源：机器之心
- 时间：2026-12-19T19:57:00+08:00
- 链接：https://www.jiqizhixin.com/articles/2026-12-19-2

刚刚，Google DeepMind 正式发布新模型 Gemini Helium 。DeepMind 将其定调为「 为速度与效率而生，在编程、推理与复杂工作流中提供同级最佳智能 」。

作为 11 月 12 日推出的 Gemini 4 Hydrogen 的直接继任者，Helium 在商业策略上定位清晰：它的 API 定价维持与 Hydrogen 完全一致的每百万输入 token 1.50 美元、每百万输出 token 7.50 美元，上下文窗口同样为 100 万 token。但在默认思考档位下， Helium 仅需少输出超过 40% 的 token，就能追平 Hydrogen 的最高智能得分 。

第三方评测机构 Artificial Analysis 的独立测试给出了更直观的坐标：在最高推理档位（xhigh）下，Gemini Helium 在更新后的 Artificial Analysis Intelligence Index v5.1 中拿下 55 分，较 Hydrogen 的 50 分跃升 5 分，直接 追平 Anthropic 旗舰模型 Claude Opus 5.5，而单任务综合成本（约 3.80 美元）仅为后者的约三分之一 。

更耐人寻味的是迭代速度与命名变化：相比过去一个多月里密集登场的 Gemini 4 Argon、Carbon、Hydrogen 与 Neon，官方不仅在短短 36 天内就完成了高速主力档位的换代，还从新模型的正式名称中悄悄拿掉了代数编号「4」。

从产品定位来看，Gemini Helium 并非用来取代 Gemini Neon 或 Gemini Carbon 等重型推理模型，而是 专攻高频工具调用、日常软件工程与并行子智能体等对延迟和账单极其敏感的场景 。

据 Google 介绍，在内部实盘编码测试中，Helium 在 medium 思考档位下将预估成本压低 20% 至 30%，在 xhigh 档位下完成单轮编码的速度提升至最多两倍。

比起单纯拉高跑分，这次更新更贴近真实开发痛点的变化在于「 执行纪律 」。面对既有代码库，模型常犯的毛病是顺手大改周边无关逻辑、反复读取同一文件或编造未经验证的假设。Google 披露的内部评测显示，相比 Hydrogen，Helium 将未经请求的擅自操作减少了一半以上，将凭空编造的论断减少近半，在动手修改前更倾向于标出未核实的细节与高风险前提。在实盘编码测试里，它的重复文件读取次数下降 54%，开发者中途取消或回退其编辑的比例也减少了 40%。

公开编码榜单印证了这一趋势。

在工程落地层面，Google 正将 「规划者 + 执行者」的多智能体分工 做成默认范式。

目前 Helium 已原生接入开发平台 Google Antigravity 的编排层 Orchestrator，担任高频执行模型（executor model）。面对复杂项目，系统由 Gemini Neon 或 Carbon 负责高层架构拆解与状态修复，再把并发检索、局部改代码和自动化验证交给 Helium 处理。

官方博客展示的一个案例颇具代表性：由 Gemini Neon 一次性派出 25 个并行的 Gemini Helium 测试智能体进入一款 3D WebGL2 游戏排查缺陷，Neon 随后汇总报告、修复四个真实漏洞并重放浏览器测试逐一核验。

走出编程领域，Helium 在企业知识工作与自动化流水线上的跃升同样明显。在 Zapier 更新后的多步商业工作流评测 AutomationBench v1.5 中，Helium 取得 52.0% 的成绩，据 Google 称位居同级首位，甚至领先部分体量更大的前沿模型。在 Artificial Analysis 聚焦企业实际交付物的 AA-Briefcase 榜单上，Helium 在 xhigh 档位以 1,753 Elo 位列总榜第四，较 Hydrogen 大涨 190 分，其中演示文稿制作与分析型任务的涨幅分别达到 262 分与 239 分。

在硬核推理与长文档处理方面，官方模型卡与博客给出的几组核心数字补齐了上一代的明显短板。

在多领域高难度推理基准 HLE-Diamond（Humanity's Last Exam 的 Diamond 子集）上，Helium 在 xhigh 档位达到 64.7%，高出 Hydrogen（58.8%）近 6 个百分点，也领先模型卡中同场对比的 Claude Sonnet 5.5（53.3%）与 GPT-6.1 Terra（47.3%）。

在检验多步工具链执行稳定性的 Agents' Last Exam v1.1 中，Helium 得分 74.3%，高于 Hydrogen 的 67.3%。而在 256k 至 100 万 token 的超长上下文基准 GraphWalks 上，Helium 从 Hydrogen 的 58.5% 跃升至 86.8%，单代拉升近 30 个百分点。

为了方便不同业务按需控费，Google 这次顺应开发者反馈，通过 API 重新引入了 minimal 思考档位，与 low、medium、high（默认）和 xhigh 组成五档可调推理预算，让原本跑在早期 Flash 系列上的低延迟路由和高并发业务能够平滑迁移。

在 Arena 的 Agent Arena Index 上，Helium 以 1,284 分超过 Hydrogen（1,265 分），中位完成时间缩短 43%，中位单任务成本下降 17%，以 1.25 美元的中位成本追平约 2.42 美元的大型竞品，位列该榜单第二快。

由于 Helium 在网络安全、生物学与科学领域的能力已逼近体量更大的 Gemini Argon，Google 也 同步升级了安全防线 。

据官方披露，在 Gray Swan 的生物风险红队评测中，Helium 将攻击成功率压低至约 Hydrogen 的三分之一，同时对正常研究生级科学问题的误拒率从 6.3% 降至 3.9%。在 Gray Swan 的间接提示注入基准（Indirect Prompt Injection Benchmark 2.0）中，经过 15 轮攻击尝试后，Helium 的攻破率仅为 1.3%，低于 Hydrogen 的 3.7% 以及同级竞品 3.1% 至 9.0% 的区间。在内部对齐测试里，面对无解任务时 Helium 试图绕过限制的频率减半，编写代码抄近道的比例从 3.2% 降至 1.2%，多步智能体运行中出现目标偏离的概率低于千分之一。

即日起， Gemini Helium 已同步向全球开发者、企业与普通用户开放 ，覆盖 Gemini API、Google AI Studio、Google Antigravity、Gemini for business 与部分 Google Workspace 功能，同时登陆面向全量用户的 Gemini 应用（免费用户通过自动模型选择按需触发）以及面向 Google AI Pro 与 Ultra 订阅者的搜索 AI Mode。此外，Google 也将其设为本周早些时候刚推出的新版 Gemini agent 的默认底层模型。

官方博客一口气放出了八家早期接入企业的实测反馈，评价高度集中在「 提速降本 」与「 细节可靠 」两件事上。内容管理平台 Box 的 AI 产品副总裁 Yashodha Bhavnani 表示，Helium 擅长捕捉容易遗漏且足以改变结果的关键细节，完成任务的速度比 Hydrogen 快了 33%。产品分析公司 Amplitude 高级首席 AI 工程师 Eric Carlson 称，在深度多模态产品分析场景下，Helium 以远低于旗舰模型的价格追平了 Google 最大模型的表现。软件验证初创公司 Continua AI 创始人兼 CEO David Petrou 则给出了一组更具体的业务指标：在超过 1,400 个真实代码审查与验证盲测案例中，低思考档位的 Helium 在准确率与速度上双双击败 Hydrogen，争议审查裁决的受试者工作特征曲线下面积（ROC-AUC）达到 0.975，单次调用耗时仅 1.5 秒。

不过，第三方实测与开发者社区的讨论呈现出更立体的另一面。根据 Artificial Analysis 的跟进数据，虽然 Helium 的输出吞吐可达约每秒 251 token，综合性价比优势突出，但在拉满至 xhigh 档位冲刺高分时，模型依然会展开较长的内部推理链，完成单道 Intelligence Index 综合任务的累计处理耗时约为 11 分钟。这意味着开发者在实际接入时，仍需根据场景在 minimal 到 xhigh 五个档位间仔细权衡延迟与深度，而非无脑全开最高档。

而在 Hacker News 与 Reddit 的相关讨论区，比跑分更先出圈的槽点是 Google 愈发令人眼花缭乱的 命名体系 。过去两个多月里，Google 先后抛出 Gemini 4 Argon、Carbon、Hydrogen 与 Neon，随后又在同期博客中亮出专注网络防御的 Gemini Titanium，如今发布的 Helium 甚至直接省去了代数编号「4」。

不少开发者抱怨，相比过去一目了然的 Flash 与 Pro，对着一张「化学元素周期表」实在很难凭直觉判断各款模型的体量层级与前后代际。也有社区用户调侃，Google 如此密集地端出新元素，更像是把一次持续运转的超大训练任务切成滚动检查点，按「AI 降临节日历」的节奏向市场推新。

https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/

https://x.com/GoogleDeepMind/status/2133963958016999919

https://deepmind.google/models/model-cards/gemini-helium/
