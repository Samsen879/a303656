# Complete finite index-12 fifteenth-layer ledger in the fixed gauge

Scope: native catalog index 12, prime 11, twist one, zero-indexed gauge x₁=2. The replay covers eleven non-thin parents; the disjoint three thin parents have no roots at this layer by [#779](https://github.com/Samsen879/a303656/pull/779). Together the 14 parents have 22·11^37 original-coordinate roots. No higher-layer or other-gauge claim is implied.

Use the same pinned input file order as [#785](https://github.com/Samsen879/a303656/pull/785), replacing the leading script with `fifteenth_non_thin.py`. The raw verifier uses the `twelfth.py` fixed input stack and checks all 33 frozen rows, then checks all 32 original coordinate directions for the negative control. The ledger was emitted after the complete parent replay at the fixed head.

**Index 12 的十一非稀薄父球全部有模 \(11^{15}\) 根。** 对 \(\alpha=(8,2+2j,j,7)\)、\(0\le j<11\)，每球恰有 \(2\cdot11^{37}\) 个原坐标根，合计 **7480868688954702777832951410726763713362**。本轮逐球重建了第十四层计数和实际模 \(121\) 父键。[#756 冻结前驱源栈](https://github.com/Samsen879/a303656/pull/756/files)

| 每个非稀薄父球 | \(N_{12}\) | \(N_{13}\) | \(N_{14}\) | \(N_{15}\) |
|---|---:|---:|---:|---:|
| 原坐标根数 | \(2p^{34}\) | \(2p^{35}\) | \(2p^{36}\) | \(2p^{37}\) |

这里 \(p=11\)。排序后的 `(原模121父坐标,N12,N13,N14,N15)` 账本 SHA-256 为 `0a313b2e103a6a33e4b83a7583f29fac93edf3a86386a1231deb2fa4a6fe4d71`。删掉 \(N_{15}\) 列后重得第十四层账本 SHA `7ff184517d361b7f32fcbfc8ec36366320c9cde301335dd39dd7ab3a4476a136`。独立低位枚举逐球重建了 121 个键，并与计数收据逐键匹配。键账本 SHA 为 `152a09ad647b55c4445fc2373ec9130b5a969af03b6ca34cc18b25e500626de6`。

### 二阶反馈与实际计重

以 \(R(u)=Q(X+pu)\) 记六个规约尾行，使用 **2,640 个加权 Newton 节点**，原式精度为 \(p^{15}\)，而 \(R\) 的精度为 \(p^{11}\)。本轮在全部 **2,662 个旧截面**逐系数核对了
\[
R(U+p^4T)-R(U)-p^4 DR(U)T
\equiv p^8R_2(T)\pmod{p^{11}},
\]
其中 \(R_2\) 为齐次二次项。六个源行上的余项在每处均非零，经过当前枢轴的最终投影后均为零。最新正规位移在 \(u\) 中至少含 \(p^6\)，其平方项因精度消失。全部 242 个第十五层块的实际正规修正对最终投影门的差也逐系数为零。

**旧斜率要按旧模数核验。** 第十四层斜率等式在模 \(p^{10}\) 下成立。本轮首次把它直接拿到模 \(p^{11}\) 核对时，断言检出了真实的新位。以 \(j=0\) 的首个通过块为例，旧第一个 \(\theta\) 方向在原六行中的差是
\[
p^9(5,1,0,0,0,0)
+p^{10}(6q_0+9q_1+3q_2+3q_3+9q_4,\ 9,\ 0,0,0,0)
\pmod{p^{11}}.
\]
修正后的回放对所有 **1,210 个旧方向列**先按模 \(p^{10}\) 核对旧式，再另取 \(p^{10}\) 进位。实际第十五层用高精度截面重算，保留这些源系数。

每球有 22 个第十五层终端块。每门是 15 维参数上的二次门，精确计得 \(p^{13}\) 个场根，枢轴秩为 \((0,0,2)\)，每个场根有 \(p^{23}\) 个原坐标根。因此每球为 \(22p^{36}=2p^{37}\)。

例如 \(j=0\)、首位键 \((1,3,5,0,0)\) 的第一门为
\[
\begin{aligned}
P_0&=9+10q_0+10q_1+q_5+6q_2^2,\\
P_1&=q_0+6q_1+3q_2+4q_3+4q_4+q_5+2q_2^2,\\
P_2&=P_3=0.
\end{aligned}
\]
固定其余 13 位，\((q_0,q_1)\) 的系数行列式为 \(6\bmod11\)。固定 #756 源栈的直接代入回放独立复验了这一整个首位块，其中两门共给出 \(2p^{36}\) 个根。该回放的末门账本 SHA 为 `3d6d136ceef9dec42474a5e8704d2000a28cba7b69b8769939e345fdf82c355f`。按至多两个**字面**非线性坐标做穷举的额外审计复验了 \(j=6\) 整球；其它球有门超出该坐标支持界，整球计数使用保留完整二次门的求解器。

### 同一原坐标分块的正反控

两点均在 \(j=0,\ \alpha=(8,2,0,7)\)、首位键 \((1,3,5,0,0)\) 内。我用独立的精确有理数卷积重建原 33 行，再取模核验。

- **正控** \(v=(1553723696592,6214035,1742142054922,591140,297)\) 通过全部 33 行模 \(p^{15}\)。完整坐标 SHA 为 `bb591406cec0c16bebb99aef4e7791a6d666dd1c67016760ee8a8a0f53dc99ae`。
- **反控** \(v=(3753549636,106802,6528183711,10098,297)\) 通过全部 33 行模 \(p^{14}\)。零起算第 14 行的下一位为 3。我逐一核对了 32 个 \(p^{14}\) 单位方向，该行全无变化，因此这一旧点无下一位。完整坐标 SHA 为 `5de5ed315cb4aece061afda74fe5dca64025b567d64c672a04bbd09b0f821237`。


