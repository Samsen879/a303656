# Exact synchronized determinant for the remaining native cross-side core

Depends on #923. The sufficient hypothetical signed estimate must include the actual Vaughan and companion-prime weights inside the sum, never multiply them onto an unweighted estimate after cancellation. The Bettin–Chandee comparison is an exponent deficit for the specified relaxed substitution, not a lower bound or a claim that the theorem handles the synchronized original support. The primary reference is [Bettin–Chandee, Corollary 1](https://arxiv.org/pdf/1502.00769). Check endpoints and exact identities with `node verify.js`.

我把 #923 的高分母补集精确写成了一个带同步条件的原生行列式问题。**Bettin–Chandee 推论 1 的自然代入保留了两枚真素数的符号和 Vaughan 权，但其误差上界比所需尺度高 \(X^{.56585+o(1)}\)。** 这个差额在加入实际窗和同步门之前就已出现。以下给出精确转移及足以结清该导子的一条条件估计。 [#923 的高分母补集](https://github.com/Samsen879/a303656/pull/923/files) [Bettin–Chandee 推论 1](https://arxiv.org/pdf/1502.00769)

### 保留原权的行列式

固定实际标签及 \(q,a,g,j\)，沿用 \(c=qa/g,\ w=h/g,\ e_2=e_1+cj\)。写
\[
K_i=(De_i+w)/c=\ell_i k_i,\qquad
G=(k_1,k_2),\qquad x_i=k_i/G.
\]
定义两个交叉乘积
\[
n_1=e_1\ell_2,\qquad n_2=e_2\ell_1.
\]
则
\[
\boxed{\quad x_1 n_2-x_2 n_1=wj/G,\qquad (x_1,x_2)=1.\quad}
\tag{1}
\]
右边是整数，因为 \(G\mid K_1,K_2\)，且原行列式为 \(e_2K_1-e_1K_2=wj\)。

在原指数盒，\(e_i<\ell_1,\ell_2\)。所以 \(n_1,n_2\) 各自的最大素因子唯一恢复 \(\ell_2,\ell_1\)，其余因子恢复 \(e_1,e_2\)。这使原权 \(B(e_1)\chi_4(\ell_2)\) 和 \(B(e_2)\chi_4(\ell_1)\) 分别成为两条 \(n\) 轴上的真实系数，伴随素数的单侧权也可放在相应轴上。四素数互异等联合门仍须保留。

逆向转移也可精确写出。先施加 \(e_2-e_1=cj\)，再由 (1) 得
\[
\frac{cG\ell_1x_1-w}{e_1}
=\frac{cG\ell_2x_2-w}{e_2}=D.
\]
若 \(b=(e_1,e_2)\)，这两个分式的共同分母整除 \(b\)。因此 \(b=1\) 时自动恢复整数 \(D\)，一般情形只需核对
\[
b\mid \frac{cG\ell_1x_1-w}{e_1/b}.
\]
右边的商已由 (1) 保证为整数。然后原 \(D\) 盒、两个目标端点、硬带、Boolean 与互素门、模 \(216/16\) 掩码均在恢复的原地址上检验。短有理比补集仍是对互素 \((x_1,x_2)\) 的原条件。这样保留了同一个移动 \(D\) 和同一个 \(j\)。 [#905 的原分组和权](https://github.com/Samsen879/a303656/pull/905/files)

### 已有定理的适用尺度

Bettin–Chandee 的行列式推论允许 \(n_1,n_2\) 带独立任意系数，要求 \(x_1,x_2\) 上的两个权为独立光滑函数。平衡尺度下，其误差含
\[
\|\alpha\|_2\|\beta\|_2\,N^{19/20+o(1)},\qquad n_i\asymp N.
\]
取 #914 内部的代表指数
\[
e_i\asymp X^{.375},\quad \ell_i\asymp X^{.428},\quad
c\asymp X^{.104},\quad H\asymp X^{.625},\quad J=E/c\asymp X^{.271}.
\]
即使只看一个有利的 \(e_i\bmod c\) 类、固定有界 \(G\)、暂以独立光滑窗替代联合截断，唯一分组给出的可用范数预算仍是
\[
\|\alpha\|_2\|\beta\|_2\ll X^{.271+.428+o(1)},\qquad N\asymp X^{.803}.
\]
于是定理的误差预算是 \(X^{1.46185+o(1)}\)，而整个固定 \(j\) 盒的目标尺度只有 \(HJ\asymp X^{.896}\)。实际同步 \(e_2-e_1=cj\) 和原联合门还超出该推论的独立权条件。因此这里的 \(0.56585\) 是**该代入的上界缺额**，并非原有符号和的下界。 [#914 的指数盒](https://github.com/Samsen879/a303656/pull/914/files) [Bettin–Chandee 的误差与光滑权假设](https://arxiv.org/pdf/1502.00769)

一个足够的后续输入是，对每个实际 \(j\)，在 (1) 中恢复全部原门后，**先对所有 \(G\le X^{.060}\) 一起作带符号求和**，证明其绝对值
\[
\ll_A HJ(\log X)^{-A}
\]
对任意固定 \(A\) 一致。乘回原伴随素数权和原 Vaughan 权，求和 \(O(J)\) 个实际 \(j\)，即可支付这一跨侧导子的高分母补集。这里的一致估计尚未证明。

### 精确原生复验

前两行保留相反符号，第三行检验 \(G>1\) 时右端确为 \(wj/G\)。程序复验实际区间、低模门和交叉乘积的唯一解码。三行都是有限恒等式对照。

