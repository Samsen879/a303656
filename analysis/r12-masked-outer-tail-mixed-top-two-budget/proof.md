**#690 的分侧互补扇区可以控制在原比较预算的一半以内。** 保持 \(Z=X^{3/5}\)、固定 \(W\ge\max(7,H)\)、实际窗口 \((X,2X]\) 和原模 7 条件权。计入所有 \(m>2X\) 中最大两素因子 \(p<q\) 满足 \(pq>X/2\)、且分读两条标签的路由。辅因子只受原 Selberg 支撑限制。对 \(B=4,220\bmod432\) 分别有
\[
\boxed{\displaystyle
\mathscr R^{\rm split}_{B,X}
\le \left(K_{\rm split}-\frac1{7128}+o(1)\right)C_{B,X},
\qquad K_{\rm split}<\frac16 .
}
\]
这里 \(C_{B,X}\) 是上一轮固定屏蔽的主项预算。升筛级可节省 \(C_{B,X}/3\)，所以这个完整分侧扇区至多用掉其中一半。它与 #690 共读一侧的路由不交。证明使用真实命中的伙伴数上界和单侧二次型，不需要分侧命中独立。 [#690 的同侧扇区](https://github.com/Samsen879/a303656/pull/690/files)

### 保留完整辅因子的命中恒等式

固定原生标签 \(s,t<X\)，令 \(h=(t-s)/4\ne0\)。在活动单元上记 \(z_s=(n-s)/4,\ z_t=(n-t)/4\)，两者都在 \((0,X/2)\)。用 \(\nu(n)=w(n)\chi_{s,t}(n)\) 记实际窗口内的模 7 条件权与小惯性素数屏蔽，\(P=\sum_n\nu(n)\)。好素数仍指 \(\ell>W,\ \ell\equiv3\bmod4,\ \ell\nmid h\)。

记 \(A(d)=\prod_{\ell\mid d}(1+2/(\ell-2))\)，并用 #690 的未归一化系数
\[
\alpha_y(d)=\mu(d)A(d)V_{h,d}(y/d),\qquad
S_y(n)=\sum_{d\mid z_sz_t}\alpha_y(d).
\]
所有除子和都在好素数支撑上，原硬截止照常生效。对核心 \(p<q,\ pq>X/2\)，令 \(y_p=Z/p,\ y_q=Z/q\)。在实际命中 \(p\mid z_s,\ q\mid z_t\) 上，完整辅因子的命中权重恰为
\[
\frac{2A(p)A(q)}{V_h(Z)^2}
\left[S_{y_p}(n)S_{y_q}(n)
-\mathbf1_{pq\le2X}V_h(y_p)V_h(y_q)\right].
\]
反向同理。证明是把原有序除子对写为 \((pu,qv)\) 或其交换。辅因子 \(c=[u,v]\) 的每个素数在命中时只能读一侧，因为它不整除 \(h\)。所以全部辅因子命中可直接展开为上述乘积。若 \(pq\le2X\)，仅 \(c=1\) 落在外带之外，必须扣除。该扣项非负，故求单边上界时可以先估完整乘积。

每个模数的分侧路由和 #690 同侧路由都有 \(2\cdot2^{\omega(c)}\) 条，因此两者的**均匀扣项完全相同**。以下只估 #690 没有的实际分侧命中。

### 单侧平方给出严格预算

固定 \(p\mid z_s\)。一个可配的较大 \(q\) 必须满足 \(q>\sqrt{X/2}\)，而 \(z_t<X/2\)，所以至多有一个。固定 \(q\mid z_t\) 时，可配的较小 \(p\) 都大于 \(X/(2Z)\)，所以至多有两个，三者相乘将超过 \(z_s\)。这是逐目标整数的计数。

对任一轴 \(s_0\in\{s,t\}\) 和任一核心候选 \(\ell\)，固定屏蔽上的精确 CRT 展开给出
\[
\sum_n\nu(n)\mathbf1_{\ell\mid z_{s_0}}S_{Z/\ell}(n)^2
=
\frac P\ell V_h(Z/\ell)
+O_{W,H,w}\bigl((Z/\ell)^2L^4\bigr),
\qquad L=\log X .
\]
主项来自 #690 的二次型对角化，此处两个截止相等。误差来自每个固定低模纤维、每条根的实际取整。展开平方后，用 \(|\alpha_y(d)|\le V_h(y)\ll_W1+\log y\) 和 \(\sum_{d\le y}2^{\omega(d)}\ll y\log(2y)\) 即得显示界。核心素数 \(\ell\) 与全部小除子互素，因为 \(\ell^2>Z\)。将误差对 \(\ell>X/(2Z)\) 求和，只支付 \(O(X^{4/5}L^4)\)。因此这里可以先固定真正的模 7 权和赋值屏蔽，再取 \(X\to\infty\)。

令 \(\theta=3/5\)，
\[
F(a)=\int_a^\theta\frac{\theta-u}{u}\,du
=\theta\log(\theta/a)-\theta+a,\qquad
D_h=\prod_{\substack{\ell>W,\ \ell\equiv3(4)\\\ell\mid h}}(1-2/\ell).
\]
#690 的一致 \(V_h\) 渐近和固定模素数倒数和表明，较小轴与较大轴的边际平方和分别为
\[
\frac{Pa_WD_hL}{2}\bigl(F(2/5)+o(1)\bigr),
\qquad
\frac{Pa_WD_hL}{2}\bigl(F(1/2)+o(1)\bigr).
\]
这里可把 \(A(\ell)^2=1+o(1)\) 吸入误差。对真命中边用 Cauchy–Schwarz，较小轴的平方和至多计一次，较大轴至多计两次。加上两个方向和原权前因子，完整分侧命中的单边上界为
\[
\frac{P}{a_WD_hL}\bigl(K_{\rm split}+o(1)\bigr),
\qquad
K_{\rm split}=\frac{2}{\theta^2}
       \sqrt{2F(2/5)F(1/2)}.
\]
所有误差对原生标签一致。用交错级数上界 \(\log(3/2)<203/500\)、\(\log(6/5)<183/1000\)，可精确认证 \(K_{\rm split}^2<5341/202500<1/36\)。再计入与 #690 完全相同的负均匀扣项，即得开头的结论。按两个实际 \(N_B/N_{216}\) 权重合并即可回到原模 216 切片。 [固定模素数倒数和输入](https://www.sciencedirect.com/science/article/pii/S0022314X07000443) · [#690 的一致渐近与扣项符号](https://github.com/Samsen879/a303656/pull/690/files)

### 真窗口复验

取 \(X=32768,\ Z=512,\ W=H=7\)，保留 \(f(n\bmod7)^{-2}\) 和原赋值屏蔽。程序一边直接枚举原有序除子对与真窗口命中，一边独立使用签名乘积计算 \(S_y\)。两条等式比较均使用有理数。

Run `python replay.py` for the exact signed cutoff identities and constant bound.
