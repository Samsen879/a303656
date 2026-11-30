# A303656 最新研究索引

[证书与结论一览](wave-30/README.md) · [PR 依赖图](wave-30/GRAPH.md) · [机器可读依赖](wave-30/dependencies.json) · [离线复验](wave-30/check.py)

依赖图分开数学前提、脚本所需的固定输入、真实 Git 祖先关系。每项结论的独立重跑、沿用回执、条件与未决问题列在一页摘要。

## 优先核对的成果链

- **#367**：独立复算 216 格，真实整数例外比例的现有上极限为全窗约 224.885 ppm、任一固定模 216 余类约 227.578 ppm。[公式和定向舍入](wave-26/README.md)
- **#356**：独立复建 348,499/348,511 物理行目录和 4,788 个相位、目标准入；指定条件条带 24/25 不等于整块 21/25。[范围与反控](wave-27/README.md)
- **#693**：固定 19,487,171 个父点到第 11 层全部灭绝；其输入之一 #345 的 121 行账本已独立重建并逐字节核对。[复验边界](wave-25/README.md)
- **#765–774**：保留十项原证据，#765/#768 的普通高度与原公式条件单列。#771 与后续 K9 只共用前 32 行原式，不能直接交换坐标图。[原标签](wave-28/README.md) · [换图反控](wave-29/README.md)

## 快照之后的已验证结果

- [#1070](https://github.com/Samsen879/a303656/pull/1070)：原 rank‑7 的高赋值分支完全排除到 h=81。发布端重跑两原生根类、八个无缺口分片，处理 370,176,438,568,939 个覆盖地址、181,965,840,108 次 CRT 访问和 1,776,510,908 次精确平方检查。独立审计重算全部 CRT 访问并完整重跑第一个分片，其他七片的末级扫描沿用发布回执。仅排除任一坐标被 5^81 整除的表示，原 C 仍未判定。
- **K5 全十一键同一固定图模 11^14**：独立审计聚合 11 个互斥物理键、2,321 图，并完整重跑键 4 和 6；每键 211 图，各为 31·11^36；合计 **31·11^37**。对应 [#1061](https://github.com/Samsen879/a303656/pull/1061)、[#1074](https://github.com/Samsen879/a303656/pull/1074)、[#1081](https://github.com/Samsen879/a303656/pull/1081)、[#1092](https://github.com/Samsen879/a303656/pull/1092)、[#1111](https://github.com/Samsen879/a303656/pull/1111)（键 4,6）及 [#1106](https://github.com/Samsen879/a303656/pull/1106)（键 5,7,8,9,10）。K5(8) 为不重叠的 200+11，Wave 39 从固定源完整重跑并逐字匹配。[#1040](https://github.com/Samsen879/a303656/pull/1040) 的 K9 是另一族，已证十一键共 21·11^40；两族适用同一固定 gauge，但第十五层和原整数问题均不能由 p14 推断。[#1118](https://github.com/Samsen879/a303656/pull/1118) 单独复验 K5(8) 全键 p15 为 21·11^38，K5(5) 在该 PR 只覆盖 22 图。
- [#1071](https://github.com/Samsen879/a303656/pull/1071)、[#1077](https://github.com/Samsen879/a303656/pull/1077)：在实际移动截断 X/2，完整原生标签保留重复。#1077 按模 24/120 将足够的下尾门槛分为三档：占 1/10 的类只需几乎处处有一个筛存活；另 1/15 只需发散门槛；其余用超对数门槛。**真实下尾尚未证明**，#367 的全局最优上界未更新。[#1078](https://github.com/Samsen879/a303656/pull/1078) 给两个切片的真实二阶矩和正比例；[#1080](https://github.com/Samsen879/a303656/pull/1080) 表明模 7 的条件均值波动已使未条件化协方差达到正的主阶，且存在模 7×11 的严格正混合项。须控制扣除联合局部投影后的真正布尔剩余。
- [#1075](https://github.com/Samsen879/a303656/pull/1075)：固定原标签、系数和分母允许类下排除 RST 三次实首极点，包括平行因子。这不是对实际普通高度三标签的排除。
- [#1076](https://github.com/Samsen879/a303656/pull/1076)：在严格定义的近轴带，固定矩形/双仿射包络剪枝有明确覆盖下界。不能推广到非线性或完全不同的范数判别接口。

[第 32 轮审计与证书状态](wave-32/README.md) · [第 33 轮审计](wave-33/README.md) · [新增依赖边](followup-dependencies-32.json) · [第 33 轮依赖边](followup-dependencies-33.json) · [第 34 轮审计](wave-34/README.md) · [第 34 轮依赖边](followup-dependencies-34.json) · [第 35 轮审计](wave-35/README.md) · [第 35 轮依赖边](followup-dependencies-35.json) · [第 36 轮审计](wave-36/README.md) · [第 36 轮依赖边](followup-dependencies-36.json) · [第 37 轮审计](wave-37/README.md) · [第 37 轮依赖边](followup-dependencies-37.json) · [第 38 轮审计](wave-38/README.md) · [第 38 轮依赖边](followup-dependencies-38.json) · [第 39 轮审计](wave-39/README.md) · [第 39 轮依赖边](followup-dependencies-39.json) · [第 40 轮审计](wave-40/README.md) · [第 40 轮依赖边](followup-dependencies-40.json)

- **局部首矩链**：[#1084](https://github.com/Samsen879/a303656/pull/1084) 的混合精度轮廓已证几乎处处正；[#1085](https://github.com/Samsen879/a303656/pull/1085) 将全幂尾误差的平方 L² 界降到 O(Y^−3/2)；[#1087](https://github.com/Samsen879/a303656/pull/1087) 给安全停时预算。全精度轮廓需要独立证明进入门，真正整数布尔余项亦仍开放。[#1088](https://github.com/Samsen879/a303656/pull/1088) 的混合有限前缀, [#1091](https://github.com/Samsen879/a303656/pull/1091) 的共享导子分解只缩小局部进入门，不完成它。
- **真实二阶界与反控**：Wave 34 独立重算三档密度、八个移动商窗及模 7、7×11 的真实首矩权重。它们不能替代全窗真实下尾。
- **新有限工具**：[#1082](https://github.com/Samsen879/a303656/pull/1082) 的原标签普通高度三组有理坐标有负 5 进赋值，故非整数，[#1090](https://github.com/Samsen879/a303656/pull/1090) 用 5^170000 的十维关系格在同模型下否决剩余纯实 QR 分支；[#1083](https://github.com/Samsen879/a303656/pull/1083) 与 [#1086](https://github.com/Samsen879/a303656/pull/1086) 的高阶模根共享在指定真实近轴带覆盖已明列的 CRT 子类与整父类，未判定余因子；[#1089](https://github.com/Samsen879/a303656/pull/1089) 仅将证书搬到满足反向条带、联合剩余类和固定取向的四个角簇。独立审计另枚举全部 262,144 源地址，并分别核实三个覆盖门，不扩大角区。

- **完整受限三标签模型**：[#1093](https://github.com/Samsen879/a303656/pull/1093) 排除所有恰三次首项，[#1099](https://github.com/Samsen879/a303656/pull/1099) 再排除低次首项和公因子消去。指定分母 cY₀²、分子次数≤3、原系数≤2^18981 的公式类不产生整数目标；不判定一般普通高度三标签。十维 5^170000 核已独立重建，三维 5^60000 核由 Wave 37 重新生成并独立验证；依赖两者的模型外存在性仍未判。
- **完整标签真支撑**：[#1097](https://github.com/Samsen879/a303656/pull/1097)、[#1100](https://github.com/Samsen879/a303656/pull/1100) 精确消掉模 48/96 的不相交交叉项，固定模条件化后任何非空完整支撑块仍有正的三次对数级协方差障碍。全真实下尾需增长条件或其他工具。[#1103](https://github.com/Samsen879/a303656/pull/1103) 证明只增 3 进深度不足；[#1104](https://github.com/Samsen879/a303656/pull/1104) 给真正随惯性素数支撑增长的对角首矩，仍未证明实际有符号 CRT 剩余为小量。

- **新分母模型**：[#1101](https://github.com/Samsen879/a303656/pull/1101) 排除混合线性分母配二次分子；[#1105](https://github.com/Samsen879/a303656/pull/1105) 以前述两关系格控制三次模型的指定高度范围，任意 c 只知消元商约束。[#1110](https://github.com/Samsen879/a303656/pull/1110)、[#1116](https://github.com/Samsen879/a303656/pull/1116) 将这一混合模型的完整排除扩至 0<|c|<7Y₁/5；更宽区仍有非平方首系数、负常数的未决支。注意与 cY₀² 是不同公式类。

- **负范数投影**：[#1098](https://github.com/Samsen879/a303656/pull/1098)、[#1102](https://github.com/Samsen879/a303656/pull/1102) 的饱和块及唯一交叉碰撞已有独立朴素矩阵复验；字面 rank‑7 的 45 个深度位及指定矩形均未捕获。[#1108](https://github.com/Samsen879/a303656/pull/1108) 的双反射折叠不改变全局未知。[#1107](https://github.com/Samsen879/a303656/pull/1107)、[#1109](https://github.com/Samsen879/a303656/pull/1109) 只支付真实带符号 CRT 的部分尾区，两短区已独立 CRT 重跑；长 lcm 与未读共同导子尚开。[#1114](https://github.com/Samsen879/a303656/pull/1114) 和 [#1117](https://github.com/Samsen879/a303656/pull/1117) 将真布尔惯性截断精确化并支付近平方根双大素数修正，固定幂截断的修正在首矩是主阶。Wave 40 独立核查 #1117 的单点筛下界需要一个收敛 Euler 乘积修正，三阶矩量级及其适用范围保留。

- **类群证书**：[#1121](https://github.com/Samsen879/a303656/pull/1121) 将反射首回路等价到同一个理想类的阶，字面首长 >2^35，模 4 未定；[#1115](https://github.com/Samsen879/a303656/pull/1115) 给 2 mod 4 的单向负证，而 0 mod 4 不能证明是两平方和。[#1126](https://github.com/Samsen879/a303656/pull/1126) 的已知小导子核还没接到字面目标类。

## 可迁移工具

[六项可复用的数学工具](wave-31/README.md)配有输入条件、正反控和复验命令。可望改变全局结论的下一项是完整指数族的 HC-LT 下尾界，而不是扩充一个有限算例。
