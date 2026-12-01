**实际面板外二阶可以还原为逐标签对的有符号差。** 在 \(71/179\bmod216\) 的原对数短窗上，扣除惯性卷积后，所有满足 \(0<|s-t|\le D\) 的异值对合计至多
\[
O\!\left(L^2+\frac{\log^4(2D)}{L}\right),\qquad L=\log X.
\]
因此任意 \(\log D=o(L)\) 的小间距区都可从主阶余项中移出。这个界同时允许两轴指数改变，保留真实两平方指示、实际短窗和标签重数。

## 实际投影如何扣到标签对

令 \(I\subset[X/2,X]\) 的长度至少为 \(X/L^A\)，\(I_r=I\cap\{n\equiv r\bmod216\}\)，\(T=|I_r|\)。以下均值和内积都在 \(I_r\) 上取均匀测度。令 \(P_Z\) 为常数及惯性导子 \(m\le Z=L^B\) 的本原频率张成的**实际窗正交投影**，其中 \(A,B>0\) 固定。

对标签 \(s=3^c+5^d\)，写 \(J_s(n)=\mathbf1_{n>s}b_2(n-s)\)，其中 \(b_2\) 是真实两平方指示。核心标签保留 \(3^c,5^d\le X/8\)、偶数 \(c\ge4\)。对这些标签，设 \(\gamma_s=2K w_d/3\)，其中 \(K\) 是 Landau–Ramanujan 常数，\(w_d\) 是原模 \(27\) 权。

上轮主特征的本原相消给出逐标签系数，主项为
\[
\frac{\gamma_s}{\sqrt L}\frac{(-1)^{\Omega(m)}}m e(-as/m),
\]
逐频误差为 \(O((1+\log m)^2/(m L^{3/2}))+O_D(L^{-D})\)。两个原端点都在这项误差中。系数误差的平方和为 \(O(L^{-3}(1+\log Z)^5)\)，主项系数平方和为 \(O(L^{-1}(1+\log Z))\)。再用实际窗 Gram 误差 \(O(Z^2\log(2Z)/T)\)，得到一致于每个核心标签对的公式
\[
\langle P_ZJ_s,P_ZJ_t\rangle
=\frac{\gamma_s\gamma_t}{L}K_Z(s-t)
+O_{A,B}\!\left(L^{-2}(1+\log Z)^3\right),
\quad
K_Z(h)=\sum_{\substack{m\le Z\\m\in\mathcal D}}\frac{c_m(h)}{m^2}.
\tag{1}
\]
这里 \(c_m\) 是 Ramanujan 和，\(\mathcal D\) 只含 \(p\ge7,\ p\equiv3\bmod4\) 的惯性素因子。公式 (1) 可对**任意有序标签对掩码**求和，无需先把所有标签合并成一个首矩。

同值有序对至多 \(O(L^3)\) 个。单标签实际短窗上筛给 \(\langle J_s,J_s\rangle=O(L^{-1/2})\)，故投影外同值项合计 \(O(L^{5/2})\)。核心外可贡献的标签只有 \(O(L)\) 条。利用窗内 \(\|R\|_2=O(L^{3/2})\) 和投影收缩，去除它们只改变总二阶 \(O(L^{5/2})\)。因此，总投影外二阶的主阶余项是核心异值对的有符号和
\[
\sum_{s\ne t}
\left(\langle J_s,J_t\rangle-\frac{\gamma_s\gamma_t}{L}K_Z(s-t)\right).
\tag{2}
\]

还可以把 (2) 的 \(K_Z\) 换成完整惯性卷积
\[
K_\infty(h)=
\prod_{p\in\mathcal D\ {\rm prime}}
(1+1/p)(1-p^{-v_p(h)-1}),\qquad h\ne0.
\]
局部式直接由 \(\sum_{k\ge0}c_{p^k}(h)/p^{2k}\) 得到。其替换误差能对真实标签对取**绝对和**。由 Ramanujan 和的除数公式，
\[
\sum_{\substack{m>Z\\m\in\mathcal D}}\frac{|c_m(h)|}{m^2}
\ll
\sum_{\substack{d\mid h\\d\in\mathcal D}}
\frac{\min(1,d/Z)}d.
\]
固定四个指数中的三个，最后一个落在至多一个乘法阶同余类，故 \(d\mid s-t\) 的异值对数为 \(O(L^3+L^4/\log(2d))\)。又有 \(\sum_{d\le u,d\in\mathcal D}d^{-1}\ll\sqrt{\log(2u)}\)。在 \(d=Z\) 分段求和，将上式的标签对总账控制在
\[
O\!\left(L^{7/2}+\frac{L^4}{\sqrt{\log(2Z)}}\right).
\]
乘回 (2) 的 \(1/L\) 后是 \(o(L^3)\)。因此已控制的惯性卷积可以一次扣完整，且这笔误差同样适用于任何异值对掩码。

## 可移除的异值小间距区

设 \(D\ge1\)。真实双标签上筛及 (1) 中的有限投影核都由同一个碰撞因子控制：
\[
S(h)=\prod_{\substack{p\mid h\\ p\in\mathcal D\ {\rm prime}}}(1+1/p).
\]
真实项逐对至多 \(O(S(h)/L+T^{-1/2})\)，也有 \(|K_Z(h)|\ll S(h)\)。后者可对各素数幂的 Ramanujan 项取绝对值再相乘。

对 \(0<|s-t|\le D\)，分两个互斥部分。

- **两标签都不超过 \(4D\)。** 全部指数长度为 \(O(\log(2D))\)。沿用实际指数差的碰撞平均，\(S(s-t)\) 的总和为 \(O(\log^4(2D))\)。
- **至少一条标签大于 \(4D\)。** 给定 \(s\)，必有 \(s>3D\)，且 \(t\) 的较大幂落在 \([(s-D)/2,s+D]\)。这个区间的端点比至多 \(4\)，所以只需试常数个底数和指数。固定这一幂后，另一条 \(t\) 轴仍可用于读 \(d\mid s-t\)。故该区中满足此整除的带重数对数为
  \[
  O\!\left(L^2\left(1+\frac{L}{\log(2d)}\right)\right).
  \]
  将 \(S(h)\) 按素数至多 \(L\) 的平方自由惯性除数展开，大于 \(L\) 的碰撞素数给有界因子。第一项累积为 \(O(L^2\sqrt{\log L})\)。第二项为 \(O(L^3)\)，因为 \(\sum_{d\in\mathcal D}1/(d\log(2d))<\infty\)。所以这一区的碰撞总账为 \(O(L^3)\)。

由此，不仅 (2) 的小间距子和，连**实际投影外逐对内积的同一个子和**也满足
\[
\left|
\sum_{0<|s-t|\le D}
\langle(1-P_Z)J_s,(1-P_Z)J_t\rangle
\right|
\ll_{A,B} L^2+\frac{\log^4(2D)}{L}.
\]
逐对端点和 Gram 误差已计入。特别地，取 \(D=X^\theta\) 时，这一区在 \(L^3\) 归一化下的上极限为 \(O(\theta^4)\)。

## 原生核对

取 \(s=3^4+1=82\)、\(t=3^6+5^2=754\)，两轴均改变，\(v_7(t-s)=1\)、\(v_{11}(t-s)=0\)。仅在 \(7^2,11^2\) 上的有限局部卷积为 \(46080/41503\)。实际目标取 \(n=r+216k\)、\(1000\le k<1500\)，直接分解正剩余，两个标签同时命中的次数分别为 \(172,167\)。

Run `python3 -I -B verify.py` from this directory. This checks only the exact local product and two real pair slices, not the analytic bound.

 余下的明确输入，是对大间距核心异值对的
\[
\sum_{|s-t|>D}
\left[
\mathbb E_{I_r}b_2(n-s)b_2(n-t)
-\frac{\gamma_s\gamma_t}{L}K_\infty(s-t)
\right]
\]
给出主阶以下的**带符号**上界。这里的卷积只扣除已控制的惯性投影，剩余仍可能含更深的 \(2,3\) 坐标贡献。小间距已支付，大间距真实配对及实际零率仍未闭合。

Depends on #1765, #1769 and #1771 for fixed and moving spectral inputs. The all-fixed-B input and this quantitative reduction will be independently reviewed; no new zero-rate claim.
