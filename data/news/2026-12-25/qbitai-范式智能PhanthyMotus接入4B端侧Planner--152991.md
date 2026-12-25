# 范式智能PhanthyMotus接入4B端侧Planner Phai-E1，官方称无网环境可逼近GPT-6.3 Astra级机器人规划

- 来源：量子位
- 时间：2026-12-25T11:44:33+08:00
- 链接：https://www.qbitai.com/2026/12/519396.html

范式智能团队发布并开源端侧机器人规划模型 Phai-E1

近日，范式智能团队发布并开源端侧机器人规划模型 Phai-E1。该模型接入 PhanthyMotus 具身 Agent 框架运行，参数量 4B，定位为机器人系统推理与规划层模型，主打本地部署、快速响应与无网环境下的长程任务规划。

PhanthyMotus 为范式智能此前发布的跨本体通用具身 Agent 框架，提供多模态感知、技能库、长程规划、执行反馈与异常重规划等模块，并通过卡片式接口连接通用模型、专用小模型与机器人本体。

官方介绍，Phai-E1 后训练数据覆盖 100,000+ 条多类机器人真机与仿真轨迹，训练目标包括规划、任务分解、tool calling 与失败重规划；运行中接入 Agent Loop、MCP 总线与技能库，形成“感知—思考—执行—反馈—重规划”闭环。

评测方面，官方在 LIBERO 及扰动增强版 LIBERO-Pro 基准中给出对照：在 VLA 模型 Pi0.5 不做微调的情况下，将其接入 PhanthyMotus 并由 Phai-E1 担任规划层，Goal、Spatial、Object、10 四项子任务整体平均表现由 0.53 提升至 0.75，高于 Pi0.5 直驱。官方称，该组合在跨场景通用性与异常恢复上亦优于纯 VLA 直驱，并在指定任务上逼近 GPT-6.3 Astra 级云端大模型直驱方案的规划表现。

真机验证中，团队在 Franka 机械臂上完成“拼单词”任务：面对五块朝向不一的字母积木，系统完成朝向判断、排序、逐块放置、偏差自纠与成词校验，全程无云端依赖与人工介入。

目前，Phai-E1 已作为可选 Planner 接入 PhanthyMotus，开发者可选择 Phai-E1 或自选通用大模型作为 Planner，并通过 PhanthyMotus SDK 在端侧部署运行。Phai-E1 权重已同步上线 Hugging Face 与魔搭社区。

Phai-E1 官网：https://phai.phanthy.com/e1 PhanthyMotus 体验入口：https://motus.phanthy.com/zh/updates/phai-e1 Hugging Face：https://huggingface.co/PhaiModelLab/Phai-E1 ModelScope：https://www.modelscope.cn/models/PhaiModelLab/Phai-E1

本文由范式提供，量子位获授权转载，观点归原作者所有。

近日，范式正式举办 PhanthyMotus 生态社区共建计划发布会，宣布其首个通用具身Agent底座从“开源”迈入“多方共建”新阶段。

范式智能技术集团有限公司联合北京睿思智联科技有限公司宣布，一站式生产级 AI 部署平台“模域”正式上线。

范式成为《中国AI算力管理平台技术能力评估，2026》综合评分位列第一的厂商。

持续巩固集团算力基础设施核心优势

成为全球领先的通用人工智能科技公司

扫码关注量子位

量子位 QbitAI 版权所有©北京极客伙伴科技有限公司 京ICP备17005886号-1
