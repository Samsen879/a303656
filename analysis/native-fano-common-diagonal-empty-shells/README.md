**在 #1549 的全部 89 个普通高度代表上，六条早标签同时有两个非轴向位移空窗。** 对每个代表的实际 \(U\)，任何满足
\[
\boxed{\ \left||U-D|-\frac{U}{\sqrt2}\right|\le \frac53\sqrt U\ }
\]
的整数 \(D\)，都使 \(2DU-a_j^2-D^2\) 不是整数平方。两个空窗分别以 \((1-1/\sqrt2)U\) 和 \((1+1/\sqrt2)U\) 为中心。复验每个代表只做一次共同平方间隙检查，覆盖六条早标签和两个完整区间。

### 一个投影层同时排除六行

沿用固定构造 \(k=k_0+tT\)、\(b=3^{46189}\)、\(U=b^2+2k^2\)。设早标签的平方项为 \(A_j=3^{c_j}\)，其范围为
\[
A_{\min}=3^{12540},\qquad A_{\max}=3^{45220}.
\]
若平方门成立，令 \(x=|U-D|\)、\(y=\sqrt{2DU-A_j-D^2}\)。则 \(x^2+y^2=U^2-A_j\)。原类有 \(U\equiv11\bmod16\)，且所有 \(A_j\equiv1\bmod16\)，所以 \(x,y\equiv2\bmod4\)，从而 \(4\mid x+y\)。

记
\[
L=4\left\lfloor\frac{\sqrt{2U^2}}4\right\rfloor,\qquad G=2U^2-L^2.
\]
最高可能投影层 \(x+y=L\) 会迫使
\[
(x-y)^2=G-2A_j.
\]
六个右端落在同一个短区间。令 \(r=\lfloor\sqrt{G-2A_{\min}}\rfloor\)。对全部 89 个原生 \(U\)，复验严格不等式
\[
r^2<G-2A_{\max}\le G-2A_{\min}<(r+1)^2.
\]
因此六行都必须满足 \(x+y\le S=L-4\)。

更精确的空窗由
\[
W=2(U^2-A_{\max})-S^2,\qquad
\bigl(2|U-D|-S\bigr)^2<W
\]
给出。该不等式等价于 \(x^2+(S-x)^2<U^2-A_{\max}\)，故会迫使 \(x+y>S\)。复验所得最小 \(\lfloor10000W/U\rfloor\) 为 **113154**，在 \(t=73\) 取得。由 \(0<\sqrt2 U-S<8\) 和 \(W>11.3U\)，便得到开头的简化空窗。

这一步确实需要检查平方间隙。小型对照 \(U=9611,\ a=9,\ (x,y)=(6798,6794)\) 同样满足 \(U\equiv11\bmod16\) 和 \(U\equiv2\bmod3\)，且 \(x^2+y^2=U^2-a^2\)，恰好位于最高投影层。

### 独立复验

脚本重建固定 CRT 类并核验两个空窗。端点的实际坐标仍为 \((2kb,2k^2)\)，原 Fano 同余随 \(k\bmod T\) 保留。[#1549 固定构造](https://github.com/Samsen879/a303656/blob/676ac0b00e54582e531b3f82c065b1c0479dce18/analysis/native-fano-true-endpoint-ten-million-local-panel/verify.py)

See `verify.py`.

第二条原生范数仍未找到。已证的否决覆盖上述两个完整区间，区间之外仍有候选。

Root independently replayed the exact arithmetic controls and checked the proof scope.
