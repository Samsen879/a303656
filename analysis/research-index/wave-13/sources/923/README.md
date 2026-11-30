# Remove short-ratio neighborhoods from the small-gcd cross-side core

Depends on #921. Uniform absolute counting covers nonzero deviations as well as exact ratios; it does not solve the signed complement. In the finite control the read-prime interval is [39000,47000], so the uniqueness argument needs width 8000, not an upper bound on the prime itself. Run `node verify.js`.

**可以从 #921 的小公因子核心中扣除整族短有理比邻域，包括非零偏差。** 在 #914 的代表指数盒，设 \(x_i=k_i/(k_1,k_2)\)。所有满足
\[
|u x_1-v x_2|\le X^{.150},
\qquad 1\le u,v\le X^{.100},\qquad (u,v)=1
\]
的项，按原权求绝对和为 \(O(H(E/c)^2X^{-1/100})\)。这个界对实际目标端点、硬带及原掩码一致。其余约化商的带符号平均仍未解决。 [#921 的小公因子归约](https://github.com/Samsen879/a303656/pull/921/files) [#914 的代表指数盒](https://github.com/Samsen879/a303656/pull/914/files)

### 计数引理

沿用 \(J=E/c\)、\(K_i=(De_i+w)/c=\ell_i k_i\)、\(e_2=e_1+cj\)。固定原生标签及 \(q,a,g\)。设 \(G=(k_1,k_2)\le Z\)，且 \(D/Z\) 大于第二侧读素数区间的长度。对任意 \(B,T\ge1\)，满足
\[
|u(k_1/G)-v(k_2/G)|\le T,\qquad 1\le u,v\le B
\tag{1}
\]
的地址，按原权求绝对和至多为
\[
\ll_\varepsilon HJ\,X^\varepsilon\bigl(B^2+TB\log(2B)\bigr).
\tag{2}
\]
计数允许把同一地址的多个 \((u,v)\) 重复计入。

先选第一侧 \(K_1\asymp HJ\)。它只有 \(O(1)\) 枚原尺度读素数，所以有 \(O(HJ)\) 个 \((K_1,\ell_1)\)。由 \(D e_1=cK_1-w>0\)，\(D\) 必须是右侧的正因子，且每个 \(D\) 唯一确定 \(e_1\)。再枚举 \(G\mid k_1\)，这两次枚举合计花 \(X^\varepsilon\) 以内的除子预算。

现在固定 \(u,v\)。式 (1) 把整数 \(k_2/G\) 限制在长度 \(2T/v\) 的区间里。**每个候选 \(k_2\) 至多允许一个第二侧读素数。** 事实上，行列式条件给出
\[
k_2\ell_2\equiv K_1\pmod D.
\]
若有解，\(b=(k_2,D)\) 整除 \((K_1,D)=\delta=(D,w)\)。由 #921，\(\delta\mid G\)，于是解落在模 \(D/b\ge D/Z\) 的单一余类。原读素数区间装不下第二个解。之后 \(K_2\)、\(j=(K_2-K_1)/D\) 和 \(e_2\) 都已确定。对 \(u,v\) 求和得到 \(O(B^2+TB\log(2B))\)。

这个上界保留每项的原 \(\chi_4(\ell_1\ell_2)\)、\(B(e_1)B(e_2)\) 和实际伴随素数。绝对值计数只用 \(B(e_i)\le \log e_i\) 及伴随素数倒数和的谐和上界。原 Boolean 门、Möbius 权、低模条件和两个窗端点仍可全部施加。

在 #914 的指数盒中，\(D\gg X^{.620}\)、\(J\gg X^{.267}\)，而 \(\ell_2\le X^{.430}\)。取 #921 的 \(Z=X^{.060}\)，唯一性条件有充分余量。再取 \(B=X^{.100},T=X^{.150}\)，式 (2) 除以 \(HJ^2\) 后有 \(0.017\) 的指数余量，吸收对数及除子预算后可取节省 \(X^{-1/100}\)。剩下的具体输入是式 (1) 的**补集**上，带原权的 \(\chi_4(x_1x_2)\) 平均。

### 原生对照

对 \(1\le u,v\le8\) 的互素系数，三行的最小偏差分别为 \(547,1913,1\)。前两行在有限阈值 \(T=500\) 下都处于补集，且符号相反。第三行的约化商为 \(139,167\)，满足 \(6\cdot139-5\cdot167=-1\)，说明删去精确比例仍会留下真正的近比例地址。它的 \(G=317\) 来自 \((D,w)\)。

