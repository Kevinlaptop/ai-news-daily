# 中科量枢开源 QhubSim-lite｜速度超越IBM Qiskit Aer和闭源英伟达cuQuantum

- 来源：机器之心
- 时间：2026-12-29T11:38:00+08:00
- 链接：https://www.jiqizhixin.com/articles/2026-12-29-4

改一处量子门，重新运行，几秒后就能看到测量结果。这样的量子计算实验，在一台装有游戏显卡的家用电脑上就能完成。中科量枢近日将量子线路模拟器 QhubSim-lite 完全开源，科研人员、开发者和学生可以免费下载，在本地设计和验证量子算法。

在英伟达自己的显卡上，QhubSim-lite 的计算用时约为启用英伟达 cuQuantum 加速的 Qiskit Aer 的一半。这是中科量枢在三款家用显卡上完成的 12 组单卡测试得出的结果。

cuQuantum 是英伟达专为自家 GPU 推出的量子模拟加速套件。其中的闭源库 cuStateVec 负责加速态矢量模拟（SV）。这类模拟能处理任意结构的量子线路，模拟 30 个量子比特就要跟踪超过 10 亿个振幅。测试中，Qiskit Aer 调用了这套专用加速库，QhubSim-lite 则使用自己的计算引擎。

以 RTX 5090 为例，在同一条 30 量子比特、50 层随机线路上做单精度模拟并采样 1,000 次，QhubSim-lite 平均用时 4.14 秒，启用 cuStateVec 的 Aer 为 8.25 秒，常规 Aer 为 26.23 秒。换到数据中心的 NVIDIA H200，与启用 cuStateVec 的 Aer 相比，QhubSim-lite 在所有已测规模上均领先，单精度速度为其 1.4～1.8 倍，双精度至少为其 1.5 倍。

QhubSim-lite 不依赖 cuQuantum，同一份 OpenQASM 3 线路也可交给支持 ROCm 的 AMD 显卡或 CPU 运行。模拟器用 Python 编写，CPU 版仅依赖 NumPy，GPU 版另需 CuPy，从源码安装无需手动编译 C++ 扩展。开发者还可通过 MCP 接口让编程助手检查线路、运行模拟并读取结果。

项目已按 AGPL-3.0-or-later 许可在 GitHub 公开全部源码。性能更强的完整版量枢 QSim 计划于 2027 年第一季度在量枢云上线，基于 NVIDIA H200 提供模拟服务。
