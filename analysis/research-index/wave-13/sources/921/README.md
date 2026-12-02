# Large-gcd truncation in the true cross-side core

Depends on #918. This removes a set by absolute count and isolates its exact residual sign after dividing by the common factor. It supplies neither true signed cancellation in the small-gcd remainder nor a new global bound. Run `node verify.js` for two matched coprime signs and a new literal nonunit-gcd control.

**#918 的双整除核心可以删去大公因子区，代价随公因子阈值按反比下降。** 在 #914 的实际内窗中，令 \(k_i=(De_i+w)/(c\ell_i)\)。对任意 \(Z\ge1\) 和固定 \(\varepsilon>0\)，所有 \(\gcd(k_1,k_2)>Z\) 的项，其原权绝对和为
\[
\ll_\varepsilon H(E/c)^2\,X^\varepsilon/Z.
\]
这项估计直接作用于移动双整除核心，保留真实伴随素数、Vaughan 权和窗口。互素核心仍可出现正负两号。 [#918 的双整除归约](https://github.com/Samsen879/a303656/pull/918/files) [#905 的原窗口和归一化](https://github.com/Samsen879/a303656/pull/905/files)

### 精确公因子公式

固定原生标签和 \(q,a,g\)，写
\[
K_i=(De_i+w)/c,\qquad e_2=e_1+cj,\qquad
\delta=(D,w).
\]
这里 \(K_i\) 是地址上的实际整数商。导子读到 \(\ell_i\mid K_i\)，此时 \(K_i/\ell_i\) 可以是合数，伴随素数仍按原门求和。

由 \((D,c)=1\) 得 \((D,K_1)=\delta\)，而 \(K_2-K_1=Dj\)。因此
\[
\boxed{\ (K_1,K_2)=\delta\,(K_1/\delta,j).\ }
\tag{1}
\]
确切地说，除以 \(\delta\) 后，\(D/\delta\) 与 \(K_1/\delta\) 互素。原支撑上 \((\ell_i,wc)=1\)，且 \(|j|\ll E/c<\ell_i\)，故 \(\ell_1,\ell_2\) 都不整除式 (1) 的右边。因此 \((k_1,k_2)=(K_1,K_2)\)。两个商都满足 \(K_i\equiv1\bmod4\)。若 \(G=(k_1,k_2)\)，原符号恰为
\[
\chi_4(\ell_1\ell_2)=\chi_4\!\left((k_1/G)(k_2/G)\right).
\tag{2}
\]
共同因子在符号里消掉，符号由约去公因子后的两个实际商决定。

为得到上界，置 \(J\asymp E/c\)，使原支撑包含于 \(0<|j|\le J\)。按 \(\delta\mid w\) 分组，\(D\asymp H\) 中至多有 \(O(H/\delta)\) 个可能 \(D\)。每个 \(D\) 有 \(O(J)\) 个 \(e_1\)，因为它读取唯一的 \(c\)-余类。现在固定 \(D,e_1\)。若 \(G>Z\)，式 (1) 迫使某个 \(u\mid K_1/\delta\)、\(u>Z/\delta\) 整除 \(j\)。非零倍数的计数至多为
\[
O\!\left(\tau(K_1/\delta)\,J\min(1,\delta/Z)\right).
\]
与 \(H/\delta\) 相乘后用 \(\min(1,\delta/Z)/\delta\le 1/Z\)，再对 \(\delta\mid w\) 求和。这给出所报上界。每个 \(K_i\ll X\) 只有 \(O(1)\) 枚原尺度读素数，伴随素数倒数和至多 \(O(\log X)\)，而 \(B(e_i)\le\log e_i\)。原 Boolean 门和 Möbius 权可随地址保留。以上只扩大了上界中的计数集，因而对真实端点、硬带和掩码的一切进一步截取一致。

例如在 #914 的代表区间 \(q\le X^{.102}\)、\(a\le X^{.003}\)、\(\ell_i\le X^{.430}\)，有 \(k_i\gg X^{.465}\)。如果正整数 \(u,v\le X^{.400}\) 满足 \(u k_1=v k_2\)，则 \(G\gg X^{.065}\)。取 \(Z=X^{3/50}\) 和 \(\varepsilon=1/100\)，**这整类小系数精确比例关系**的贡献为 \(O(H(E/c)^2X^{-1/20})\)。剩下的估计是 \(G\le X^{3/50}\) 上、带原权的式 (2) 的有符号平均。本次未取得该平均的主阶节省。

### 原生复验

前两行在 \(G=1\) 时符号相反。第三行是实际新地址，\(\delta=G=317>|j|\)，所以不能把式 (1) 简化成 \(G\mid j\)。该行同时核对真实伴随素数所读的乘积余类和双整除地址的实际窗。

