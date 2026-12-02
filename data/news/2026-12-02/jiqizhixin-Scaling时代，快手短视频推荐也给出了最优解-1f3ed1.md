# Scaling时代，快手短视频推荐也给出了最优解

- 来源：机器之心
- 时间：2026/12/02 17:53
- 链接：https://www.jiqizhixin.com/articles/2026-12-02-11

短视频重排模块是快手推荐链路承上启下的关键模块，位于推荐链路服务端末尾，决定（电商、直播等插入内容之外的）自然视频的展现顺序和位置。业务上，重排既要负责对前链路挑选的候选视频进行排列组合，又要负责满足用户在连续下刷列表时的各种需求。

与前链路召回和精排的单点（即 itemwise）价值独立建模不同，重排阶段更加注重视频之间的组合搭配，需要 建模列表整体的（即 listwise）组合价值 。其经典优化目标包括但不限于列表多样性建模、长短视频平衡、列表级多目标建模、体感连贯性等各种策略目标。针对这一 listwise 组合优化问题，快手消费策略算法团队的前期探索逐渐形成了 Generator-Evaluator 两阶段架构。然而，传统的模型和策略迭代逐渐出现边际收益递减、计算冗余、候选视频完备性不足等性能瓶颈。

随着大模型 Scaling 和生成模型的不断发展，算法团队决定从原先的 “简单策略和 rerank 小模型” 升级成 “ Scaling 友好的生成式 listwise 建模 ”，在推荐领域深水区持续探索算法迭代方向，突破现有瓶颈，并形成了一套完整的方法论。

本文介绍了团队在这一升级过程中产生的核心技术工作和经验认知，包含了 List-item 双空间扩候选、FlashEvaluator 高效高性能列表评估、SWIM 连续刷感知建模、Scaling 友好的 GoalRank/GloRank 生成式重排范式、Pair-item 高效生成模型 PSG、突破顺序自回归过程的生成范式 UniRank。相关项目成果是连续两年的推荐算法业务核心时长目标主要贡献者，2026 年主时长目标算法贡献度占比更是超过 50%。

同时，相关技术工作产出 14 篇 CCF-A/B 类论文以及 1 篇商科论文 ，覆盖 NeurIPS（4 篇）、ICLR（2 篇）、WWW（2 篇，均为 Oral）、KDD（3 篇）、SIGIR（1 篇）、CIKM（2 篇，均为 Oral）及 ICIS（1 篇）。其中，GloRank 获 CIKM 2026 最佳学生完整研究论文奖（Best Student Full Research Paper）。

1.1 重排：序列生成建模

与传统召回和精排「用户历史序列建模 + 单点预估 Next-Item Prediction (NIP)」的建模问题不同，重排问题则更加类似搭积木，注重视频之间的组合搭配和用户连续刷的体感建模，重点关注「用户未来交互序列的生成」，即 Next-List Predicction（NLP）。

该问题的主要建模挑战有二：

巨大的序列生成空间 ：在快手短视频场景下，item 候选集大小 ，生成列表大小 K>5，对应的排列组合空间大小 （百亿量级），从如此巨大的空间中挑选一个最优列表进行透出是一个极具挑战性的任务。

序列价值评估准确率瓶颈 ：不仅需要考虑单个视频的独立评估打分，也要考虑组合曝光用户体验到的整体价值，包括但不限于多样性建模、长短视频平衡、列表级多目标建模、体感连贯性。若使用贪心方法（如 top-K selection 或自回归 beam search）进行列表生成极易陷入局部最优解，而最优序列并不一定会把最优 item 放到最前面，所以如何准确预估序列整体价值亦是一个极具挑战性的任务。

图 1 - 序列组合生成问题建模和主要瓶颈

1.2 前期工作：Generator-Evaluator 两阶段重排架构

经过多年发展，重排阶段基本形成了 Generator-Evaluator 两阶段架构 [13]，该架构也是现有工业级解决方案的主流选择：

图 2 - 基础 Generator-Evaluator 两阶段重排架构

Generator（生成器）阶段 ：多个生成器并行产生列表候选，并进行高效的 list 排列组合空间探索：使用尽可能少的计算资源，探索到尽可能高质量的列表组合。之前，优化的主要思路是 list 扩候选并尽量在扩候选的时候增加互补性较强的生成器 [13] ，提升在复杂列表排列组合空间的探索程度，并通过差异化生成突破局部最优瓶颈。前期验证有效的生成器包括但不限于：精排原序、多目标打分融合模型、候选集交叉建模 PRM [a]、Slate 生成模型 GFN4Rec [b]、RL-based 留存建模 [c][d]、RL-based 长期价值建模 [e][f][15]，和其他业务模型。

Evaluator（判别器） ：评估用户和各业务反馈 reward，并依此选择透出列表，早期探索的主流思路是 尽可能充分挖掘视频之间关联信息以及与用户满意度直接相关的辅助目标 ，包含但不限于：列表级多目标建模，列表多样性建模、长短视频平衡、内容生态策略、体感连贯性建模、长期交互累计价值建模 [e][f][15]、基于 RL 的留存建模 [c][d]，和其他各业务评估。

1.3 瓶颈、挑战和方案概述

随着大模型 Scaling 和生成模型的不断发展，以及前期 list 扩候选思路的初步验证 [13]，算法团队决定将重排从原先的 “简单策略和 rerank 小模型” 升级成 “ Scaling 友好的生成式 listwise 建模 ”。项目推进在现有 Generator-Evaluator 框架下进行，升级迭代的过程中也遇到多个技术挑战，算法团队则针对性的在基建层、评估层、生成器层提出了多个落地验证成功的解决方案：

图 3 - KwaiRerank 项目关键技术迭代，具体内容见第二章

针对基建整体架构层面 —— List-item 双空间同步扩候选 Scaling

团队前期基于整个系统不断快速扩充序列 List 的经验，提出了 “大规模候选下的 listwise 推荐”。但在扩充过程中发现 list 扩候选会受到 item 候选集限制，存在边际收益性能瓶颈，典型的问题是「重排模型希望在列表某个位置填充某类视频，但候选集没有对应供给」。

【方案】List-item 双空间同步扩候选，释放组合优化链路空间，为模型 Scaling 做好基建准备。

针对列表评估阶段 Evaluator—— 更高效准确的序列评估建模

在评估效率层面 ，现有评估模型计算冗余过多，复杂度随 list 增加而线性增加，在 list 扩候选背景下可支撑的 list 探索数量有限。

【方案】FlashEvaluator [2] —— 高性能高效序列评估架构。

在评估精度层面 ，扩候选同样意味着对评估器准确率的更高要求，因此需要持续提升其用户行为和心智的建模能力。

【方案】SWIM [6] —— 对用户连续刷有感知的精细化 listwise 评估。

针对列表生成阶段 Generator—— 应对解空间增长的生成范式演进

在生成器最优列表探索能力优化上 ，现有的多生成器组合探索方案存在共同瓶颈，包括：对 Evaluator 最优点无感知、对其他候选列表无感知、模型架构不具备 Scaling 适配能力、动作空间重复探索且冗余计算严重。

【方案】GoalRank [8]/GloRank [7] —— 扩候选背景下的模型架构优化，首次在理论和实验上同步验证 list 空间探索 scaling 能力。

在生成器效率优化上 ，基于自回归的生成过程计算复杂度高，时延重，且贪心 beam search 过程缺乏突破顺序生成局部最优的能力。

【方案】PSG [1] —— 基于 Pair-item 的高效序列生成

在生成器的 item 填充过程优化上 ，贪心自回归 Beam Search 极易陷入局部最优解，业界目前也缺乏有效突破这一建模范式的手段。

【方案】UniRank [4] —— 实现从 next-item 填充到 next-(item,position) 填充的建模迭代，建立更通用的列表构造过程范式。

核心技术产出

2.1 基建：List-item 双空间协同扩候选

前期 list 扩候选 [13] 初步验证了增大列表空间探索数量的有效性，算法团队在重排模拟器和真实线上小流量初、试探性实验都发现了重排推荐效果随列表探索数量单调递增的规律，但在优化到一定阶段后也观察到了边际收益递减拐点的现象，意味着 单纯进行 list 扩候选会遇到瓶颈 ：

图 4 - （左）重排模拟器观测到用户 reward 随 list 扩候选而增加，但会出现明显拐点；（右）线上流量观测到用户时长与 list 候选数量正相关，但同时计算复杂度上升带来的响应瓶颈更加明显。

针对 list 扩候选拐点，算法团队进一步实验发现其并不是常规的边际收益递减现象，而是与重排的 item 候选集 的大小和复杂度直接相关， 同步增加 item 候选数量则可以看到拐点逐渐后移甚至消失的现象，缓解前链路带来的性能损失 ，缓解收益瓶颈问题：

图 5 - Candidate item 扩候选与 list 扩候选的关系

为此算法团队在基建上 同时进行 list 扩候选和 item 扩候选 ，在允许生成器扩大 list 生成数量的同时增加前链路允许透传的 item 供给数量，缓解「重排模型希望在列表某个位置填充某类视频，单候选集没有对应供给」的问题。

List-item 双空间协同扩候选是重排特有的 scaling 基建问题，有较为严格的理论和实践验证基础。Item 扩候选是为了提升重排 list 探索的上限，而 list 扩候选则是为了提升探索到该上限的可能性，两者需同步推进，为后续模型 scaling 打好基础。

2.2 更高效准确的序列评估建模

2.2.1 FlashEvaluator [2] —— 高效的序列评估架构

在 list 扩候选的大背景下， 传统的逐条独立评估 list 的范式存在大量重复和冗余的计算，时间复杂度和计算复杂度与 list 的候选数量线性相关 ，scaling 方案推进面临巨大挑战。因此在现有资源限制下，仍要突破 evaluator 算力瓶颈则需要更高效高性能的评估模型架构。

图 6 - （左）Evaluator 基准模型，每个 list 独立计算；（右）FlashEvaluator，用户特征侧保持不变，但不再单条 list 作为输入，而是输入重排 item 候选集合，每个 item 计算一次表征后在 list 表征计算时共享。

为此，算法团队设计全新的 FalshEvalautor 架构，借鉴 KVcache 的思想，避免相同的部分重复计算，从而降低计算量。核心思路有两点：

每个 item 只计算一次表征，然后在 list 之间共享 ，这一改进将对应模块计算量从线性降低到次线性；

所有候选 list 并行计算，通过共享 item 表征构建 list 表征后，可以通过增加 list 之间的特征交叉进一步减少独立预估带来的额外误差。

线上实验可以看到 QPS 和 latency 性能都显著优于 baseline，推荐性能也有提升：

图 7 - FlashEvaluator 在线上带来 QPS 和 Latency 性能提升

离线 ablation 分析也可以看到额外增加 list 之间特征交叉之后还可以进一步提升推荐效果：

FlashEvaluator 从计算效率优化出发，在提升评估准确率的同时为 list 扩候选提升了天花板。

2.2.2 SWIM [6] —— 连续刷有感知的精细化 listwise 建模

团队当前重排场景是针对一刷进行建模，但是在真实推荐场景中，用户的内容消费行为呈现出强烈的上下文连续性和短期兴趣一致性，因而团队如果只建模一个请求粒度就会忽略了用户行为中的跨刷行为依赖性，而 现有 listwise 预估对用户持续浏览意愿缺乏建模 ：视频是按照请求粒度下发给用户，每次请求下发一个 List，但用户在某个请求的浏览过程中可能退出，所以这次请求可能没有完整的展现给用户

图 8 - 用户连续刷意愿随交互时间降低，且可能在任意视频交互过程中退出。

每一个请求 (list) 的价值的期望可以拆分为 用户浏览 (停留) 意愿 与浏览过后 item 的消费价值 的积分，因而我们需要建模两部分内容：用户当前的浏览意愿和当前视频的消费价值。

图 9 - 连续刷概率消偏建模 SWIM

用户是基于前序浏览的内容以及个人的环境情况等决定是否继续浏览，如果不继续，则视频的价值也无法体现出来。因此建模方案的核心是： 列表的期望价值 = 按位置求和（持续刷到某个位置并退出的概率 * 到达后的条件收益） 。即：

SWIM 离线观测预估精度显著高于精排，线上在 FlashEvaluator 基础上进一步提升时长和长期留存收益，具体见论文 [6]。

2.3 应对解空间增长的生成范式演进

图 10 - 生成式重排范式演进

2.3.1 GoalRank [8]/GloRank [7] —— 面向 Scaling 的生成范式和对齐训练方案

生成式重排最早可追溯到机器学习领域生成式建模兴起的阶段，逐渐诞生了基于 VAE、GAN、自回归和扩散模型的解决方案 [g]，虽然在实际生产环境中收益并不稳定，但也形成了通过生成式 list generator 探索大规模 list 空间的主要思路，为 Generator-Evaluator 两阶段框架的诞生奠定了基础。快手推荐重排在这一方向上也一直保持前沿。

在 list 扩候选背景下，G-E 两阶段当前仍然使用多路 Generator 各司其职的设计，严重影响了列表动作空间的有效探索能力：

仅根据用户后验反馈学习， 对后续 Evaluator 如何进行曝光和 Evaluator 最优点无感知，G-E 两阶段一致性较差；

仅根据曝光列表进行学习， 对未曝光的其他候选列表无感知；

大部分 Generator 并 不具备配套的模型架构 scaling 能力 ；

多个 Generator 容易生成重复列表，链路 存在大量冗余的列表探索 ；

重排主要针对 ID 候选集进行建模， 缺乏针对随候选集波动的鲁棒性 ，难以适配 list-item 双空间协同扩候选需求。

GoalRank/GloRank 解决方案 [8][7]：

使用现有 列表 Evaluator 作为 reward model 引导 Generator 训练 ，需要 soft 处理来更好的构建目标概率分布，优化方案思想类似 GRPO，最终使 Generator 对 Evaluator 有更好的感知，保障链路一致性。

现有 多召回链路可用于生产候选 list 集合 作为训练数据中候选列表 rollout 的补充内容，使训练出来的 Generator 复现现有链路的动作探索能力。

使用 一路大召回模型代替多路小召回 ，使用 scaling 友好的模型架构（e.g., decoder-only transformer）。

Infer 时 通过单模型 Beam Search 避免重复计算相同的列表探索。

从 Item ID 空间表征升级为通用 SID 空间上的列表生成，在 list 粒度上仍保持自回归生成，但在 item 粒度上进行 SID 联合判别， 通过通用 SID 空间上的列表级建模减少 item 候选集波动对重排生成效果带来的误差。

图 11 - 列表生成模型训练框架图

该方案在级联链路和 OneRec 链路都验证了有效性，显著提升 App 时长和长期留存，并且后验分析发现 GoalRank/GloRank 生成的 list 数量越多（或占比越高）提升效果越明显。

GoalRank 相关论文 [8] 也 首次在理论和实验上共同验证了列表生成模型 Scaling 能力 ，为未来重排模型继续升级提供了有效性证明：

图 12 - GoalRank 与前沿 rerank 方案的 Scaling 能力离线实验对比。

附：相关公众号文章见 此链接 。

GloRank 相关论文 [7] 也从理论和实验上共用验证了通用 SID 空间建模列表的可行性和优越性，并获得 CIKM 2026 Best Student Full Research Paper！

2.3.2 PSG [1] —— Pair-item 高效生成

列表的 item 填充过程是决定重排模型设计、数据构建、训练目标和推理过程的主要因素，在 GoalRank/GloRank 架构基础确定之后，重排面临新的挑战： 自回归过程计算复杂度高、贪心生成导致局部最优、单向生成缺乏反向建模能力 。

为此，算法团队提出了 基于 pair-item 的填充方案 PSG [1] ：

每两个 item 进行 token 化建模，原本生成 K 个 item 的 decoder 任务 时间复杂度将会减半 变成 K/2 步生成，相应的空间损耗仅从 100 变为 100^2，在模型承受能力范围之内；

同时 pair-item 联合建模 增加了模型的双向建模能力 ，也有助于突破局部最优解，pair 最优并不一定要求第一个 item 最优。

图 13 - （左）Item 粒度 K 步自回归；（右）Pair-item 粒度 K/2 步自回归

PSG 方案需要额外训练 pair-token，我们将 realshow 序列中的视频两两组成 Pair，并依据长播行为构造双播 Pair、单播 Pair、零播 Pair 三分类任务进行监督训练，预训练得到 pair-token 表示后，然后用 GoalRank 方式进行后续训练。

2.3.3 UniRank [4] —— 统一生成范式，从 Item 到（item，position）粒度生成

无论 GoalRank/GloRank 还是 PSG，其单向生成过程都存在固定位置顺序生成的模式限制，虽然用户大多是顺序浏览视频列表，但 列表的生成过程并不一定是顺序生成过程即为最优解 。

图 14 - 局部最优现象，整体 list reward 最优列表第一个位置并不一定 item 粒度 reward 最大

团队融合了各种生成方案的优缺点，统一了重排生成范式中的动作探索方案，形成了 基于（位置，视频）联合置信度的非固定位置填充过程的通用建模方案 —— UniRank [4] 。使模型拥有了自行判断是否「先填充后面再填充前面」的能力。

图 15 - （a）UniRank 通用模型架构，每一步推理对所有位置所有 candidate 计算（item-position confidence）；（b）UniRank 推理过程，包括空列表填充阶段和满列表修改阶段

此外，团队通过 UniRank 框架对比分析了传统 item 填充过程方案的区别和主要性能瓶颈：

自回归生成（如 GoalRank [8]/GloRank [7]）：固定 position 从左到右。该方案缺乏双向建模，不易突破局部最优解，需要配合生成过程优化进一步提升推荐效果。

非自回归生成（如 PRM [a]、GoalRank/GloRank+MTP、DCDR [h]）：仅推理一次，然后同时对所有位置进行 item 选择或替换。该方案推理效率高，但推荐效果并非最优。若改为多次推理进行 item 替换，则误差可能进一步扩大。

图 16 - UniRank 视角下的自回归和非自回归列表生成

Unirank 将不同范式取长补短，通过 item-position 空间建模达到非自回归方法的双向建模优势，打破局部最优瓶颈，并认为从空列表生成比从精排原序进行更改更有效，减少误差扩散和生成不稳定性。

3.1 总结

KwaiRerank 的探索围绕一个核心问题展开： 如何在庞大的组合空间中，高效生成整体价值更高的视频列表 。相比单个视频的独立打分，列表级推荐不仅需要考虑内容之间的组合关系，还受到候选供给、评估准确性与生成效率的共同制约。因此，重排能力的提升不能只依赖单个模型或单一规模的扩展，而需要让候选空间、评估能力与生成方式协同演进。

围绕这一思路，团队通过 List-item 双空间扩候选丰富可探索的组合，以 FlashEvaluator 和 SWIM 提升列表评估的效率与准确性，再通过 GoalRank/GloRank、PSG 和 UniRank，分别探索生成目标对齐、配对生成与非固定位置填充。这些工作的共同目标，是在有限资源和时延约束下，缓解候选供给不足、评估偏差与搜索受限带来的性能瓶颈，让规模扩展更有效地转化为推荐收益。

相关技术已在多级推荐链路与 OneRec 链路中得到落地验证，相关研究形成了 14 篇 CCF-A/B 类会议论文及 1 篇商科会议论文（详见附录 A）。实践也表明，大语言模型领域的部分模型架构、训练方法与数据构造经验，可以为列表生成提供借鉴；LLM 辅助的内容理解与用户画像推理，则为推荐提供了互补信息与隐式信号 [10][12][14]。从真实业务问题出发提出方法，再通过理论分析、离线实验与线上反馈检验其有效性，构成了这套技术持续迭代的基础。

3.2 未来工作

重排能力的进一步提升，需要从单一模块优化走向全链路协同。前链路的候选供给与后链路的处理都会影响最终推荐效果，因此，提升各阶段目标与决策的一致性，仍是后续探索的重点。结合重排与 OneRec 系列工作的 Scaling 经验，团队将进一步研究候选规模、模型规模与搜索计算量之间的协同关系，在效果、时延和资源约束下评估联合 Scaling 的收益与成本，选择合适的扩展方向。

在架构层面，团队也将探索 Generator-Evaluator 向 Generator-only 演进的可能性：让 Evaluator 仅在训练阶段提供指导，由 Generator 在线上直接生成列表。这一路径能否成立，取决于评估器的准确性、生成器对评估目标的学习能力，以及具体场景对稳定性和容错的要求，仍需通过实验验证其效果与适用边界。

无论规模如何扩展、架构如何演进，评估分数与真实用户满意度之间的差距，始终是推荐系统需要面对的核心挑战。未来，团队将结合强化学习、大语言模型、智能体与社会计算等领域的方法，围绕用户理解、记忆建模、持续学习及可信推荐等方向持续探索，让列表生成与评估更贴近用户的真实需求，在推荐效果、长期体验与内容生态之间寻求更好的平衡。

消费策略算法部是负责快手短视频推荐的核心算法团队，致力于用强化学习、因果推断、增益模型、跨域学习、元学习、图模型、运筹优化、博弈机制、端上智能等前沿技术持续优化用户的内容消费体验，提升用户对平台粘性和大盘 DAU，不断改进冷启动和大盘流量分配机制，促进社区生态的长期繁荣与多种营收指标共同提升。

团队负责场景覆盖快手单列、双列、关注、同城等核心页面。技术成果在 KDD / SIGIR / WWW / NeurIPS / ICLR / WSDM / CIKM 等顶会上发表，并获得 CIKM Best Paper。

成员多来自国内外顶尖高校硕博毕业，很多有国内外头部大厂核心团队经历，不乏头顶快 Star / 阿里星 / 天才少年 / ACM 金牌等光环者，同时团队积累了业内领先的人才和充足的算力，期待加入一起探索 AI 时代的新推荐系统。

A. 项目相关论文列表

[1] Feng, Chao, et al. "PSG: Pair-Space Generation for Efficient Generative Reranking" Accepted by KDD 2027.

[2] Feng, Chao, et al. "FlashEvaluator: Expanding Search Space with Parallel Evaluation" Accepted by KDD 2027.

[3] Jia, Pengyue, et a. "Anticipating Advertisement Insertion for Mixing-Aware Reranking" In submission.

[4] Jia, Pengyue, et al. "UniRank: Unified List-wise Reranking via Confidence-Ordered Denoising." Accepted by NeurIPS 2026.

[5] Li, Chenxu, et al. "KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation." Accepted by NeurIPS 2026.（校企合作）

[6] Pu, Yuanhao, et al. "SWIM: Step-Wise Integrated Measure for Session-supervised List Evaluation in Generative Re-ranking" CIKM 2026.

[7] Jia, Pengyue, et al. "GloRank: Generative Reranking for Deep Recommender Systems via Global Identifier Generation." CIKM 2026. (Best Student Full Research Paper)

[8] Zhang, Kaike, et al. "Goalrank: Group-relative optimization for a large ranking model.", ICLR 2026.

[9] Mao, Wenyu, et al. "Denoising Neural Reranker for Recommender Systems." ICLR 2026.（校企合作）

[10] Wu, Jinke, et al. "GUIDER: Generative User Interest Discovery via Explicit Reasoning with Large Language Models" KDD 2026.

[11] Hu, Guoqing, et al. "Fading to Grow: Growing Preference Ratios via Preference Fading Discrete Diffusion for Recommendation.", NeurIPS 2025.（校企合作）

[12] Yu, Qing, et al. "Who You Are Matters: Bridging Interests and Social Roles via LLM-Enhanced Logic Recommendation.", NeurIPS 2025.

[13] Yang, Hailan, et al. "Comprehensive list generation for multi-generator reranking.", SIGIR 2025.

[14] Chen, Kejun, et al. "Individualized Value Discovery using LLMs for Short Video Recommendation.", ICIS 2025. （注：商科）（校企合作）

[15] Wang, Xiaobei, et al. "Value function decomposition in markov recommendation process.", WWW 2025.

[16] Mao, Wenyu, et al. "Distinguished quantized guidance for diffusion-based sequence recommendation.", WWW 2025.（校企合作）

B. 其他 references

[a] Pei, Changhua, et al. "Personalized Re-ranking for Recomemndation", RecSys 2019.

[b] Liu, Shuchang, et al. "Generative Flow Network for Listwise Recommendation", KDD 2023.

[c] Cai, Qingpeng, et al. "Reinforcing User Retention in a Billion Scale Short Video Recommender SYstem", WWW 2023 Companion.

[d] Liu, Ziru, et al. "Modeling User Retention through Generative Flow Networks", KDD 2024.

[e] Liu, Shuchang, et al. "Exploration and Regularization of the Latent Action Space in Recommendation", WWW 2023.

[f] Cai, Qingpeng, et al. "Two-Stage Constrained Actor-Critic for Short Video Recommendation", WWW 2023.

[g] Liu, Weiwen, et al. "Neural Re-ranking in Multi-stage Recommender Systems: A Review" IJCAI 2022.

[h] Lin, Xiao, et al. "Discrete conditional diffusion for reranking in recommendation" WWW 2024.
