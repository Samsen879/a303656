# Independently count another thick key and eleven thin j9 keys at 11^13

Separate from the old first key in #893. Both full dense files independently ran to exit 0. Thick: 1,221 candidate charts, 11 nonempty, exact original-coordinate count `21*11^36`; the 1,210 affine charts are vetoed by row 15. Thin: eleven complete keys are extinct by the row 29 value `8`, while row 15 changes under an actual direction. A different exact rational evaluator verified one positive and three veto controls on all 33 original rows. Run `python3 -I -S -B raw_newkeys13.py new_keys13_thick.out new_keys13_thin.out` after running both launcher modes. This says nothing about the other 108 keys or different gauges.

在旧首位键之外，**完整复算了一个厚键和一族十一薄键**。范围固定为 index 14、\(j=9\)、twist \(=1\)、\(x_0=1\)、标签 \((1740,1722,1688,1362)\) 和原参数 \((1,47,9,0)\)。

| 首位键 | \(N_{12}\) | \(11^{13}\) 候选图 | 非空图 | \(N_{13}\) |
|---|---:|---:|---:|---:|
| \((0,5,4,0,9)\) | \(21\cdot11^{33}\) | 1,221 | 11 | \(21\cdot11^{36}\) |
| \((i,-i,3-4i,5-3i,5)\bmod11\)，每个 \(i=0,\ldots,10\) | \(11^{30}\) | 1 | 0 | 0 |

### 厚键的完整分区

厚键的实际整数中心为 \((55,49,4,0,9)\)。1,210 张仿射图均有线性秩一，原第 15 行进位为常数，取 \(1,3,4,5,9\) 各 242 次。这一行直接否决了全部仿射图。

余下 11 张图均为四次门，共用实际祖先
\[
z_7=(3,0,3),\quad w_8=(42,31,3,0,3),\quad
w_9=(9,2,0,0,0,0),\quad q_{10}=(7,8,0,0),\quad q_{11}=(7,0,\ldots,0).
\]
末级起点恰为 \(q_{12}=(s,(9-3s)\bmod11,0,\ldots,0)\)。每张图的非线性方向秩为三，缩到三个域坐标后恰有 121 个通过的商点。\(s=6\) 的剩余仿射秩为零，每个商点留下十维。其余十张图的剩余仿射秩为一，每个商点留下九维。每个域根权重为 \(11^{25}\)，所以总数为 \(11^{37}+10\cdot11^{36}\)。

### 薄键族的统一原行证书

十一键各自完整重建出一张 12 变量二次图，正规秩均为 \((1,0,1)\)。**同一个原第 29 行排除了十一张图。** 在冻结六行尾包 \((14,15,28,29,30,31)\) 上，单位协向量 \((0,0,0,1,0,0)\) 逐系数消去所有非恒定项、四个下一 \(\theta\) 位和末级 \(B\) 枢轴位的变动。它在各图常数项上的值均为 \(8\)，归一化除数为 \(11^{12}\)。

原第 15 行的作用不同。四个 \(\theta\) 方向在这十一张图上的第 15 行进位斜率都是 \((1,1,2,10)\)。在薄键 \((0,0,3,5,5)\) 的同一旧图里，实际改变第一个 \(\theta\) 位会把原第 15 行进位从 \(8\) 变为 \(9\)，第 29 行仍为 \(8\)。因此固定点的第 15 行最高位否决不能直接搬到整张旧图。

### 覆盖与原式复验

复验沿原枢轴图逐级保留整数截面和完整祖先地址。源 \(v\) 取到六次、\(Q=F_{\rm tail}/11^4\) 取模 \(11^9\)，在 \(v=X+11U\) 上只需四次。终端图先按非线性方向取商，再解平移核上的仿射系统。计重采用冻结权重 \(p^{25-3r_B-2r_D-r_H}\)。我另外逐键反核了终端图的旧层质量，分别恰为上述 \(21p^{33}\) 和 \(p^{30}\)。两个输出都使用实际旧键过滤，未重算旧首位键的第十三层。

四个原坐标控制均通过全部 33 行模 \(11^{12}\)，并用独立有理数卷积复核。下方程序打印完整 32 坐标。

| 对照 | \(F/11^{12}\) 的指定进位 | 原 Jacobian／增广秩 | 原坐标 SHA 前缀 |
|---|---|---:|---|
| 厚键正控 | 33 行全零 | \(27/27\) | `1b0b917ad49fc7ce` |
| 厚键反控 | 原第 15 行 \(=3\)，其最高位斜率全零 | \(27/28\) | `6477f574ff6e19c2` |
| 薄键同图第一点 | \((F_{15},F_{29})/11^{12}=(8,8)\bmod11\) | \(27/28\) | `77b271086d5f7df7` |
| 薄键同图第二点 | \((F_{15},F_{29})/11^{12}=(9,8)\bmod11\) | \(27/28\) | `05a143c9f8caff1d` |

其余 108 个活键和其他 gauge 仍在本次范围之外。

### 可运行复验

保存为 `new_keys13.py`。默认复跑十一薄键，加 `thick` 复跑厚键。两种入口均已跑到退出码 0。[冻结 #771 算术栈](https://github.com/Samsen879/a303656/tree/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts)

```bash
D=a303656-codex-audit/evidence/771
python -u -B new_keys13.py "$D"
python -u -B new_keys13.py "$D" thick
```

