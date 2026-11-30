# Construct complete real-leading native Y-affine norm identities

**\(B\) 可转相为实的分支有完整的整数系数构造。** 它同时满足两条原标签范数差，且 \(D=R/v^2\) 是正 \(x^2\) 首系数的实不可约三秩二次式。因此这个分支不能仅凭齐次 \(Y\)-仿射恒等式排除。不过，构造的八种相对取向在固定原生指数上都有明确的非平方证书，均无法满足整值门 \(R=c^2T^2\)。

### 完整构造

取 \(H=u+iz\)，令 \(G=i^j(v+\sigma iw)\)，其中 \(0\le j<4,\ \sigma=\pm1\)。这样始终保留两条原标签
\[
h_1=N(H)=u^2+z^2,\qquad h_2=N(G)=v^2+w^2.
\]
记 \(\Delta=G-H,\ S=G+H,\ k=\bar G H\)，定义
\[
\begin{aligned}
D&=4x^2-N(\Delta),\qquad R=v^2D,\\
F_0&=v(xS-iy\Delta),\\
F_i&=v\bigl(2xy+i(2x^2-h_i+k)\bigr),\qquad i=1,2.
\end{aligned}
\]
这些都是高斯整数系数的齐次三次式。早行的 \(y\) 系数为 \(2xv\)，即 \(B=2x\) 为实，锚行的 \(y\) 系数为 \(-iv\Delta\)。对全部八种取向，在多项式环中恒有
\[
\boxed{N(F_i)-N(F_0)=R(x^2+y^2-h_i),\qquad i=1,2.}
\]

直接核对 \(y^2\) 系数得到 \(D\)。共同实投影来自
\(\bar\Delta S=h_2-h_1+k-\bar k\)。常数层使用
\[
N(k-h_i)=h_iN(\Delta),\qquad N(S)-N(\Delta)=4\Re k,
\]
于是
\[
N\bigl(i(2x^2-h_i+k)\bigr)-x^2N(S)
=(4x^2-N(\Delta))(x^2-h_i).
\]
此外，\(x,\Re\Delta,\Im\Delta\) 独立，所以 \(D\) 秩三，实不可约，且 \([x^2]D=4\)。原生点上 \(x>2u\) 且 \(u\ge v,z,w>0\)，故 \(D>0\)。这组构造落在实早行差 \(A_1-A_2=iv(h_2-h_1)\) 的分支。

### 原生整值反控

下表每格为 \((p,D\bmod p)\)，列按 \(j=0,1,2,3\) 排列。八个余数均为对应素数的非平方，且 \(p\nmid v\)，所以原生 \(R=v^2D\) 也均为非平方。

| \(\sigma\) | \(0\) | \(1\) | \(2\) | \(3\) |
|---|---:|---:|---:|---:|
| \(+1\) | \((13,8)\) | \((7,3)\) | \((5,2)\) | \((13,11)\) |
| \(-1\) | \((7,3)\) | \((17,6)\) | \((5,2)\) | \((11,7)\) |

以下已运行，核对了全部 16 条多项式恒等式和 8 个原生余数。



Replay with `python3 -I -B verify.py`. Real-leading B is a genuinely different branch from #1241 and #1242.
