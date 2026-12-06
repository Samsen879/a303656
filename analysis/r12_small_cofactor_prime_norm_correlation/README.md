# Trim the actual prime–affine-norm mixed moment by cofactor mass

**固定真商、移动大素数，可以无条件控制 \(V_X\)–\(P_X\) 混合矩的整个小商端。** 更一般地，任意商集合的交叉代价可用它的加权调和质量控制。剩下的是正对数高度商上的真实“素数–仿射两平方”相关。这次的界还不能判定 \(\mathbb E(V_XP_X)-\alpha E\) 的符号。

### 实际交叉上界

沿用 \(X<n\le2X,\ n\equiv11\bmod216,\ n\equiv a\bmod7\) 的实际均匀平均，以及两组完整 \(3/5\) 标签。写 \(L=\log X\)。\(V_X\) 是除以 \(\sqrt L\) 的真两平方布尔计数。\(P_X\) 是前轮的内部正区，保留实际分解 \(m_s=Aqp\)、\(b(A)=1\)、\(I(A)\le X^{1/2000}\)，并满足
\[
.501\le\frac{\log p}{L}\le.990,\qquad
.001\le\frac{\log q}{L}\le1-\frac{\log p}{L}-.00001.
\]
两枚素数均为惰性素数，原权为 \(2\log q/L\)，标签和除以 \(\sqrt{2L}\)。

令 \(P_X[\mathcal A,\mathcal Q]\) 再限制 \(A\in\mathcal A,q\in\mathcal Q\)。集合可依赖 \(X\)。记
\[
\Gamma(d)=\prod_{\substack{\ell\mid d\\\ell\ge11,\ \ell\equiv3(4)}}(1+C/\ell)
\]
，其中 \(C\) 为绝对常数。则一致地有
\[
\boxed{\displaystyle
0\le\mathbb E\bigl[V_XP_X[\mathcal A,\mathcal Q]\bigr]
\ll
\left(\sum_{\substack{q\in\mathcal Q\\ X^{.001}\le q\le X^{.499}}}
          \frac{\log q}{Lq}\right)
\frac1{\sqrt L}\!
\sum_{\substack{A\in\mathcal A\\A\le2X^{.499}}}
          \frac{b(A)\Gamma(A)}A
+X^{-1/3}.}
\]
首和只取惰性素数。特别地，对任意 \(0\le\delta\le .499\)，
\[
\mathbb E\bigl[V_XP_X[A\le X^\delta]\bigr]
\ll \sqrt{\delta+L^{-1}}+X^{-1/3}.
\]
因此整个 \(A\le\exp(L^\rho)\) 端在混合矩中为 \(O(L^{-(1-\rho)/2})\)，对固定 \(0<\rho<1\) 成立。从 \(P_X\) 删除这部分时，损失是对**实际共同目标配对**的估计。

### 换元与筛账

固定正区标签 \(s\)、布尔标签 \(t\)、真实商 \(A\) 和伴随素数 \(q\)。置 \(h=(s-t)/9\)。则
\[
n=s+9Aqp,\qquad m_t=Aqp+h.
\]
目标同余给 \(p\) 的一个模 \(168\) 单位地址。实际素数窗是
\[
\frac{X-s}{9Aq}<p\le\frac{2X-s}{9Aq}
\]
与原指数门的交集。同标签贡献为零，因为正区余量含两个奇赋值惰性素数。

在这条实际进程上对 \(p\) 作筛。每个筛素数先排除 \(p\equiv0\) 的类。对 \(\ell\nmid Aq h\) 的惰性素数，还排除 \(v_\ell(Aqp+h)=1\) 的 \(\ell-1\) 个模 \(\ell^2\) 类。后者与素性坏根不相交。若 \(\ell\mid h\) 而 \(\ell\nmid Aq\)，仿射根落在素性的零类里，只计一次。若 \(\ell\mid Aq\)，保留素性筛并放宽额外条件。使用水平 \(X^{1/100}\) 的素数幂 Selberg 筛，得到每个实际进程上界
\[
\ll
\frac{X\,\Gamma(A)\Gamma(h)}{Aq\,L^{3/2}}
+X^{1/50}+1 .
\]
分母的 \(3/2\) 来自全素数的一层排除和惰性素数的额外一层排除。具体地，全素数的一层分母增量为 \(1/\ell+O(\ell^{-2})\)，额外增量也是 \(1/\ell+O(\ell^{-2})\)，后者在分母截断中占 \(\ell^2\)。取足够小的固定筛素数指数，欧拉积至少一半质量落在水平内。删掉额外根的代价至多 \(\Gamma(Aq h)\)，其中单素数 \(q\) 的因子一致有界。[Nowak，素数幂 Selberg 筛 Lemma 1](https://arxiv.org/abs/math/0410010)

真实标签差的 \(\Gamma(h)\) 平均有界，仍由冻结一个指数后的乘法阶计数给出。由于 \(Aq\ll X^{.499}\)，每对标签的 \((A,q)\) 数为 \(O(X^{.499}L)\)，筛误差可直接相加。最后除以实际目标数及 \(L\) 的配对归一化。真范数在惰性素数处只取偶赋值，因此 \(\Gamma(A)\) 对其调和和只引入一个收敛的欧拉积，给
\(\sum_{A\le H}b(A)\Gamma(A)/A\ll\sqrt{\log(2H)}\)。

### 仍缺的真实输入

去掉上述低高度端后，仍需估计下面这个**实际加权和**，精度为 \(o(XL)\)：
\[
\sum_{s\ne t}\ \sum_{A,q}
  b(A)\mathbf1_{I(A)\le X^{1/2000}}
  \frac{2\log q}{L}
  \sum_{\substack{p\ {\rm inert\ prime}\\p\text{ 在实际进程及原指数门内}}}
  b(Aqp+(s-t)/9).
\]
内层是移动素数上的仿射范数指示，外层仍带真实范数商及原生标签差。当前上界只使用了内层真范数的必要条件，没有比较它与给出 \(\alpha E\) 的主项。由先前已证的混合矩，所缺的偏差恰是
\[
\langle V_X-Z_X,G_X\rangle
=\mathbb E(V_XP_X)-\alpha E+o(1),\qquad G_X=P_X-\alpha Z_X .
\]

### 同一真实进程的正反控

在同一个 \(X=2^{48}\)、\(A=557,\ q=1087\)、\(s=3206,\ t=62174\) 上，两枚实际素数同为 \(127\bmod168\)，均通过原正区指数门。第一条仿射余量是范数，第二条不是。两条余量都没有 \(431\) 以下的惰性素因子。

Replay: `python3 -I -S -B verify.py`.

输出为 `480744040711979 53416004516645 True` 和 `480764180700155 53418242293109 False`。这个对照核查了同一换元、原窗口和真布尔门。它不给出所缺的渐近偏差。全程只读。
