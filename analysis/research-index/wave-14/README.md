# #787 定理索引附录 · 第十四轮

锚定 #787 的草稿头 `28d3d2e9552d677d20753a2ffbb3c16d927f25fe`，FOLLOWUP blob `ab98fa82c561b69b91aa065fba60f3d0816c556d`。#924–#938 按 PR 编号核对了固定头、路径与文件 blob。查验时均为开放且未合并的草稿。 [固定基线][787]

## j9 · 三批已完成的固定证据

三批均限定于 index 14、j9、twist 1、\(x_0=1\)、标签 \((1740,1722,1688,1362)\)、父参数 \((1,47,9,0)\) 和首键 \((8,10,3,0,5)\)。该键有 211 张非空 p13 图。其中 11 张是 #911 的同祖先族，#928 处理其余 200 张。 [#893][893] · [#911][911]

| PR | 发布端独立全量回放 | 本轮独立回执和原式复验 |
|---|---|---|
| [#928][928] · 200 张图 p14 | 退出 0；22,990 个旧块中 2,420 个活；165、33、2 张分三类，前两类每图 \(11^{35}\) 根，最末两张四次图各 \(11^{36}\) 根。总数 \(20\cdot11^{36}=618253610657413452713467058737749067220\)。 | 从 200 条 C14 重建密集摘要 `76f81d496c84d4a476902ec9d0adf1063196340f18fe3d81f520257592bf8d5a` 与排序计数摘要 `629ada0e4adb0008d2b6da119f82c0a6ab521ba253ea8aaf76a34d29c6e6b6a1`。五组原 33 行对照通过，两个负控的第 28 行在 32 个顶位方向保持否决。固定 README 下部的较早待跑措辞由开头的完成回执及所附完整输出更新。 |
| [#934][934] · 指定四图 p15 | 依赖 #928。两张四次图和两类普通图各一张，共 484 子块，全部零根；原第 29 行的非零进位按图为 10、7、2、7。退出 0。 | 从四条 ROW15 重建摘要 `2b4a71ff9d4406fbdb16598f7f86ae7a8e4f519b7e90537b500b5235737bad93`。四个原 33 行反控都通过 p14，并在所有顶位方向保持原第 29 行的 p15 拒绝。 |
| [#937][937] · 同祖先十一图 p17 | 依赖 #911 的固定子启动器。231 个 p16 活块中 220 个由原第 29 行否决，11 个交点各有 \(10\cdot11^{41}\) 根，总数 \(110\cdot11^{41}=547636992374929016851261208022252737636665210\)。退出 0。 | 从 231 条 CARRY17 核对原进位公式、计数及排序摘要 `7ec375b19c724e2e6fdc6713dce3ec91d6c0b8734054993e2c397ff102fab0fd`。全系数摘要 `5515b8e4360fddffeab4886f16b1a5e80ff19e7b85d0e6a8efc7bfe8236a96d9` 由发布回执读回，原系数未重算。两个原坐标正控和四个负控均通过各自 33 行检查。 |

#937 的 \(s=4\) 图仍需重标记，原第 29 行的两个平方系数交换；非交点的统一否决与交点的计数须用实际图坐标。三份固定 stdout 均已核对 SHA-256。本轮未启动全系数生成器。**#928 分支中剩余 196 张图的 p15 独立回放仍在进行，未计作通过。** 其高层、其他首键和全整数存在性继续开放。 [#928 原回执][928-log] · [#934 原回执][934-log] · [#937 原回执][937-log]

## 压缩位块、双向证书及 Type II

| PR | 精确新增结果与本轮复验 | 仍待验证的原问题 |
|---|---|---|
| [#924][924] | 从 #920 的中心至多一候选出发，化为 \(\lfloor\sqrt2\,3^K(3^U-1)\rfloor\) 的一个 18 位混合基数块，边界类再比较有符号进位。小控得到模 250 的 157 与唯一偏移 +11。 | 原生块未求值。任意整数平移的模不可区分性只限制指定低余数替代法。 |
| [#925][925] | 在其奇 \(C\)、单位 \(A\) 且有 \(\rho^2=-A\bmod C\) 的条件下，\(X^2-AZ^2\equiv-C\bmod C^2\) 与两平方性等价。提供证书即可用 Gaussian Euclid 回收整数坐标。小控回收、字面 2 进门及 Gram 条件通过。 | 没有字面证书，原 rank 7 **UNKNOWN**。 |
| [#926][926] | 接 #923 的高分母补集。保留原 Vaughan 及真实伴随素数权时，\(x_1 n_2-x_2 n_1=wj/G\) 与 \(e_2-e_1=cj\) 必须同步。三组原地址通过。 | 所述 Bettin–Chandee 放松代入仍差 \(0.56585\) 指数；实际有符号和未结清。 |
| [#927][927] | 把 #924 的根式取整精确换为 Pell 收敛子的整数除法。小控匹配同一块和边界判定。理论流式算法用 \(O(\log C)\) 空间，时间对 \(C\) 的数值为多项式。 | 小脚本核验恒等式；实际块和流式大规模执行仍未完成。 |
| [#929][929] | 在 #926 的同步条件下先打包 \(j\)，且仅在有利的可分离范数预算中收回 \(0.060225\) 指数，缺额仍为 \(0.505625\)。复验三组原地址。 | 条件性预算比较不提供原同步支撑上的节省。 |
| [#930][930] | 为 #925 给出双向 seed 合同。若 \(g=\gcd(n,x,z)\)，\(h=(x^2-Az^2+n)/n\)，则可提升恰当 \(g\mid h\)。\(g=1\) 的成功 seed 已给 \(-1\) 根；\(1<g<n\) 已暴露因子。正、负及字面种子小控均通过。 | 缺字面可用 seed；某个 seed 失败不决定原 norm。rank 7 **UNKNOWN**。 |
| [#931][931] | 小 \(k\) 的二进斜率门为 \(r=46\) 的 \(s\equiv2\bmod4\) 与 \(r=104\) 的 \(s\equiv4\bmod8\)，两者可读同一商块和短进位表。独立复验实际二进投影及一进位、一不进位小控。 | 原生商块及两个真实取整未求值。通过斜率门仍需同一 \(k\) 的全部物理读数。 |
| [#932][932] | 由 #918、#921 的双整除和 gcd 关系，固定 \(D\) 可在逐对短间隔／高分母裁剪之前写成内部有符号余类平方和。截断前 \(R\) 层的误差 \(O(J^2(\log X)^4/(v^2 R))\)。精确整数恒等式两控通过。 | 逐对裁剪另需预算，原外层 \(D\) 的一侧有符号平均仍待证。 |
| [#933][933] | 沿 #925，在共同系数下精确合并或拆开 \(+2,+10,+26\) 的互素奇余因子证书。小型组合、保护 \(k=58\) 的 \(+26\) 正项与 \(+2\) 惯性否决、\(e=73\) 均通过。 | \(+26\) 仍是已知正项；缺 \(+2,+10\) 的新见证。 |
| [#935][935] | 接 #931。在 \(j=j_0+4dt\) 的固定子序列，投影商块的周期恰为 \(5^{\nu-2}\)。给定 191 位认证块可读六标记；两余因子的真正有限单元与只改 103 处 \(k\) 的拒绝控制通过。 | 合同消费给定块，实际块未求值或认证；通过后仍须同一个实际提升 \(k\) 过所有门。 |
| [#936][936] | 接 #932。在未加权的外层 \(D\) 计数、\(f=11\)、\((D,w)=1\) 分支，单侧带符号和对实际子区间有消去，粗分块均值的平方得节省。两个原生相反符号及步长控制通过。 | 分块内未付的是去均值后的平方 \(\sum_D|S_{11}-P_{\mathcal I}S_{11}|^2\)。任意有符号外层权与全 Type II 仍未结清。 |
| [#938][938] | 对保护 \(+10\)，排除 \(\mathbb Q(\sqrt{10})\) 上所有平移单项式环面幂映射的 Gaussian 有理范数恒等式。复验 \(k=0\) 的 302851 奇赋值、\(k\equiv6721\bmod6883\) 的同一素数逃逸及 \(e=73\)。 | 此方法边界留出孤立整数见证和其他参数族。没有第十个保护正项。 |

## 原优先范围及便携检查

**#367** 的全窗 \(224885250841757/10^{18}\) 与固定模 216 切片 \(227577731963248/10^{18}\) 最优上极限保持，分母分别为全窗与相应切片整数数。**#356** 保持有限共同 CRT 父类、\(348499/348511\) 原物理行和 4788 对复验。**#693** 保持固定 index 76 的 19487171 父点及模 \(11^{11}\) 首次全灭绝，完整合并已验，#345 生成仍沿用固定输入。**#765–#774** 保持逐 PR 证书及原量词。 [#367][367] · [首轮固定索引][787-initial] · [第二轮][787-w2] · [第三轮][787-w3]

在本目录运行 `python3 -B check.py --replay-light` 可核对 55 个固定 blob、三份发布回执的可重建账本及十五个轻量证书。四个 JS 证书需要 Node，其余使用 Python 标准库。选用 `--stack "$FIXED_771_STACK"` 可另验冻结算术栈。计时、退出码与哈希见 [回执](receipts/light-runs.json)，固定来源与证据边见 [源映射](source-map.json)，数值与未决范围见 [清单](manifest.json)。

[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[893]: https://github.com/Samsen879/a303656/blob/27a293fbf6c93156a04ee8bd463256dd2e6d6041/analysis/index14_j9_first_key_census_and_new_chart/README.md
[911]: https://github.com/Samsen879/a303656/blob/549e015bfe61841ce75a34c28cef4d4053707cd0/analysis/index14-j9-eleven-chart-p16/README.md
[924]: https://github.com/Samsen879/a303656/blob/528819b8f7c31bc8ed6165152804b7f3bda1d72d/analysis/native-critical-archimedean-block/README.md
[925]: https://github.com/Samsen879/a303656/blob/f747a34bf056d813c023861f1b43628575bcb219/analysis/rank7-c-squared-isotropy-certificate/README.md
[926]: https://github.com/Samsen879/a303656/blob/d46cd2840f133bde7d587105f631cf62e38a7b45/analysis/native-typeii-synchronized-determinant/README.md
[927]: https://github.com/Samsen879/a303656/blob/37711178f2c0e0dba4f877c4044e7834c92e975e/analysis/native-critical-pell-streaming-gate/README.md
[928]: https://github.com/Samsen879/a303656/blob/5bc4a603eff652fece19ff0c295ffe0f817e247b/analysis/index14-j9-other-200-charts-p14/README.md
[929]: https://github.com/Samsen879/a303656/blob/6b213405283fb94f2f77f72265d0b76f6529ac80/analysis/native-typeii-j-synchronization-budget/README.md
[930]: https://github.com/Samsen879/a303656/blob/746ebb31cba829512536a0d54f628c2c5ab7b894/analysis/rank7-singular-congruence-seeds/README.md
[931]: https://github.com/Samsen879/a303656/blob/51b762d9ef99e60a04d46fe04aecca7bcecb72cb/analysis/native-small-k-dyadic-block/README.md
[932]: https://github.com/Samsen879/a303656/blob/847e2fffd1f8fdd3d3c6bbaa5c6c2184a0d320bc/analysis/native-typeii-internal-mobius-square/README.md
[933]: https://github.com/Samsen879/a303656/blob/f965f665f8ce92a20a7ddad5ea3cc20a7156f8ad/analysis/pell250-multi-cofactor-c-squared-transfer/README.md
[934]: https://github.com/Samsen879/a303656/blob/ff269a59478da608ba1f7a957ba91199d824524e/analysis/index14-j9-four-chart-p15-extinction/README.md
[935]: https://github.com/Samsen879/a303656/blob/e7dc2e0e9da9530d8458ffbafe4d0c6d79495383/analysis/native-small-k-projected-period-contract/README.md
[936]: https://github.com/Samsen879/a303656/blob/f76fe77a5596204d368b74c5d442e4c35cf1ee83/analysis/native-typeii-f11-coarse-projection/README.md
[937]: https://github.com/Samsen879/a303656/blob/5834d4c21c23aabbc1d6e6732cf30292d81d18dd/analysis/index14-j9-eleven-chart-p17/README.md
[938]: https://github.com/Samsen879/a303656/blob/4ab36ea0de50305b988cc0ecf96c81e462647204/analysis/pell250-plus10-torus-power-obstruction/README.md
[787]: https://github.com/Samsen879/a303656/blob/28d3d2e9552d677d20753a2ffbb3c16d927f25fe/analysis/research-index/FOLLOWUP.md
[787-initial]: https://github.com/Samsen879/a303656/blob/28d3d2e9552d677d20753a2ffbb3c16d927f25fe/analysis/research-index/README.md
[787-w2]: https://github.com/Samsen879/a303656/blob/28d3d2e9552d677d20753a2ffbb3c16d927f25fe/analysis/research-index/wave-02/README.md
[787-w3]: https://github.com/Samsen879/a303656/blob/28d3d2e9552d677d20753a2ffbb3c16d927f25fe/analysis/research-index/wave-03/README.md
[928-log]: https://github.com/Samsen879/a303656/blob/5bc4a603eff652fece19ff0c295ffe0f817e247b/analysis/index14-j9-other-200-charts-p14/partition14_all.out
[934-log]: https://github.com/Samsen879/a303656/blob/ff269a59478da608ba1f7a957ba91199d824524e/analysis/index14-j9-four-chart-p15-extinction/lift15_four.out
[937-log]: https://github.com/Samsen879/a303656/blob/5834d4c21c23aabbc1d6e6732cf30292d81d18dd/analysis/index14-j9-eleven-chart-p17/family17_all.out
