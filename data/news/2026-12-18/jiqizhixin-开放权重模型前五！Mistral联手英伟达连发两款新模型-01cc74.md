# 开放权重模型前五！Mistral联手英伟达连发两款新模型

- 来源：机器之心
- 时间：2026-12-18T14:28:00+08:00
- 链接：https://www.jiqizhixin.com/articles/2026-12-18-7

本周，开放权重大模型的榜单又变了。

继 DeepSeek 发布 V4.1 Flash 之后，法国 AI 创企 Mistral 也带来了两款新模型： Mistral 5 Nano 和 Mistral 5 Flash ，代号 NemoChonks。

在第三方评测机构 Artificial Analysis 的综合智能榜单上， Flash 与 DeepSeek V4.1 Flash 的得分仅相差 0.2 分，超过了亚马逊此前发布的 Ergo， 成为中国之外得分最高的开放权重模型 。

而总参数量不到 100B 的 Nano ，也跻身 榜单前五 。

这次，Mistral 还找来了一位重量级合作伙伴 —— 英伟达 。

两家公司共同完成了模型的预训练，后训练则由 Mistral 完成。

已经有网友玩起来了。

网友 Noctus 通过 Mistral 5 Flash，在 Mistral 自家的编程智能体 Vibe 中构建了一个可交互的 3D 场景，还原了法国著名地标圣米歇尔山。

用法国的 AI 模型重建法国的地标，倒是很应景。

目前，两款模型的预览版均已开放下载。

这次，Mistral 将 模型效率 作为两款新模型的主要卖点。

其中，Flash 的总参数量为 422.1B，激活参数量为 24.1B；Nano 的总参数量为 95.2B，激活参数量仅为 6.7B。

两款模型均支持图像和文本输入、百万 token 上下文窗口，以及三种不同程度的推理模式。

在 Artificial Analysis 的综合智能评测中， Mistral 5 Flash 在最高推理档位下拿到了 40.4 分 ，与 DeepSeek V4.1 Flash 的 40.6 分 基本持平。

具体来看，Flash 在知识工作、科学推理等任务上表现不错。例如，在考察研究级物理推理能力的 CritPt v2 Hard 基准上，Flash 的得分达到了 53.5，高于 DeepSeek 的 42.0。

不过，在 Terminal-Bench 4.1、FrontierCode 2.0 等编程相关基准上，DeepSeek 依然领先。

相比之下，Nano 的表现可能更值得关注。

在激活参数量与 Qwen3.8-Flash-Next 相近的情况下，Nano 的综合智能指数高出后者 7.5 分。

与 Thinking Machines Lab 此前发布的 Inkling 2 Small 相比，Nano 的总参数量只有后者的约六分之一，得分却更高。

在 Artificial Analysis 的此次评测中，激活参数量低于 16B 的开放权重模型里，还 没有模型能够超过 Nano 的综合智能得分 。

更重要的是，Nano 的量化权重体积约为 58 GiB， 单张英伟达 H100 或 H200 就能部署 。

对于需要在自己的硬件上运行模型的开发者来说，这降低了获取较强模型能力的算力门槛。

两款模型的 API 定价也相当激进：

Artificial Analysis 还统计了不同模型完成评测任务的实际平均成本。

在综合智能水平与 Claude Haiku 5.5 相近的情况下， Nano 的平均任务成本为 0.48 美元，约为 Haiku 5.5 的 四分之一 。

Flash 的平均任务成本为 0.83 美元，约为 Amazon Ergo 的一半，与 DeepSeek V4.1 Flash 的 0.86 美元基本相当。

有网友认为，对于需要反复调用模型的智能体而言，大多数调用并不需要最聪明的模型，一个能力足够、价格便宜的模型就能胜任。

此次两款模型还有一个颇为突出的表现： 网络安全防御 。

在 Artificial Analysis 的 Cyber Index 评测中，Flash 和 Nano 分别拿到了约 65 分和 64 分， 后者几乎追平了规模远大于自己的 Kimi K3.1 Pro 。

而 Nano 完成该评测中单个任务的平均成本仅为 0.36 美元 ，约为 Kimi K3.1 Pro 的 八分之一 。

两款 NemoChonk 均由 Mistral 与英伟达通过 Nemotron Coalition 合作开发，从零开始进行预训练。

Mistral 科学副总裁 Pierre Stock 在接受 TechCrunch 采访时表示，团队此次将相当多的精力投入了注意力机制的设计，以适应智能体任务中的长序列处理需求。

在架构上，两款模型都采用了 高度稀疏的 MoE ，每个 MoE 模块拥有 512 个路由专家，每次激活其中 10 个，另有一个共享专家。

注意力机制则采用了 混合架构 ，将 GDP（Gated DeltaProduct）线性注意力与稀疏注意力相结合，兼顾长序列处理效率与信息检索能力。

两款模型还内置了 多 token 预测模块（MTP） ，支持通过推测解码加快生成速度。

在训练过程中，团队采用了 Muon 优化器 和 MXFP8 精度 ，并使用 MXFP4 对模型的专家权重进行量化，进一步降低部署所需的显存。

已经有开发者对 Mistral 5 的模型架构进行了拆解。

有意思的是，Mistral 在开发新模型的过程中，也在大量使用自己的编程模型。

为了评估模型在实际软件开发中的表现，Mistral 从内部代码库中选出了 200 个未被用于训练的已合并 PR，并将其转化为可验证的编程任务。

在过去一年里，Mistral 的模型在这些任务上的解决率从 Devstral 2 的 6% ，提高到了 Mistral Large 4 的 60% ，如今 Flash 又将这一数字提高到了 77% 。

Mistral 表示，随着模型开始胜任内部代码库中的实际任务，仅在 11 月，其每周代码贡献量就增长了五倍以上。

研发效率的提升，也是 Mistral 能够在 Large 4 发布仅十周后就推出第五代模型的原因之一。

值得一提的是，与此前发布的 Devstral 2 类似，此次两款模型均采用修改版 MIT 许可证。

年营收超过 10 亿美元的组织，以及提供模型即服务（MaaS）业务的企业，需要与 Mistral 另行签署商业协议。

目前，两款模型都还处于预览阶段。Mistral 表示，接下来还会进一步改进模型，继续探索更高效的开放模型架构。

https://techcrunch.com/2026/12/17/mistral-takes-aim-at-chinas-open-ai-dominance-with-two-new-models/

https://x.com/MistralAI/status/2133629913743663493
