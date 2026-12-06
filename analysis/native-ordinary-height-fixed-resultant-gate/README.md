# Compress a native ordinary-height slope family into one fixed resultant

去掉了上一轮模 \(23\) 的坏比例后，仍可用一个**固定整数结果式**排除几乎整个原生大分母区间。结论不靠增加新的惰性素数测试。选定等差类中，每个分母都给出满足六标记、\(h_1\) 在 \(19427\) 处精确估值 \(2\)、以及普通实高度的联立有理解。实际整数解只能落在一个固定整数的因子表里。

### 从联立坐标到固定结果式

记 \(X=H/G\)，保持原生 \(D_i=(H-h_i)/G\)。取
\[
\phi=a+ib,\qquad \beta=2a+k+i(a+l),\qquad
\rho=\beta/\phi,\qquad \sqrt X\le a\le1.01\sqrt X.
\]
其中 \(b,k,l\) 固定，\(a\) 走脚本给出的同一等差类。CRT 保证 \(\phi,\beta\) 在 \(\mathbb Z[i]\) 中互素，\(\phi,\bar\phi\) 互素，并且 \(\beta\) 的有理内容为 \(1\)。因此只要两条位移为整数，就可写成 \(2\phi u,\beta u\)，其中 \(u\in\mathbb Z[i]\)。约分分母只含分裂素数，两个内容门都自动通过。

若有普通高度整数解，第一条位移的长度小于 \(2.45\sqrt X\)。由 \(|\phi|\ge\sqrt X\) 得 \(|u|<1.225\)，故 \(u\) 只能是高斯单位。共同旋转后可以统一取 \(u=1\)。这是普通高度把高斯因子搜索压到单个范数的步骤。

记
\[
j=l-2b,\quad c=-bk,\quad J(a)=a^2+ja+c.
\]
将两条范数差联立消去端点虚部，得到
\[
2J(a)\operatorname{Re}z
=(a+l)D_1/2-bD_2+b|\beta|^2-2(a+l)|\phi|^2.
\]
右侧模首一多项式 \(J(a)\) 的余式为 \(Aa+B\)，其中 \(A,B\) 与 \(a\) 无关，见脚本。因此整数坐标必满足
\[
\boxed{J(a)\mid R,\qquad R=B^2-jAB+cA^2.}
\]
这是 \(J\) 与线性余式的结果式。可直接用 \(Aa\equiv-B\bmod J(a)\) 证明，无需假设 \(A\) 模 \(J(a)\) 可逆。原生常数使 \(J\) 的判别式为非平方，且 \(A\ne0\)，故 \(R\ne0\)。

### 原生范围与精确限制

脚本验证 \(\rho\equiv2+i\bmod23\)，该处行列式为单位。原六标记和 \(19427\) 的正对照仍保留。取 \(u=1\) 的有理解时，整个区间内 \(|\rho-(2+i)|<0.001\) 且 \(X\le|\phi|^2<1.021X\)。代入原生联立式有
\[
|\operatorname{Re}(z/\phi)|<0.76,\qquad
0<|\operatorname{Im}(z/\phi)|<0.53,\qquad
0<|z|^2<X.
\]
因此结果式排除的是**确实达到普通实高度**的分母。

等差步 \(S<2^{1200}\)，区间至少有 \(2^{-1208}\sqrt X\) 个分母参数。另一方面，\(J(a)\) 在区间内严格递增，且 \(|R|<2^{2410}X^2\)，故至多 \(2^{1100}X^{1/4}\) 个参数通过结果式门。这里用到初等界 \(\tau(n)\le2^{768}n^{1/8}\)：对 \(p\ge256\) 逐幂使用 \(e+1\le p^{e/8}\)，小素数每个至多补因子 \(8\)。对字面原生 \(X>2^{C-64}\)，该门严格排除超过一半的参数，且比例远小于此上界。**没有分解巨大 \(R\)，也未判定其余分母。**


The replay additionally pins the exact bit bounds of the coefficient constants. Since D1,D2 < X, they give |A|≤X and |B|<2^205 X, supporting (with slack) the stated fixed resultant bound. The construction and divisor count apply only to the named affine slope family, and no surviving candidate is claimed integral.

## Replay

Run `python3 -I -S -B replay.py` for the independent exact finite controls. The original unrestricted conjecture remains unresolved.
