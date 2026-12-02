# #787 定理索引附录 · 第十五轮

固定 #787 草稿头 `3f6d1e01481862a97f26138232ec7830e1c7ca96`，FOLLOWUP blob `242df82e0ef9ee96f64ec574fc036cb11b0524b4`。#939–#951 均按 PR 编号核对固定头、路径与 Git blob，查验时为开放且未合并的草稿。 [固定基线][787]

## 固定 j9 覆盖

**#951 结清了 #928 余下的 196 张图在模 \(11^{15}\) 的计数，全部零根。** 发布端全量独立回放退出 0，在 23,716 个实际 p14 子块上核对了原第 29 行的非零常数否决。数字 \(2,6,7,8,10\) 分别出现于 33、44、32、44、43 张图，每图 121 块。本轮运行原始 `compact29.py` 重建计数与系数回执摘要，执行 `raw29_verify.py` 独立检查两个负控的原 33 行和 32 个顶位方向。完整稠密 stdout 仅引用发布端的 SHA-256。本轮没有启动 `row29_all.py`。 [#951][951] · [固定紧凑回执][951-log]

**覆盖的衔接逐完整图指纹核过。** #951 紧凑回执的 200 个图指纹与 #928 的 p14 分区相等，扣除 #934 已闭合的四图后正好留下 196。于是固定首键 \((8,10,3,0,5)\) 的 211 张 p13 非空图中，#928 的 200 张其他图全部在 p15 排除。剩余 #937 同祖先十一图在 p17 仍活，每图 \(10\cdot11^{41}\) 根。范围仍为 index 14、\(j=9\)、twist 1、\(x_0=1\)、原标签 \((1740,1722,1688,1362)\) 和父参数 \((1,47,9,0)\)。其他首键、更高层和无限提升须分别处理。 [#893][893] · [#928][928] · [#934][934] · [#937][937]

**#947 独立重跑了另外 12 个 p12 活键。** 两个冻结入口均退出 0，厚键 60.166 秒、十一薄键 30.793 秒，stdout 各与其固定发布文件逐字节一致。厚键 \((0,5,4,0,9)\) 的 1,221 候选图中 1,210 张由第 15 行排除，11 张四次图仍活，p13 根数 \(21\cdot11^{36}\)。十一薄键各有一张候选图，均由恒定第 29 行进位 8 在 p13 排除。薄键原坐标反控还重现第 15 行可从 8 变 9，故整个薄图的统一否决依靠第 29 行。本轮另独立复验一个正控、三个否决控制的全部 33 原行及负控顶位。#893 的旧键与此批 12 键合计处理 13 个活键，其余 108 个活键和其他 gauge 未获本批结论。 [#947][947] · [厚键原回执][947-thick] · [薄键原回执][947-thin]

## 其余新增结果及复验界限

| PR | 使用的原范围及已验结论 | 当前未决 |
|---|---|---|
| [#939][939] | 沿 #935 的成对物理纤维，对给定圆整斜率，一个实 CRT 进程至多三次确切四次范数比较。小控通过两组纤维及固定原高度对照。 | 尚未读到两个原生斜率，命中还需确切极点提升和整数旋转。 |
| [#940][940] | 沿 #936 的内窗与非负傅里叶上包络，支付中心化 \(f=11\) 平方中的全部同素数频率与足够远的跨素数频率，界为 \(O(HJ^2X^{-1/100})\)。实际近邻分数对照通过。 | 留下原符号的近邻和。 |
| [#941][941] | 把 #938 的方法限制推广到一个固定几何整曲线上承载 \(+10\) 有理两平方恒等式的情形：其 Pell 整点像只能有限。有限非单项式例、原否决／逃逸及 \(e=73\) 通过。 | 孤立整数见证仍开放，无新增保护正项。 |
| [#942][942] | 沿 #940、#914，在特定 \(f=11\) 近邻核的 \(0<|k|\le X^{.065}\) 低行列式区得 \(O(HJ^2X^{-1/100})\)。原 \(k=\pm1\) 类型的实际低行列式对照通过。 | 未关闭高行列式和整体 Type II。 |
| [#943][943] | 接 #927／#935／#939，有限 Catalan 和给确切二次极点提升、中心化位和清分母高度比较，无需存下全部 \(k\)。两个小夹具的真／假分支通过。 | 大尺度算法对数值指数为多项式时间，真实分支和高位未求值。 |
| [#944][944] | 孤立 \(+10\) 可确切归约到行列式 31 的两个 Gram 类 \((2,\pm1,16),(4,\pm1,8)\) 的受约束迹，并回收坐标。非保护 Pell 正控和保护否决／逃逸通过。 | 保护 \(k=6721\) 仍缺证书。 |
| [#945][945] | 在 #942 留下的特定平滑 \(k\asymp X^{.330}\) 带，真实加权远窗 CRT 根为 \(O(HJ^2X^{-1/25})\)。有限完成和 CRT 控制通过。 | 近窗根的符号与硬 \(k\) 截断边缘仍待估计。 |
| [#946][946] | 对原六标记，确切排除 \(0<n-H<16G(103\cdot131\cdot151)^2\cdot32045\)。复验较低两个候选壳的原范数门，其中 \(18329\) 的第二标签余量被否决。 | 开区间上端 \(\mu=32045\) 仍未判定。 |
| [#948][948] | 沿 #945 同一平滑高行列式带，把两逆元根提升到同一整数后，实际 \(D\) 窗内根获 \(X^{-.003}\) 节省。有限共同根控制通过。 | 整个近窗带只有绝对预算，原权的近窗有符号密度和硬端点仍开。 |
| [#949][949] | 接 #944，每个与保护递推对齐的固定双曲矩阵轨道至多两个迹候选。有限非保护正控和字面 seed 下界、\(e=73\) 通过。 | 只约束这一轨道族，未给保护轨道上的第十个正项。 |
| [#950][950] | 沿 #946，用 11 的三个重合根和 751 的两个早余量重合根，在下一位分开作整类否决。两个实际交替提升与边界控制通过。覆盖率 \(761/8261\) 的分母是形式标记进程的余类。 | 边界 \(\mu=32045\) 在两类之外，原早范数仍未决；原连续空窗未延长。 |

## 原优先范围及便携入口

**#367** 最优上极限仍为全窗 \(224885250841757/10^{18}\) 与固定模 216 切片 \(227577731963248/10^{18}\)，分母分别是全窗和相应切片的整数数。**#356** 仍是 \(348499/348511\) 原物理行的有限共同 CRT 父类，保留原联合 5/29、有限翼和 4788 对复验。**#693** 保留固定 index 76 的 19487171 个父点、模 \(11^{11}\) 首次全灭绝及独立完成的合并回放，#345 生成仍沿用固定输入。**#765–#774** 原证书与各自范围保留在首轮固定索引。 [#367][367] · [首轮固定索引][787-initial] · [第二轮][787-w2] · [第三轮][787-w3]

运行 `python3 -B check.py --replay-light` 可核对 53 个固定 Git blob、14 项轻量回执、#947 两组本地全量结果及 #951 的逐图分区。四个 JavaScript 控制需要 Node，其余使用 Python 标准库。可选 `--stack "$FIXED_771_STACK"` 核对 #947 使用的栈。实际命令、退出码、用时和 SHA-256 见 [轻量回执](receipts/light-runs.json) 与 [#947 全量回执](receipts/947-full-runs.json)，固定输入和依赖见 [源映射](source-map.json)，最新范围见 [清单](manifest.json)。

[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[893]: https://github.com/Samsen879/a303656/blob/27a293fbf6c93156a04ee8bd463256dd2e6d6041/analysis/index14_j9_first_key_census_and_new_chart/README.md
[928]: https://github.com/Samsen879/a303656/blob/5bc4a603eff652fece19ff0c295ffe0f817e247b/analysis/index14-j9-other-200-charts-p14/README.md
[934]: https://github.com/Samsen879/a303656/blob/ff269a59478da608ba1f7a957ba91199d824524e/analysis/index14-j9-four-chart-p15-extinction/README.md
[937]: https://github.com/Samsen879/a303656/blob/5834d4c21c23aabbc1d6e6732cf30292d81d18dd/analysis/index14-j9-eleven-chart-p17/README.md
[939]: https://github.com/Samsen879/a303656/blob/d8134e985520ac18ea972639da05650dffa5f0e0/analysis/native-small-k-quartic-height-veto/README.md
[940]: https://github.com/Samsen879/a303656/blob/a6860dfa253a1cdba2a7501ba00663ec200ab9f4/analysis/native-typeii-f11-near-fractions/README.md
[941]: https://github.com/Samsen879/a303656/blob/b2380c1ac323d62422a352ead902d9fe9eeb4d07/analysis/pell-plus10-fixed-curve-integrality/README.md
[942]: https://github.com/Samsen879/a303656/blob/ed2834820949619fbfa23b14436a47c7a31d9a2e/analysis/native-typeii-f11-low-determinants/README.md
[943]: https://github.com/Samsen879/a303656/blob/4c962544e03c13f9badf3cf0ed91beba1b53f4ab/analysis/native-small-k-catalan-pole-lift/README.md
[944]: https://github.com/Samsen879/a303656/blob/d669ab5a11e316de76fec5dac84d72a8d1370936/analysis/pell250-plus10-determinant31/README.md
[945]: https://github.com/Samsen879/a303656/blob/7e1b6c6671bb8361b97166e7c7d3534fea8fa44f/analysis/native-typeii-smoothed-high-det-far-roots/README.md
[946]: https://github.com/Samsen879/a303656/blob/a00e15153d5f370481bbe458adb46bebf46f59b8/analysis/native-marked-bottom-height-strip/README.md
[947]: https://github.com/Samsen879/a303656/blob/5e27493ba6f30d36f8c69532f7e3593c2d635d22/analysis/index14-j9-new-thick-eleven-thin-p13/README.md
[948]: https://github.com/Samsen879/a303656/blob/7aedba838a2c249d0624044b7012c4ae0b1306ae/analysis/native-typeii-high-det-common-root-count/README.md
[949]: https://github.com/Samsen879/a303656/blob/e9e3c8fbb1e9f8e13665871c590c1127836f14ae/analysis/pell250-plus10-aligned-trace-bound/README.md
[950]: https://github.com/Samsen879/a303656/blob/d2db845a15b711623bb42bdc314076a2138d14c5/analysis/native-three-remainder-shared-prime-cover/README.md
[951]: https://github.com/Samsen879/a303656/blob/1b300ad36b52526909b79203072d27640d91358a/analysis/index14-j9-row29-p15-extinction-196/README.md
[787]: https://github.com/Samsen879/a303656/blob/3f6d1e01481862a97f26138232ec7830e1c7ca96/analysis/research-index/FOLLOWUP.md
[787-initial]: https://github.com/Samsen879/a303656/blob/3f6d1e01481862a97f26138232ec7830e1c7ca96/analysis/research-index/README.md
[787-w2]: https://github.com/Samsen879/a303656/blob/3f6d1e01481862a97f26138232ec7830e1c7ca96/analysis/research-index/wave-02/README.md
[787-w3]: https://github.com/Samsen879/a303656/blob/3f6d1e01481862a97f26138232ec7830e1c7ca96/analysis/research-index/wave-03/README.md
[947-thick]: https://github.com/Samsen879/a303656/blob/5e27493ba6f30d36f8c69532f7e3593c2d635d22/analysis/index14-j9-new-thick-eleven-thin-p13/new_keys13_thick.out
[947-thin]: https://github.com/Samsen879/a303656/blob/5e27493ba6f30d36f8c69532f7e3593c2d635d22/analysis/index14-j9-new-thick-eleven-thin-p13/new_keys13_thin.out
[951-log]: https://github.com/Samsen879/a303656/blob/1b300ad36b52526909b79203072d27640d91358a/analysis/index14-j9-row29-p15-extinction-196/row29_receipt.out
