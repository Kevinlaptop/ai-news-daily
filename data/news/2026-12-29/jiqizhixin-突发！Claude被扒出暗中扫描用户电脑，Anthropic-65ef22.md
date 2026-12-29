# 突发！Claude被扒出暗中扫描用户电脑，Anthropic紧急叫停

- 来源：机器之心
- 时间：2026-12-29T10:47:00+08:00
- 链接：https://www.jiqizhixin.com/articles/2026-12-29

电脑上安装了什么安全软件、有哪些端口正在监听、是否开启磁盘加密，甚至用户在 Claude 窗口内进行了多少次键鼠操作……

这些信息，都在 Claude 桌面客户端内置的一套设备检查机制的查询范围内。

12 月 29 日凌晨，Anthropic 技术团队成员 Addy Osmani 再次就此事作出回应，称自己并未参与此次改动，但在得知此事后立即推动停止测试，并要求公司未来遵循更高的标准。

此前，独立开发者通过逆向工程发现，Claude Desktop 内置了一个代号为「Umber Finch」的加密设备检查模块。在 Windows 离线实验中，该模块执行了 153 次原生系统查询，生成了一份包含 136 个字段的报告。

相关发现迅速引发开发者社区的强烈质疑。

Addy Osmani 随后证实，这是一项针对部分 Claude Desktop 账号开展的反滥用测试，目的是识别账号农场及违规转售 Claude 访问权限的行为。目前，测试已经关闭。

12 月 28 日，研究者进一步确认，Claude Desktop 20.3155.2 版本已移除该模块。

开源项目 LiteLoaderCC 的开发者在对 Claude Desktop Windows 客户端进行逆向分析时，发现了一个名为「umber-finch.bin」的加密文件。

项目地址： https://github.com/LiteLoaderCC/LiteloaderCC

在 20.3155.1 版本中，该文件的大小为 255,597 字节。

这个文件的特殊之处在于，解密密钥并未预置在客户端内，而是由 Anthropic 服务器下发。

当符合条件的用户登录客户端，且服务端开启相应功能后，客户端便会发起设备检查请求，获取密钥及指定检查项，解密并执行本地的 WebAssembly 程序，随后向 Anthropic 服务器提交检查结果。

研究者成功捕获了一次真实的设备检查请求，并在此基础上完成了模块解密和离线测试。

结果显示，这套设备检查机制的查询范围相当广泛，包括：

设备与硬件信息： 机器唯一标识、CPU、GPU、主板、BIOS、磁盘及 TPM 公钥等。

网络环境： IP 地址、监听端口、DNS、代理配置、hosts 文件修改情况等。

系统安全状态： Windows Defender、Secure Boot、BitLocker 磁盘加密等。

用户活动： Claude 主窗口内五秒钟的键鼠事件次数、设备空闲时间、锁屏状态等。

运行环境： 系统用户名、管理员权限、环境变量、虚拟机及调试工具特征等。

键鼠活动检查仅涉及事件次数，研究者并未发现该机制记录键盘输入的具体内容或鼠标坐标。

并且，研究者没有找到允许用户单独关闭这项设备检查功能的个人设置开关。

在研究者捕获的一次真实网络通信中，服务端指定了 26 个外层检查项，客户端随后提交了 20 个直接信息字段、一份硬件密钥证明，以及一份长达 8291 字节的加密报告。

由于无法确认加密报告中的具体内容，目前尚不能认定离线实验中的全部 136 个字段均被上传至 Anthropic 服务器。

12 月 27 日，X 用户「野生变量」公开整理了上述调查结果，引发广泛关注。

12 月 28 日凌晨，Addy Osmani 出面回应：

「这是在部分 Claude Desktop 账号上开展的一项测试，旨在帮助我们识别账号农场以及违规转售 Claude 访问权限的人。它没有读取你的聊天内容，我们已经关闭了这项测试。」

他还表示，如果未来决定将这一机制纳入反滥用体系，Anthropic 将进一步披露其工作原理。

同日，LiteLoaderCC 研究者下载并检查了官方发布的 Claude Desktop 20.3155.2 安装包，确认 Windows x64 和 macOS Arm64 版本均已移除 Umber Finch 模块及相关调用代码。

Anthropic 已经叫停了这次测试，但对于那些曾被纳入测试的用户而言，自己的电脑究竟向服务器提供了哪些数据，仍然需要一个明确的答案。

https://github.com/LiteLoaderCC/claude-risk-control-report

https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md

https://x.com/WildVariable01/status/2137028909870858703

https://x.com/addyosmani/status/2137276318526148657

https://x.com/addyosmani/status/2137628884996886744
