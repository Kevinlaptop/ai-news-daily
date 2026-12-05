# 刚刚，OpenAI连发6篇论文，庞加莱猜想最后一块拼图补齐了

- 来源：机器之心
- 时间：2026/12/05 23:12
- 链接：https://www.jiqizhixin.com/articles/2026-12-05-9

今天上午，OpenAI 的公开数学仓库 openai/math 迎来了一波重磅更新。

这次名为「新增六篇怪异四维球面手稿及配套 Lean 形式化」的更新体量惊人：一次性改动 2,669 个文件，净增 452,752 行代码与文档。随着这批编为 Family 381 的 6 篇新论文入库，OpenAI 这座由未发布内部推理模型持续产出的数学仓库，已累计收录 736 篇手稿、376 个结果家族。

真正让数学界与 AI 社区瞬间沸腾的，是这 6 篇论文瞄准的目标：宣称 证伪「光滑四维庞加莱猜想」（smooth four-dimensional Poincaré conjecture） 。

在低维拓扑学版图里，广义庞加莱猜想几乎在所有维度和范畴都已尘埃落定。

五维及以上的拓扑与光滑情形早在 1961 年就由 Stephen Smale 攻克，四维拓扑情形由 Michael Freedman 于 1982 年证明并摘得菲尔兹奖，最负盛名的三维情形也在本世纪初由 Grigori Perelman 解决。唯独「光滑四维庞加莱猜想」（即任何与标准四维球面 S⁴ 拓扑同胚的光滑四维流形，是否必然与标准 S⁴ 微分同胚）在数学界悬置了超过半个世纪，成为广义庞加莱猜想中最后一块未被攻克的硬骨头。

如果这组结果最终经得起数学界严苛的同行检验，意味着标准四维球面同样存在无穷多个「怪异光滑结构」，困扰拓扑学界数十年的最后一道防线将正式宣告告破。

两条独立路线齐发 6 篇新论文拆解四维拓扑核心难题

不同于单点突破的常规预印本，OpenAI 此次放出的第 381 号家族呈现出一套严密的「双线夹击」结构。

仓库更新日志显示，6 篇手稿从截然不同的两套现代数学工具切入，分别给出了构造「怪异四维球面」（exotic four-spheres）的独立路径，并一路延伸至二维纽结解结猜想、Yamabe 不变量与连通和代数结构。

第一条路线押注于加框 Khovanov 同调与「绞缠千层面模」（skein lasagna modules），由前三篇论文串联成闭环。

主论文《 Exotic four-spheres detected by Khovanov homology 》直接宣称证伪光滑四维庞加莱猜想：它构造出一族光滑同伦四维球面，证明其中由固定环面的反定向平行副本对所组成的曲面族，在有理 skein lasagna 模中彼此线性无关，而在标准四维球面上这一模仅由空曲面张成。作者还由此推得，这些怪异球面的任何柄分解都必须同时动用 1-柄和 3-柄，挖去一个开坐标球后还会留下无法光滑嵌入标准 S⁴ 的怪异紧致四维球。

https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf

紧随其后的《 Gluing, sweep operators and skein width in dimension four 》则补齐了技术底座，为加框 Khovanov 同调建立起衍生粘合理论与「扫描算子」，证明只要某个同伦四维球面存在不含 1-柄的柄分解，其打孔求值上同调就必然由空曲面张成，从而锁死了第一篇论文中的柄分解障碍。

https://github.com/openai/math/blob/main/preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf

第三篇《 A smoothly knotted two-sphere with infinite cyclic knot group 》顺势跨界打掉另一道经典难题，它在标准光滑 S⁴ 中构造出一个纽结群为无限循环群的光滑二维球面，该球面在拓扑上等价于赤道，却围不出任何光滑嵌入的三维球，由此宣称证伪了二维纽结的「光滑解结猜想」。对其施行手术还会衍生出怪异的 S¹ × S³，其开纽结补空间的万有覆盖更是构成一个怪异的四维欧氏空间 ℝ⁴。

https://github.com/openai/math/blob/main/preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf

第二条路线则转向规范场论中的非阿贝尔磁单极子（nonabelian monopoles），由第四、五两篇论文构成。《 The exact Yamabe invariant of an exotic four-sphere 》构造出一个光滑同伦四维球面，借助非阿贝尔磁单极子计数与完整 Kähler–Einstein 度量逼近，证明其 Yamabe 不变量精确等于 -8√2 π，且没有任何共形类能真正触及这一上界。由于标准四维球面的 Yamabe 不变量为正数，单靠正负号差异便足以将其与标准 S⁴ 彻底分开，独立证伪光滑四维庞加莱猜想。

https://github.com/openai/math/blob/main/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf

在此基础上，《 Polynomial monopole degrees and infinitely many exotic four-spheres 》将有理同调四维球面上的非阿贝尔磁单极子带符号计数推广为有理值不变量，并证明它在连通和下随各同伦四维球面的重数呈多项式变化。仅靠这一多项式性质与前文算出的单个非零磁单极子度，论文便推导出 S⁴ 存在无穷多个两两非微分同胚的光滑结构，且它们的 Yamabe 不变量均不超过 -8√2 π。

https://github.com/openai/math/blob/main/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf

收官的第六篇论文《 The connected-sum monoid of smooth homotopy four-spheres 》把两条路线合流，刻画了定向光滑同伦四维球面在连通和运算下构成的幺半群结构。它先用磁单极子度的多项式依赖关系证明上述负 Yamabe 球面的各次连通和幂彼此不同，再利用 Khovanov 同调中的权重碰撞区分出另一族无穷多个球面的任意不相交有限和，最终宣称光滑同伦四维球面的连通和幺半群包含自由循环子幺半群，且整体不是有限生成的，即便忘掉定向、允许重复也同样成立。

https://github.com/openai/math/blob/main/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf

此外，OpenAI 还随手稿同步提交了一套体量庞大的 Lean 4 形式化证明代码库，包含 45 万行代码。

OpenAI math 库继续狂飙

把此次更新放回过去两个月的时间线里，更能感受到 AI 自动化数学研究正在加速逼近人类前沿。

openai/math 仓库于 2026 年 10 月 6 日首次公开发布 。据 OpenAI 在仓库首页披露，起初是因为内部模型在既有数学评测基准上陆续饱和，团队转而将评估扩展至真正未解的开放研究问题：他们累计向一款未命名的内部前沿模型抛出了约 4,000 道开放数学问题，平均每项结果仅消耗约 3 小时 ChatGPT Pro 级别的思考算力，经汇总筛选后首批一次性公开了 722 篇手稿。

此后，这座仓库接二连三地更新。10 月 26 日，团队新增两篇带 Lean 形式化的调和分析手稿，直指欧氏波动方程的局部光滑化以及 Kakeya（挂谷）极大与维数猜想。11 月 23 日至 24 日，仓库又在两天内连更 9 篇重磅手稿，覆盖算术复杂度核心问题 VP ≠ VNP 、将矩阵乘法指数推进至 9/4、给出回应 Smale 第九问题的确定性强多项式时间线性规划算法，以及证伪有界简单有理多面体的多项式 Hirsch 猜想。仅仅十余天后，模型便把战火烧到了低维拓扑学的皇冠难题，也就是光滑四维庞加莱猜想。

接下来，就看数学界如何消化这些成果了。
