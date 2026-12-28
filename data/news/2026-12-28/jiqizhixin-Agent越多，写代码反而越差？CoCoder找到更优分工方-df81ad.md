# Agent越多，写代码反而越差？CoCoder找到更优分工方式

- 来源：机器之心
- 时间：2026-12-28T12:48:00+08:00
- 链接：https://www.jiqizhixin.com/articles/2026-12-28-7

本文第一作者为德克萨斯大学奥斯汀分校（UT Austin）硕士生 Xu Yang。共同一作、项目负责人聂麟骁（Lunyiu Nie）是 UT Austin 博士候选人，曾在 Meta MSL、Adobe Research、MSRA 等机构从事研究，聚焦智能体自我改进与效率优化，以一作 / 共一发表于 NeurIPS、ICML、VLDB、AAAI（Oral）等顶会；其他作者包括 UT Austin 本科生 Ethan Chandra、Stanislav Gannutin，牛津大学博士 Fangru Lin，以及 UT Austin 计算机系教授、DeepMind 研究科学家 Swarat Chaudhuri。

1975 年，Fred Brooks 在《人月神话》里写下了后来被称为布鲁克斯定律的一句话：「向进度落后的软件项目增加人手，只会让它更加落后。」

他给的理由有两条：很多任务有先后顺序，拆不开；人越多，彼此沟通的成本越高。

这条定律说的是程序员。 半个世纪后，写代码的换成了 Agent，同样的问题又出现了 。

面对复杂任务时，为了提高效率，大家通常会多派几个子 Agent 并行去分头干活。

比如 OpenAI 今年 9 月让上万个 Agent 协作挑战 Navier-Stokes 难题，按问题的不同变体分成多个小组，各自探索不同的方向。可是，Anthropic 今年 10 月的文章《Building agents: When to fold subagents into your main agent loop》却建议把子 Agent 合并回一个主 Agent 循环，很多场景下一个 Agent 就够。

一边越开越多，一边往回合并。到底哪些场景该拆给不同 Agent 并行，哪些该留在一个 Agent 的上下文里 ？现在主流的做法是把决定权直接交给模型。比如 Claude Code 自带的 Agent Teams 模式，由主 Agent 拆分任务，再派给多个 Agent，让它们之间可以直接通信协作。

可主 Agent 读完需求，脑子里过一遍架构就开始派活。判断藏在推理里，看不见也难复现，紧耦合的文件一旦被拆散，接口对不上，反而效果变差：用 Claude Sonnet 4.6 在 CodeProjectEval 数据集上测试，Agent Teams 虽然比单个 Agent 快 2.26 倍，测试通过率却只有 29.6%，低于单个 Agent 的 34.0%。

一项来自 UT Austin 与牛津大学的研究给出了不同的思路：不如让 Agent 先显式地写出架构设计和依赖图，再由图划分算法决定怎么分工。

这项研究提出的 CoCoder（Cohesion-aware Coder） ， 把依赖紧密的文件交给同一个 Agent，其余部分按依赖关系并行 。

在 CodeProjectEval 上用 Claude Sonnet 4.6 时，CoCoder 的通过率达到 39.4%，比 Agent Teams 高 9.8 个百分点；速度是单个 Agent 的 3.13 倍，成本降低 42%，也比 Agent Teams 更快、更省。

目前，该工作已被 NeurIPS 2026 接收，论文与代码均已公开。

单个 Agent、Claude Code Agent Teams、CoCoder

论文链接： https://openreview.net/pdf?id=wYda526jWp

代码链接： https://github.com/Flitternie/CoCoder

01 多派 Agent

为什么反而写不好？

Agent Teams 的分工是隐式的 。哪些文件放在一起、谁先写谁后写，全靠主 Agent 读完需求后在推理里揣测。

可结构信息是一定存在的：任务本身就带着结构，每个文件要定义什么、依赖谁，有经验的工程师看一遍需求就能判断。LLM 隐式推导时，揣测的其实就是这些结构。

问题就来了。研究人员观察到两种情况：

结果就是 Agent Teams 跑得更快，通过率却反而更低。Anthropic 那篇博客也有类似的结论：Agent 之间来回交接像一场「传话游戏」，互相依赖的部分最好合并。 与其靠隐式推理，不如显式地用上结构信息 。

02 怎样才算拆对

计算与通信的权衡

拆分本身是一种权衡。分得越细，能同时开工的文件越多；但被切开的依赖也越多，每一条都要在 Agent 之间交接接口，既费时间，也容易对不上。

在分布式计算里，这叫计算与通信的权衡，已经被研究了几十年。但到了多 Agent 系统，已有工作关注的多是 Agent 之间怎么通信、怎么编排，很少有人研究任务一开始该怎么切给各个 Agent。论文把这个权衡写成了分工的优化目标：好的分工，要在并行带来的提速和交接带来的开销之间找到平衡点。

计算与通信的权衡（示意）：分得越细，关键路径 W (P) 越短，被切开的依赖 C (P) 越多，总成本 T (P) 先降后升

03 让结构决定怎么拆

CoCoder 的三步分工

CoCoder 分三步完成分工，下面以 CodeProjectEval 中的 bplustree 项目为例。

CoCoder 在 bplustree 上的分工过程

04 实验结果

更快更省钱，通过率也更高

研究人员在 DevEval 和 CodeProjectEval 两个数据集、共 28 个真实项目上做了评估。每个任务都要根据需求文档从零生成整个仓库，用隐藏的单元测试打分，每个项目跑三次取平均。对比方法包括单个 Agent、激进并行（每个文件派一个 Agent）和 Claude Code 的 Agent Teams，基座模型用 Claude Sonnet 4.6 和 GPT-5 Mini。所有方法用的需求文档、基座模型和可见测试修复流程都相同。

和 Claude Code Agent Teams 对比，CoCoder 在两个数据集上的通过率全线领先：用 Claude Sonnet 4.6 时，DevEval 上是 73.3% 对 60.0%，CodeProjectEval 上是 39.4% 对 29.6%，同时 速度最多快 1.41 倍、成本最多省 18% ；换成 GPT-5 Mini，通过率优势进一步拉大到 14.0 和 17.8 个百分点。

两个基座模型下各方法的通过率，柱顶为相对单个 Agent 的加速比，柱内为每个任务的 API 成本（美元）

通过率能提高，是因为接口出错的机会少了 。依赖紧密的文件由同一个 Agent 来写，接口由它自己保持一致；跨组的下游文件要等上游写完才开工，拿到的是真实写出来的接口。

分工的问题不会因为模型变强就自己消失 。两个模型下，CoCoder 的通过率都比 Agent Teams 高；模型越强，按结构分工的收益越多体现在速度和成本上。

显式的结构信息还能补上模型能力的不足，让小模型也能做好 。GPT-5 Mini 配上 CoCoder，在 CodeProjectEval 上的通过率（34.1%）和单个 Sonnet 4.6 Agent（34.0%）持平。

依赖越密，收益越大 。文件之间牵连越多，CoCoder 多通过的测试往往越多；只有一两个文件、没什么可并行的项目，一个 Agent 就够了。

依赖越密，CoCoder 多通过的测试越多（GPT-5 Mini，CodeProjectEval）

从「让 LLM 凭感觉拆」到「按结构信息拆」

在更复杂的工业级项目里，这套拆分方法还有用吗？

任务很大时，图的层级对应 Agent 的层级

多个 Agent 一起写代码划不划算，不在于派多少个 Agent，而在于怎么分：把结构信息摆到明面上，按结构来拆，耦合紧的放在一起，耦合松的拆开并行，再按依赖安排开工顺序。

这和庖丁解牛是一个道理：顺着牛的纹理下刀，一把刀用了十九年还像新的。 多 Agent 分工也是如此，顺着任务本来的结构，在耦合最弱的地方下刀，并行才划算 。

参考链接： https://www.claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop https://openai.com/index/navier-stokes-solution/
