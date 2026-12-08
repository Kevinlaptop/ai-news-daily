# 刚刚，NeurIPS 2026最佳论文出炉！

- 来源：机器之心
- 时间：2026/12/07 17:44
- 链接：https://www.jiqizhixin.com/articles/2026-12-07-14

NeurIPS 2026 最佳论文（Main Track）出炉了！

本届大会是 NeurIPS 首次在三个会场同时举办，其中主会场于 12 月 6 日、在澳大利亚悉尼举行。另外还有两个卫星会场，分别位于美国亚特兰大与法国巴黎。这也导致今年的 Best Paper 展示宣讲也会发生在不同的会场。

四篇获奖论文具体如下：

论文 1：Scale-Sensitive Shattering: Learnability and Evaluability at Optimal Scale

作者：Shashaank Aiyer、Yishay Mansour、Shay Moran、Han Shao、Tom Waknine

机构：马里兰大学、特拉维夫大学、以色列理工学院、Google Research

论文简介：本文研究实值函数类实现一致收敛和可学习性的最优尺度。主要成果是对 PAC 学习基本定理进行了尺度敏感的推广：对于任意有界实值函数类，以及任意 γ > 0，以下三个条件彼此等价：在尺度 γ 下实现一致收敛；在尺度 γ/2 下实现不可知学习（Agnostic Learnability）；以及在所有满足 γ′ > γ 的尺度上，fat-shattering 维数均为有限值。

这一结果回答了 Anthony 和 Bartlett 在 1999 年出版的著作中提出的一个问题，即学习能力所对应的精确尺度关系。研究同时否定了该书中归于 Phil Long 的一个猜想：不同尺度之间不可避免地存在 2 倍的乘法差距。此外，本文改进了 Bartlett 和 Long 于 1998 年发表的研究所给出的上界，消除了其中存在的这一尺度损失。

这项工作的关键技术在于，直接对经验 ℓ∞ 覆盖数（Empirical ℓ∞ Covering Numbers）给出上界，避免了传统方法中通过打包数（Packing Numbers）间接推导覆盖数的过程。基于这一方法，本文进一步获得了关于 fat-shattering 尺度 γ 的精确渐近度量熵界限：在尺度 γ/2 下，度量熵已经可以达到 O (log² n)；在尺度 2γ 下，则可以达到 O (log n)。

论文 2：Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models

作者：Boxin Wang, Chankyu Lee, Nayeon Lee, Sheng-Chieh Lin, Wenliang Dai, Yang Chen, Yangyi Chen, Zhuolin Yang, Zihan Liu, Mohammad Shoeybi, Bryan Catanzaro, Wei Ping

机构：英伟达

论文地址： https://arxiv.org/pdf/2512.13607

论文简介：构建具备通用能力的推理模型，需要借助强化学习（RL），但不同领域之间存在显著差异，包括模型在推理阶段生成的回答长度差异，以及结果验证所需时间的不同。这些差异增加了强化学习基础设施的复杂度，拖慢训练速度，也让训练课程设计（例如逐步延长模型回答长度）和超参数选择变得更加困难。

本文提出一种按领域逐步推进的级联强化学习方法（Cascade RL），并以此训练出 Nemotron-Cascade。该模型能够同时支持指令模式和深度思考模式，在深度思考模式下，其性能与专用思考模型相比没有差距。不同于传统方法将来自不同领域的异构提示词混合在一起训练，Cascade RL 按照领域顺序依次开展强化学习。这种方式降低了工程实现的复杂度，并在多个基准测试中取得了领先表现。

研究还发现，将基于人类反馈的强化学习（RLHF）作为对齐训练的前置步骤，能够显著提升模型的推理能力，其效果远超单纯的偏好优化。随后开展的分领域可验证奖励强化学习（RLVR）阶段，很少会损害模型在此前领域已经取得的基准测试成绩，甚至可能进一步提升这些成绩。

经过强化学习训练后，14B 参数的 Nemotron-Cascade 在 LiveCodeBench v5、v6 和 Pro 三个版本上的表现均超过了其监督微调（SFT）教师模型 DeepSeek-R1-0528，并在 2025 年国际信息学奥林匹克竞赛（IOI）中达到银牌水平。研究团队同时公开了完整的模型训练方案和数据配方。

论文 3：Geometry-Aware Similarity Metrics for Neural Representations on Riemannian and Statistical Manifolds

作者：N Alex Cayco-Gajic, Arthur Pellegrino

机构：法国巴黎高等师范学院

论文地址： https://arxiv.org/pdf/2603.28764

论文简介：本文提出了一种新的神经网络表征比较方法：Metric Similarity Analysis（MSA，度量相似性分析）。它试图解决一个长期存在的问题：两个神经网络完成同一任务时，即使内部表征看起来非常相似，也不意味着它们采用了相同的计算机制。

目前常用的表征相似性分析方法包括：

CKA（Centered Kernel Alignment）：中心化核对齐，用于衡量不同神经网络内部表征的相似程度。

RSA（Representational Similarity Analysis）：表征相似性分析，通过比较神经活动或网络表征之间的关系结构，判断不同系统是否形成了相似的表征。

这些方法主要关注神经网络隐藏状态空间中的外在几何结构（Extrinsic Geometry）。但它们可能忽略一个重要问题：数据本身往往分布在一个内在维度更低的流形上，神经网络真正执行的计算，体现在它如何改变这个流形的几何结构。

为此，本文引入黎曼几何工具，直接比较神经表征所对应流形的内在几何结构，从而识别传统相似性指标可能遗漏的计算差异。简单来说，传统方法主要比较两个网络形成的表征有多相似；MSA 进一步比较它们如何改变输入数据的几何结构，以及这种变化是否反映了相同的计算过程。

论文 4：Targeted Review for AI-Assisted Biodiversity Surveys: Active Continuous-Score Occupancy Modeling

作者：Timm Haucke, Lauren Harrell, Justin Kay, Mary Clapp, Sara Beery

机构：MIT、Google Research、鸟类种群研究所（The Institute for Bird Populations）

论文地址： https://arxiv.org/pdf/2609.25657

论文简介：本文的核心贡献是提出 ACORN（Active Continuous-Score Occupancy Modeling），让 AI 辅助生态调查时，能够根据最终科研分析的需要，决定哪些数据最值得交给人类专家复核。它关注的是一个很实际的问题：AI 可以快速处理海量野生动物照片和声音，但分类错误可能影响科学家对物种分布及其环境关系的判断。ACORN 试图把有限的人类标注资源用在最有价值的地方。

NeurIPS 2026 最佳论文亚军（Best Paper Runners-Up）及重点推荐的可复现性研究论文（Highlighted Reproducibility Paper）。

1、Prediction Under Imperfect Compression: A Theory of Approximate MDL

作者： Qian Li、Xinyu Mao、Shang-Hua Teng、Guangxu Yang

机构： 深圳市大数据研究院、南加州大学（USC）

论文地址： https://arxiv.org/abs/2606.04834

论文简介： 经典最小描述长度（MDL）理论建立了数据压缩与可靠预测之间的数学联系，但现实中的机器学习往往无法实现最优压缩。该研究证明，在满足一定正则化条件时，即使压缩存在固定的近似误差，模型仍然能够实现可靠的长期预测；而乘性近似则无法提供普遍的预测保证。这项工作弥合了经典压缩理论与实际机器学习计算约束之间的鸿沟，也为理解压缩与预测的关系提供了新的理论基础。

2、Uniform-in-Time Weak Propagation of Chaos in Shallow Neural Networks

作者： Margalit Glasgow、Joan Bruna

机构： 麻省理工学院（MIT）、纽约大学（NYU）

论文地址： https://arxiv.org/abs/2605.22010

论文简介： 该研究聚焦有限宽度神经网络与理想化无限宽度神经网络之间的关系。研究者建立了一种在整个训练过程中均有效的误差界，证明在特定条件下，即使经过长时间训练，有限宽度神经网络的输出仍然能够逼近无限宽度网络的平均场动力学。这项研究为理解神经网络的长期训练行为、网络宽度、样本数量及训练步数之间的关系提供了新的数学工具。

3、Evaluating the Evidence Trace of NeurIPS 2025 Contributions with Agentic Code Auditing

作者： Pascal Iversen、Ferdous Nasri、Bernhard Y. Renard、Katharina Baum

机构： 柏林自由大学、哈索・普拉特纳研究所（HPI）等

论文地址： https://openreview.net/forum?id=xjCJY8Xxcm

项目地址： https://github.com/PascalIversen/auditowl-neurips2025

论文简介： 研究者开发了一套名为 AuditOwl 的自主 AI Agent 代码审计框架，并随机抽取 NeurIPS 2025 主赛道的 100 篇实证研究论文进行审计。结果发现，只有 87 篇论文提供了可获取的代码，仅有 8 篇论文的所有被追踪实验结果都能找到对应的实现代码。AI Agent 共发现 609 处问题，其中 388 处被评为中高严重程度，主要涉及代码缺失、论文与代码描述不一致、技术 Bug 及研究方法缺陷。该研究展示了 AI Agent 辅助学术同行评审、提升科研可复现性的潜力。

值得一提的是，该论文还获得了机器学习可复现性会议（MLRC 2026）的最佳论文奖。

评测与数据集Track获奖论文

这是 NeurIPS 2026 评测与数据集赛道（Evaluations & Datasets Track） 的获奖名单，包括一篇最佳论文和两篇最佳论文亚军。

今年该赛道由原来的 Datasets & Benchmarks Track 更名而来，共收到 3757 篇有效投稿，同比增长超过 80%，最终接收 970 篇论文，接收率为 25.8%，其中仅有 15 篇获得 Oral。

最佳论文（Best Paper）

MoveBench: A Benchmark for Global-Scale Wildlife Movement Forecasting

作者： Justin Kay、Shir Bar、Ellen O. Aikens、Martin Becker、Francesca Cagnacci、Juliet Cohen等 31 位作者

机构： 麻省理工学院（MIT）、怀俄明大学、马尔堡大学、耶鲁大学、哈佛大学等

论文地址： https://arxiv.org/abs/2609.15780

论文简介： 研究者推出了首个大规模野生动物概率性移动预测基准 MoveBench，涵盖全球 127 个国家、110 个物种、800 多个动物个体的 260 万个 GPS 位置记录，以及涉及 160 项环境变量的 16 亿个环境栅格数据块。实验发现，现有模型对未见过的动物个体的泛化能力仍然有限，深度学习方法也并不总能超越简单的传统方法。该研究为野生动物迁徙预测、生态系统研究、生物多样性保护等提供了统一的机器学习评测基础。

最佳论文亚军（Best Paper Runners-Up）

1. HABIT: Human-Aware Behavior and Interaction Training Dataset for Robot Manipulation

作者： Jaehwi Song、Suchae Jeong、Byeongguk Jeon、Sungdong Kim、Hyungmok Son、Kimin Lee

机构： 韩国科学技术院（KAIST）、Config

论文地址： https://arxiv.org/abs/2606.31682

项目地址： https://habit-dataset.github.io/

论文简介： 现有机器人操作数据集大多采集于没有人类参与的环境，导致训练出的机器人虽然能够独立完成任务，却难以与人类共同工作。研究者推出了大规模人机交互数据集 HABIT，包含 10563 条操作轨迹、164 小时的双臂操作数据，覆盖 60 项任务和 308 种人机子任务组合。通过引入协作者、同事和监督者三种人机交互角色，HABIT 让机器人能够学习主动避让、协同操作、等待及响应人类行为等能力，为机器人进入真实人类工作环境提供数据基础。

2. Are Evaluation Outcomes Artifacts of Design Choices? Evidence from 1,134 Counterfactual Resume Screening Studies

作者： Nicole Meister、Hannah Cha、Mohammed Alsobay、Alex Chouldechova、P. Alex Dow、Hanna Wallach、Jennifer Wortman Vaughan、Carlos Guestrin、Tatsunori Hashimoto、Solon Barocas

机构： 微软研究院、斯坦福大学等

论文地址： https://openreview.net/forum?id=sy5IWI4jWC

论文简介： 研究者分析了 40 篇关于生成式 AI 简历筛选中性别和种族偏见的论文，将评测设计拆解为 46 个维度，并开展了 1134 项反事实评测实验。结果发现，仅仅改变一些看似合理甚至等价的实验设计选项，就可能使原有研究结论发生逆转，比例最高达到 26%。这项研究揭示了当前生成式 AI 评测体系的脆弱性，并提出通过预测性评测和大规模回顾性分析，提高 AI 评测结果的可靠性。

NeurIPS 2026 时间检验奖（Test of Time Award）

Equality of Opportunity in Supervised Learning

作者： Moritz Hardt、Eric Price、Nathan Srebro

机构（论文发表时）： Google Brain、得克萨斯大学奥斯汀分校、芝加哥丰田技术研究院（TTIC）

发表时间： NeurIPS 2016

论文地址： https://arxiv.org/abs/1610.02413

论文简介： 这篇论文是机器学习公平性研究领域的奠基性工作之一。研究者提出了两个具有深远影响的算法公平性标准：均等化赔率（Equalized Odds）和机会平等（Equality of Opportunity），并给出了通过后处理调整模型预测结果、减少算法歧视的方法。以银行贷款审批为例，对于同样具备还款能力的申请者，算法不应因为其性别、种族等属性而给予不同的贷款获批概率。研究者利用真实的信用评分数据验证了这一方法，探讨了算法公平性与预测准确率之间的权衡。

研究影响： 这项工作将抽象的社会公平问题转化为可量化、可计算、可优化的机器学习目标，为此后十年的算法公平性、AI 伦理、负责任 AI 以及算法偏见评测研究奠定了重要的理论基础。

NeurIPS 2026 Sejnowski-Hinton 奖

Overcoming catastrophic forgetting in neural networks

作者： James Kirkpatrick、Razvan Pascanu、Neil Rabinowitz、Joel Veness、Guillaume Desjardins 等 14 位作者

机构： DeepMind、帝国理工学院

发表时间： 2016 年 12 月首次公开，2017 年 3 月正式发表于《美国国家科学院院刊》（PNAS）

论文地址： https://arxiv.org/abs/1612.00796

论文简介： 神经网络在学习新任务时，往往会因为参数更新而丧失此前习得的知识，这一现象被称为「灾难性遗忘」。受生物大脑突触可塑性机制的启发，DeepMind 团队提出了弹性权重巩固（Elastic Weight Consolidation，EWC）算法，通过识别并限制对旧任务至关重要的参数变化，同时允许其他参数灵活调整，使神经网络能够在学习新任务的同时保留已有知识。研究者在手写数字识别和 Atari 游戏等任务中验证了该方法的有效性。

研究影响： 该论文是持续学习（Continual Learning）领域的经典奠基性工作之一，EWC 也成为后续持续学习研究广泛采用的基线方法。时至今日，如何让大语言模型在持续预训练、微调和自主学习过程中不断获取新知识，同时避免遗忘已有能力，仍然是 AI 领域的重要研究课题。

关于 Sejnowski-Hinton 奖

该奖项于 2025 年首次颁发，旨在表彰过去十年内发表的、借助人工智能研究推动大脑计算理论发展，并对 NeurIPS 社区产生重要影响的论文，奖金为 1 万美元。

这个奖项的诞生颇有故事性。1983 年，Geoffrey Hinton 与 Terrence Sejnowski 曾约定，如果其中一人因玻尔兹曼机相关研究获得诺贝尔奖，就与另一人分享奖金。2024 年，Hinton 获得诺贝尔物理学奖，但 Sejnowski 婉拒了这笔奖金。随后，Hinton 将这笔资金捐赠给 NeurIPS，用于设立这一奖项。
