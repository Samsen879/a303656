# Eleven same-ancestor index-14 j9 source charts at 11^16

This extends #893 for eleven of the 211 source charts at the named key. #880 is a later-layer rejection of only its one specified chart; it does not contradict survival at this lower precision. Frozen inputs and the exact local branch are described below.

The independently run full dense replay exited with code 0, covered all 11 x 121 lower blocks and 231 active lifting blocks, and returned 31*11^39 original-coordinate roots for each of the eleven charts. Combined total: 14030369226134545059825700370818045344410431. The dense ledger hash is `d14dfd2a569ff2ee047c237dac1a371cdc7cf1c8c0d3a861cd49655485ca1083`; it is a different serialization from the sparse ledger. The included dense output SHA-256 is `7c80e57f898e1e3199f2cd61f475bf31f63821622d418aa1084bb4a04977416c`. The independent 33-row rational verifier passes three raw controls, including last-digit invariance of negative row 28.

Run the whole dense census (omit a final chart argument) after assembling the frozen #771 stack in D:

```sh
python3 -u -B family16_j9.py replay9_p16.py replay9_p15.py "$D"
python3 -I -S -B raw_verify.py family16_j9.out
```

The additional `family16_child.py` preserves the original frozen launcher bytes for higher-precision dependencies. Do not infer anything about the other 200 charts or infinite lifting from this result.

**同祖先的十一张图都通过 \(11^{16}\)，每张恰有 \(31\cdot11^{39}\) 个原坐标根。** 每张图的 21 个第十五层活块中，20 个块在第十六层各有 \(11^{39}\) 根，交点块有 \(11^{40}\) 根。\(s=1\) 的交点为 \((4,10)\)，已有完整的 33 行原坐标正控。

范围是 index 14、\(j=9\)、twist one、\(x_0=1\)、标签 \((1740,1722,1688,1362)\)、\(\alpha=(1,47,9,0)\)、首位键 \((8,10,3,0,5)\)、未约化中心 \(X=(41,32,3,0,5)\) 下，共用祖先路径
\[
(z_7,w_8,w_9,q_{10},q_{11})
=((0,2,0,0,0),(0,0),(29,3,0,0,0,0),(3,0,0,0),(44,0,4,0,0,0,0)).
\]
十一张图的第十三层原点为 \((9s^2+4s+2,s,0,\ldots,0)\)，首两项取模 11。结论限于这十一张图。其余 200 张非空图的第十六层仍待分类。

### 族内传递与精确反例

令 \(p=11\)，以下标签与斜率均在 \(\mathbb F_{11}\) 中。设 \(q=(q_0,q_1,\ldots)\) 是图内的未约化块索引。对于 \(s\ne4\)，沿用
\[
(a,b)=(q_0+4q_1,\ q_2+2q_1).
\]
对于 \(s=4\)，设 \(u=q_0-2q_3,\ v=q_1\)，改用
\[
(a,b)=(u+3v+9,\ 9v+3).
\]
这使每张图的 121 个块都与 \(\mathbb F_{11}^2\) 一一对应。换标签确有必要：在 \(s=4\)，两块 \((22,0,0,10,0,\ldots)\) 和 \((22,0,0,6,0,\ldots)\) 的旧标签同为 \((0,0)\)，但原第 28 行的第十五层进位分别为 0 和 6。

令
\[
\ell_1=a+b+3+8s(s+1),\qquad
\ell_2=a+4b+8+s^2+2s.
\]
全部 \(11\cdot121\) 块逐系数核对给出第十五层原第 28 行进位 \(\ell_1\ell_2\)。在 231 个活块中，第十六层投影门由 \(7t_{17}+R\) 和原第 28 行的
\[
c_s(q)+L_s(t),\qquad L_s=\ell_2 A_s+\ell_1 B_s
\]
组成，其余三行对应的原进位全零。以下向量只写前八项，其余十项为零：
\[
\begin{aligned}
A_0&=(7,8,6,5,9,9,7,4),&
B_0&=(9,10,6,10,9,9,7,1),\\
T&=(1,1,1,4,0,0,0,2),\\
A_4&=(1,1,1,9,9,9,7,8),&
B_4&=(3,1,0,5,9,9,7,10).
\end{aligned}
\]
对 \(s\ne4\)，两条斜率由同一个秩一剪切给出：
\[
A_s=A_0+(\omega_s-7)T,\qquad B_s=B_0+4(\omega_s-7)T,
\qquad
(\omega_s)=(7,5,1,0,*,4,3,10,8,9,6).
\]
具体取 \(h=5(e_1-e_0)+4(e_2-e_0)\)。由于 \(T(h)=0,\ A_0(h)=1,\ B_0(h)=4\)，对 \(t\) 施加 \(I+(\omega_s-7)hT\) 即同时传递两条斜率。

原常数仍逐块读取。在相同的中心标签 \((\ell_1,\ell_2)=(0,1)\) 下，\(s=0\) 的块 \((2,6)\) 给出 \(c_0=0\)，\(s=1\) 的块 \((0,3)\) 给出 \(c_1=9\)。可复用的消元位是 \(t_4\)，因为它的系数恒为 \(9(\ell_1+\ell_2)\)，在全部非交点块中是单位。每个交点块则逐系数验证 \(L_s=0,\ c_s=0\)。

18 个场变量中，非交点依次解 \(t_4,t_{17}\)，交点只解 \(t_{17}\)。每个场解有四个自由方向各五位、秩一正规方向三位，权重为 \(p^{23}\)。故每张图有 \(20p^{16}p^{23}+p^{17}p^{23}=31p^{39}\) 根。这十一张图合计 \(341p^{39}\)。

计数前逐级核对了第十四至十六层的高 \(\theta\) 位与正规单位枢轴。第十六层采用 \(Q=F_{\rm tail}/p^4\bmod p^{12}\)，在 \(v\) 中保留七次，在 \(u=(v-X)/p\) 中保留五次。原六行沿 \(v=X+pte_0\) 的第五差分除以 \(5!\) 为 \(p^{15}(4,8,2,3,5,10)\bmod p^{16}\)，第五次项确实进入本层。

### 原坐标控制与复验

下面的完整启动脚本用参数 `1` 已运行至退出码 0。省略参数会核对十一张图。全族的稀疏证明也完整跑完 231 个活块，带祖先及系数的账本 SHA-256 为 `67de85aacfcb3deffc64587ca3a2d78ddfead6ac82e0bb18679bf4022b70416a`。下表三点另经独立有理数卷积核对全部 33 行及 32 个原坐标顶位方向。

| \(s=1\) 块 | 未约化 \(v\) | 原式结果 |
|---|---|---|
| \((0,0)\) | `(12988966694404,512550433,95951353,18717116,120727304)` | 全过 \(11^{15}\)，下一位 `{14:5,15:10,28:2}`，原秩／增广秩 27／28 |
| \((0,0)\) | `(17509111791696,11715548393,2193193049,427790044,8397874237)` | 33 行全过 \(11^{16}\) |
| \((4,10)\) | `(23277771707594,1941806305,363518653,70904053,1117075305)` | 33 行全过 \(11^{16}\) |

将代码保存为 `family16.py`，使用已组装的 #771 算术栈 `D`。脚本验证两份冻结输入的 SHA-256，并在内存中打补丁。 [#833 p16](https://github.com/Samsen879/a303656/blob/31c36260cb30fd91de4d8035531cba12510c4f3d/analysis/index14-j9-p16-two-line-slope/replay9_p16.py) · [#823 p15](https://github.com/Samsen879/a303656/blob/7896126c753d181471896daba44da1cdc436b488/analysis/index14-j9-p15-two-surviving-lines/replay9_p15.py) · [#771 栈](https://github.com/Samsen879/a303656/tree/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts)

```bash
python3 -u -B family16.py replay9_p16.py replay9_p15.py "$D" 1
```

该模式的 `LEDGER16` 为 `9ac97cc40524344ed5ee87dfd8b0e2b6f6e34d17fcf9ef2a83b75c47c5788d0d`。脚本以 UTF-8、LF 和末尾单换行保存时，其 SHA-256 为 `beae55b6b964dcfced1e5f9278f90c7e6e3c15dfc03d73abc1b5402f05972ac5`。

