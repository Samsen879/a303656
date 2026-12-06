**对 #1549 的每个普通高度代表，能同时排除至少 \(U/2^{21}\) 个整数位移 \(D\)。** 同一个排除集适用于六条早标签，且可用连分数逐点判定，无需求出整张位移表。这个下界与 \(U\) 成正比，覆盖了比固定对角空窗更大的区域。第二条真范数仍未找到。

### 共同排除集

对固定代表 \(U=b^2+2(k_0+tT)^2\)，令
\[
r_j=\sqrt{U^2-3^{c_j}},\qquad
Q=\left\lfloor\frac{\sqrt U}{128}\right\rfloor,\qquad
f(s)=\frac{2Us^2}{1+s^2}.
\]
取约分分数 \(p/q\)，其中 \(Q/2\le q\le Q\)、\(1/4\le p/q\le1/2\)。写 \(m=p^2+q^2\)，保留同时满足以下六条读数的分数：
\[
\frac1{256}\le \{m r_j\}\le\frac{255}{256}
\qquad(j=1,2,3,5,6,7).
\]
每个保留分数排除
\[
\left[f\!\left(\frac pq-\frac3U\right),
      f\!\left(\frac pq+\frac3U\right)\right]
\]
及其关于 \(U\) 的反射区间内的全部整数 \(D\)。

证明用整数投影。若 \(x=U-D\) 在圆的正象限，令 \(s=\sqrt{(r_j-x)/(r_j+x)}\)。投影到整数方向 \((q^2-p^2,2pq)\) 后，距最大投影 \(mr_j\) 的差恰为
\[
\frac{2q^2 r_j}{1+s^2}\left(s-\frac pq\right)^2.
\]
区间以半径 \(U\) 定义，而实际半径为 \(r_j\)。设 \(\delta_j=U-r_j\)。在所取角域内，由
\[
s^2-\frac{D}{2U-D}
=\frac{-2x\delta_j}{(r_j+x)(U+x)}
\]
可得 \(\left|s-\sqrt{D/(2U-D)}\right|\le12\delta_j/U<1/U\)。因此上述投影差小于或等于 \(1/512\)，而任何整数投影至少离 \(mr_j\) 有 \(1/256\) 的差。反射保留同一个平方门 \(F(D)=F(2U-D)\)。

### 为什么有正比例

以下计数只用单调性。固定 \(q\) 和一行，令 \(g(p)=\delta_j(q^2+p^2)\)，把 \(p\) 暂作 \([q/4,q/2]\) 上的实变量。\(g\) 的像长为 \(3\delta_jq^2/16\)，导数至少为 \(\delta_jq/2\)。每个单位区间内，不合格的小数部分总长至多 \(1/128\)。计入区间端点和整数取整后，不合格的整数 \(p\) 至多有
\[
\frac{3q}{1024}+\frac{1}{32\delta_j q}
+\frac38\delta_jq^2+4
<\frac q{256}.
\]
最后一步用 \(\delta_jq^2\ge1024,\ \delta_jq\le1/2048,\ q\ge65536\)。下方脚本用整数不等式验证了 89 个代表和六行的全部这些条件。

六行合计删除少于 \(q/32\) 个分子。再按公因子 \(d\ge2\) 作并集估计，非互素对至多有 \(9Q^2/128+3Q\log Q\) 个。总候选至少 \(3Q^2/32-2Q\)，所以共同保留的约分分数至少有 \(Q^2/128\) 个。不同约分分数间距至少 \(1/Q^2\)，故对应区间互不重叠。在该角域上 \(f'(s)>2U/5\)，每个区间及其反射各含至少两个整数。于是共同排除数至少为
\[
4\frac{Q^2}{128}\ \ge\ \frac{U}{2^{21}}.
\]

给定 \(D<U\)，只需检查 \(\sqrt{D/(2U-D)}\) 的连分数收敛分数至分母 \(Q\)。因为 \(3/U<1/(2q^2)\)，任何可能覆盖 \(D\) 的约分分数都是收敛分数。分数资格和区间端点都可用整数或有理数比较。

### 独立复验

复验重建 #1549 固定类，检查全部参数界，并给出四个真实代表上的可定位排除点。小型正控 \(U=41,\ 3^c=81,\ D=17\) 有 \(F(D)=32^2\)，其实际有理方向的小数间隙为零，说明该间隙条件确实参与否决。[#1549 固定版本](https://github.com/Samsen879/a303656/blob/676ac0b00e54582e531b3f82c065b1c0479dce18/analysis/native-fano-true-endpoint-ten-million-local-panel/verify.py)

See `verify.py`.

Root independently replayed all parametric inequalities and four exact native anchor points. The linear lower bound concerns the shared D exclusion set, not the global number of exceptions to A303656.
