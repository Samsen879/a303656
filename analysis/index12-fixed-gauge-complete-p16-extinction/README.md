# Complete extinction at p16 for the fixed native index-12 gauge

The independently replayed eleven non-thin parents all have 2·11^37 original-coordinate roots at 11^15 and zero at 11^16. The remaining three thin parents were already extinct at 11^15 in [#779](https://github.com/Samsen879/a303656/pull/779). Together this is a finite obstruction to any 11-adic lift for this fixed catalog seed, twist one and zero-indexed x₁=2 only. It is not a claim about other gauges, other catalog seeds or the conjecture as a whole. The preceding full count is in [#807](https://github.com/Samsen879/a303656/pull/807).

Parent-side replay covered all 2,662 terminal blocks and matched the sorted original-parent digest `a8b8edecd245c5d13d9db3f71cf47ead053760336b0ca04b9285eed9705ecbdd`. The separate isolated quintic-deletion test found exactly two false positive gates, and the raw 33-row negative control and all 32 directions were rechecked.

**Index 12 的十一个非稀薄父球全部首次灭绝于 \(11^{16}\)。** 每球有 \(2\cdot11^{37}\) 个真实模 \(11^{15}\) 原坐标根，模 \(11^{16}\) 根数为零。第十六层的五次源项确实影响判定。在 \(j=0\) 的一个固定低位块内，删去它会把两个否决块误判为相容，合计产生 \(2\cdot11^{36}\) 个假计数。

范围固定为 catalog index 12，\(p=11\)，\(k=(1740,1722,1688,1362)\)，twist one，零起算 gauge \(x_1=2\)。十一球是冻结整数图的 \(\alpha_j=(8,2+2j,j,7)\)，\(0\le j<11\)。以下排除覆盖这十一球内的所有更高模根及 \(\mathbb Z_{11}\) 根。三个稀薄父球和其他 gauge 不在本次范围内。[#205 冻结原式](https://github.com/Samsen879/a303656/pull/205/commits/532e78ebfe69eb8cc8380ba815dd1624a3e21106) · [#756 前驱](https://github.com/Samsen879/a303656/pull/756/commits/aca1af9dfa9ed6cf0d67c7cd0e3e21c5bafd5aea)

### 精度、重数和否决

消去 27 个单位枢轴后，共有五个原自由坐标，写作 \(x_{\rm free}=h_j+p^2v\)。六个原尾行除以 \(p^4\) 得 \(Q(v)\)。单位隐式图的系数是 \(p\)-整的，因此 \(Q\) 的 \(v\) 次数 \(d\) 项至少含 \(p^{\max(0,2d-4)}\)。再写 \(v=X+pu\)，令 \(R_d\) 是 \(Q(X+pu)\) 的齐次 \(d\) 次项，则 \(d=0,\ldots,5\) 的保证赋值依次为 \(0,1,2,5,8,11\)。目标是 \(Q\bmod p^{12}\)，所以须保留五次项，六次及以上消失。以 \(j\) 的权为 1、五个 \(v\) 坐标的权为 2，权重不超过 15 的 **3,432 个 Newton 节点**足以从原式模 \(p^{16}\) 重建系数。

较早的截面位移 \(S\in p^4\mathbb Z_{11}[t]^5\) 满足逐系数恒等式
\[
R(U+S)-R(U)-DR(U)S
\equiv p^8R_2(S/p^4)\pmod{p^{12}}.
\]
右边需要 \(S/p^4\) 和 \(R_2/p^2\) 各到模 \(p^2\)。我在 2,662 个前驱块上核对了这项。它在六行原尾包中非零，经三次左核投影后为零。第十六层新增的 \(\theta\) 位移进入 \(u\) 的 \(p^8\) 位，故平方反馈消失。每个终端块也逐系数核对了这个实际位移的投影斜率。

每球独立重建出 121 个低位键，11 个有第十五层根。每球的 242 个终端块都是 15 参数、四行仿射门。秩为 2 的旧正规块固定 \(v\) 的两个 \(p^9\) 位。在 \(v\bmod p^{14}\) 中，这两条方向各有四个自由尾位，三个核方向各有五个。故每个相容场参数的实际原坐标权重为 \(p^{2\cdot4+3\cdot5}=p^{23}\)。

全部 **2,662** 个终端门 \(At+c\) 都满足 \(c\notin\operatorname{im}A\)。这是一个可迁移的否决判据。仿射消元给出 \(wA=0,\ wc=1\) 的系数证书，任何更高根归约后都必须满足 \(1=0\)。例如 \(j=0\)、低位键 \((1,3,5,0,0)\) 的首个终端门为
\[
\begin{pmatrix}
2+9t_0+9t_1+2t_2+t_5\\
5+8t_0+2t_1+t_2+4t_3+4t_4+t_5\\
3\\6
\end{pmatrix}
\quad\text{于 }\mathbb F_{11}.
\]
前两行的 \(t_0,t_1\) 子式为 1，取 \((t_0,t_1)=(8,4)\) 且其余为零即可同时解掉。余行仍给出单位证书 \(2\cdot6=1\)。因此这个真实图上的秩二正规方程不能推出余行。

### 原式正反控与账本

同一低位键中，\(X=(45,25,5,0,0)\) 处的 \(u_4^5\) 系数用六次原式求值直接提取，所得六行系数除以 \(p^{11}\) 后为 \((7,0,6,0,0,0)\bmod p\)。沿用同一个未约化终端图，只删 \(R_5\)，22 个终端门中恰有两个由零根变为各 \(p^{13}\) 个场根。完整展开和稀疏实现均复现了这项反控。

下方的字面 \(x\) 是该低位键的模 \(p^{15}\) 正控。我另用精确有理数卷积独立复核了全部 33 行，并复核了 32 个原坐标下一位方向。原第 28、31 行的下一位分别为 2、6，二者在全部方向上的下一位斜率均为零。同一个 \(x\) 因此是严格的模 \(p^{16}\) 不可提升反控。

| 账本 | SHA-256 |
|---|---|
| 各原父坐标与 \(N_{12},\ldots,N_{15}\)，重算后与前驱相同 | `0a313b2e103a6a33e4b83a7583f29fac93edf3a86386a1231deb2fa4a6fe4d71` |
| 各原父坐标与 \(N_{12},\ldots,N_{16}\) | `a8b8edecd245c5d13d9db3f71cf47ead053760336b0ca04b9285eed9705ecbdd` |
| 逐球低位键与计数收据 | `44e6feb36766c7c774d17c9d1d4079157893c3fa43ba2f037c5e6cefabf5bb33` |
| 逐球终端门收据 | `b6029946fcf921f07287a0c1aaf987edcf87ca5aa79c581927da0601652c5217` |

完整展开的第二套实现已重跑整个 \(j=0\) 球。121 键账本 `cdf5423e028194b512fe441e2ddbb6b176f14f19412870be628d778f04a870ce` 和 242 门的系数账本 `c08aca52e0ae1f3d1d5d9501f2245131a3ff4facab79bcc2b4f99044d62da421` 均与稀疏实现一致。其余十球已完成稀疏全覆盖及独立低位键核对。

### 固定源增量复验

`D` 指 #771 证据目录的本地镜像 固定 #771 证据栈，含 #756 的七个脚本依赖和 `base205`。下方复验按整个父球运行。附加 `1,3,5,0,0` 仅运行 \(j=0\) 的指定低位键并执行五次删项反控。[#771 固定依赖说明](https://github.com/Samsen879/a303656/blob/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts/README.md)

```text
python -B check16.py "$D" 0 1,3,5,0,0
python -B check16.py "$D" 0
# 同样运行 j=1,...,10。
```


