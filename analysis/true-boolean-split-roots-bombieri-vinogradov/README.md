# Signed cancellation for actual unbalanced split roots

在 \(pq\asymp X\) 的高模数区间，**\(p\) 与 \(q\) 落在不同余量上的两种 CRT 根，各自都有带符号消去**。较小的素数可在任意固定幂区间 \(X^\alpha<p\le X^\beta\) 中变化，其中 \(1-\theta<\alpha<\beta<1/3\)，Selberg 截止为 \(Z=X^\theta\)。同一证明覆盖乘上固定惯性素数 \(r\) 后的四种混合根。证明保留真实窗口端点和原 Selberg 系数，所得范围是选定的高模数块。

## 定理和量词

记 \(L=\log X\)，\(M_X=L^2/(\log3\log5)\)。固定 \(W\ge7,\ k\ge1\)，令
\[
J=432\prod_{\substack{7\le \ell\le W\\\ell\equiv3\ (4)\\\ell\ {\rm prime}}}\ell^{2k}.
\]
取原生标签 \(s=3^c+5^d,\ t=3^{c'}+5^{d'}\le2X\)，四个指数为奇数，\(c,c'\ge3\)，\(s\ne t\)，且 \(s\equiv t\pmod {16}\)。按指数对计标签重数。取任意实际低模单元 \(B\bmod J\)，满足 \(B\equiv4\pmod{216}\) 及 \(B-t\equiv4\pmod {16}\)。在任何半开区间 \(I=(x_-,x_+]\subseteq(X,2X]\) 内，记 \(N_B=\#\{n\in I:n\equiv B\pmod J\}\)。因此也可选择 \(I\) 使两个余量都为正。

固定 \(2/3<\theta<1\) 和 \(1-\theta<\alpha<\beta<1/3\)。令 \(h=(t-s)/4\)，只取
\[
 X^\alpha<p\le X^\beta,\qquad \frac{X}{8p}<q\le\frac{X}{6p},\qquad
 p\equiv q\equiv7\pmod {12},\qquad p,q\nmid h ,
\]
其中最后一个条件指两个素数分别不整除 \(h\)。设 \(C_B\) 为该单元中 \(p\mid n-s,\ q\mid n-t\) 的真实计数。可另外固定一个惯性素数 \(r>W\)，限于 \(r\nmid h\) 的标签对，并把 \(r\mid n-s\) 或 \(r\mid n-t\) 加入计数。基本情形令 \(a=1\)，附加 \(r\) 时令 \(a=r\)。

令 \(f(u)=1-\log u/(\theta L)\)，或 \(f\equiv1\)。对每个标签对、每个单元、每个 \(I\)，一致有
\[
\sum_{p,q} f(p)f(q)\left(C_B-\frac{N_B}{apq}\right)
=O_A\!\left(XL^{-A}+X^{1-\alpha}+X^\beta\right)
\tag{1}
\]
对任意固定 \(A>0\) 成立。交换 \(s,t\) 后同样成立。用下文定义的**原最优 Selberg 平方系数**替换 \(f(p)f(q)\)，再对所有实际标签对及允许单元求和，带符号余项是
\[
o\!\left(\frac{XM_X^2}{\log X}\right).
\tag{2}
\]
单元和窗口可按标签对选择。也可以给每个标签对及单元乘有界系数，只要该系数不随 \(p,q\) 变化。

### 精确除数切换

写 \(n=t+4vq\)，\(J_0=J/4\)，\(v_0=(B-t)/4\)。基本混合根精确等价于
\[
 x_-<t+4vq\le x_+,\qquad
 vq\equiv v_0\pmod {J_0},\qquad
 p\nmid v,\qquad q\equiv-hv^{-1}\pmod p.
\tag{3}
\]
若 \(r\) 跟 \(s\)，再加 \(vq\equiv-h\pmod r\)。若 \(r\) 跟 \(t\)，再加 \(vq\equiv0\pmod r\)。这也给出有限的双端点取整公式。固定 \(p,q\)，把 \(v\) 的条件合为 \(v\equiv v_*\pmod {pJ_0a}\)，令 \(g=t+4qv_*\)，则
\[
 C_B=\left\lfloor\frac{x_+-g}{Japq}\right\rfloor-
     \left\lfloor\frac{x_--g}{Japq}\right\rfloor .
\]
互补根用交换后的标签重新计算，保留 \(h\) 的符号。

### 一致消去

按 \(p\asymp P\) 分块，记 \(Q\asymp X/P\)。设 \(D=J_0a\)。固定 \(q\bmod D\) 的一个单位类 \(b\equiv7\pmod {12}\) 后，式 (3) 固定一个 \(v\bmod D\)。每个 \(p,v,b\) 只需在模 \(pD\) 的一个单位类数 \(q\)，且 \(q\) 的范围是原素数带与式 (3) 给出的区间之交。负 \(v\) 只会反转端点。左极限处理开端点，分部求和处理 \(f(q)\)。

这里 \(|v|\ll P\)，而 \(P^3\le X^{3\beta}\)。所以模数 \(pD\) 落在最大型 Bombieri–Vinogradov 的 \(\sqrt Q/(\log Q)^C\) 范围内。每个模数的最大误差至多支付 \(O(P)\) 次，故每块误差为 \(O_A(PQ/(\log Q)^A)\)。对 \(O(L)\) 块求和时，预先多取一个对数幂即可。此估计允许每个 \(p,v\) 读取由真实 \(h\) 决定的单位类。 [Vaughan, The Bombieri–A. I. Vinogradov theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf)

把主项积分与 \(v\) 求和交换。固定积分变量 \(u\) 和单位类 \(b\)，可用的 \(v\) 个数是
\[
 (1-1/p)\frac{|I|}{4uD}+O(1).
\]
其中 \(O(1)\) 来自两个实际端点和删除一个模 \(p\) 类。因 \((1-1/p)/\varphi(pD)=1/(p\varphi(D))\)，求和后的主项恰是 \(|I|/(Jap)\) 乘素数带中 \(f(q)/q\) 的主项。再用固定模 \(12\) 的素数定理换回真实素数和。取整的总成本为 \(O(X^{1-\alpha})\)。换 \(|I|/J\) 为 \(N_B\) 的成本更小。最后，\(|h|\ll X\) 至多有 \(O(1)\) 个位于该带的素因子 \(q\)。删去它们，每个 \(p,q\) 只影响 \(O(1)\) 个 \(v\)，成本 \(O(X^\beta)\)。可以从一开始就跳过 \(p\mid h\)。这证明了 (1)。

这个块本身具有所需尺度。若 \(|I|\asymp X\)，固定模 \(12\) 的素数定理给出未加权主项
\[
 \sum_{p,q}\frac{N_B}{apq}
 \sim \frac{|I|}{JaL}\frac{\log(4/3)}{16}
       \int_\alpha^\beta\frac{du}{u(1-u)} .
\]
因此消去的是一个有 \(\asymp X/L\) 真实计数的块。也由 (1) 得到一致的绝对质量界 \(\sum_{p,q}(C_B+N_B/(apq))\ll X/L\)。

### 带回原 Selberg 系数

对平方自由的 \(d\)，令 \(V_h(y)\) 为 \(j\le y\) 上的平方自由权重和，每个素因子 \(\ell\) 的权重为 \(2/(\ell-2)\)，只准许 \(\ell>W,\ \ell\equiv3\pmod4,\ \ell\nmid h\)。\(V_{h,d}\) 再排除 \(d\) 的素因子。在准许的 \(d\le Z\) 上，原最优系数为
\[
 \lambda_d=\mu(d)\prod_{\ell\mid d}(1-2/\ell)^{-1}
                 \frac{V_{h,d}(Z/d)}{V_h(Z)}.
\]
其绝对值至多 \(1\)，因为可把 \(V_{h,d}(Z/d)\) 中每一项乘上 \(d\) 的每个因子，所得项均在 \(V_h(Z)\) 内。对当前素数带，\(pq>Z\)，而 \(pr,qr\le Z\)。所以按最小公倍数展开的系数恰为
\[
 W_h(pq)=2\lambda_p\lambda_q,\qquad
 W_h(pqr)=2(\lambda_{pr}\lambda_q+\lambda_p\lambda_{qr}+\lambda_{pr}\lambda_{qr}).
\]

先固定 \(T>\max(W,r)\)，只删除 \(\ell\le T\) 的碰撞素数。可能的删除集有限。相应 \(V(y)\sim C\log y\)，其中 \(C>0\)。这是非负 Tauberian 定理的直接应用，Dirichlet 级数除以 \(\zeta(1+z)/L(1+z,\chi_4)\) 后的 Euler 乘积在 \(z=0\) 收敛到正数。删掉固定 \(r\) 使常数乘 \(1-2/r\)，恰好抵消 \(\lambda_{ur}\) 的额外因子。删掉增长中的 \(u=p,q\) 只改变相对量 \(O(1/u)\)。素数带保证 \(\log(Z/(ur))\gg L\)，因此在冻结的权重中，\(\lambda_u=-f(u)+o_T(1)\)，\(\lambda_{ur}=f(u)+o_T(1)\)，一致成立。两个 \(W_h\) 分别可用 \(2f(p)f(q)\) 和 \(-2f(p)f(q)\) 代替。 [Nowak, Lemma 2](https://arxiv.org/pdf/math/0410010)

恢复大碰撞素数时，每个权重和的比值夹在 \(1\) 和
\[
 B_T(h)=\prod_{\substack{\ell>T,\ \ell\equiv3\ (4)\\\ell\mid h}}(1-2/\ell)^{-1}
\]
之间，方向取冻结权重和除以实际权重和。故系数替换误差为 \(O(\min(1,B_T(h)-1))+o_T(1)\)。以下原生平均控制足以去掉冻结。

- 展开 \(B_T(h)-1\)，用 \(w(e)=3^{\omega(e)}/e\) 支配含有 \(>T\) 素因子的平方自由惯性除子。固定三个指数，第四个在奇数指数上以底数 \(9\) 变化，解数是 \(O(L/\operatorname{ord}_e(9)+1)\)。
- \(\sum_e w(e)/\operatorname{ord}_e(9)\) 收敛。若阶数至多 \(U\)，所有素因子都整除 \(\prod_{j\le U}(9^j-1)\)，其对数为 \(O(U^2)\)。在 \(U^2\) 处分开素因子并用 Mertens 界，得 \(\sum_{\operatorname{ord}_e(9)\le U}w(e)\ll(\log(2U))^3\)。对阶数按二倍区间求和即得收敛。
- 取 \(E=\exp((\log(2L))^2)\)。对 \(e\le E\)，归一化后取整项成本 \(O((\log E)^3/L)=o(1)\)。对 \(e>E\)，用 Rankin 指数 \(\sigma=1/\log(2L)\)。因 \(0<|h|\ll X\)，\(\prod_{\ell\mid h}(1+3\ell^{\sigma-1})\ll(\log(2L))^{O(1)}\)。这可在 \(L^2\) 处分开素因子直接得到。再乘 \(E^{-\sigma}=1/(2L)\)，这一段一致为 \(o(1)\)。

所以 \(M_X^{-2}\sum_{s,t}(B_T(h)-1)\) 的上极限随 \(T\to\infty\) 归零。用上面的绝对质量界支付替换误差，先令 \(X\to\infty\)，再令 \(T\to\infty\)，即得 (2)。整个平均保留共享指数和标签重数。

## 标准库复验

取 \(\theta=3/4,\ \alpha=13/50,\ \beta=13/40\)，\(J=432\cdot49,\ r=11\)。程序逐个比较直接枚举和取整后的整条命中列表，并检查命中点作为右端点时保留、作为左端点时删去。三组输出的计数依次对应基本、\(r\) 跟 \(s\)、\(r\) 跟 \(t\)。

运行 `python3 verify.py`。该程序复验实际根、符号和半开端点；渐近结论依赖上面的最大型 Bombieri–Vinogradov 证明，不从有限测试推出。互补的同标签块见 #568；平衡模数与总体余项依然未解。
