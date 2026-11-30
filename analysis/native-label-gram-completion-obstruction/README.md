# Low-frequency label Gram obstruction to termwise completion

This extends #905 for a common rectangular support with separable weights and a nonnegative D-envelope. It does not give the same lower bound for an arbitrary signed Möbius-derived D weight or coupled label-dependent support. The four-prime specialization requires its stated low-product endpoint condition. The replays check the two already-known literal addresses and independently verify the exact CRT diagonal coefficient at a small pair of primes. Run `python3 -I -S -B verify.py`.

**先对真实标签差 \(h\) 求和，再对完备频率取绝对值，仍付不起 Type II 的端点尺度。** 在实际窗口读到的低频带内，不同原生 \(h\) 的双逆元完备和在平方平均上近乎正交。标签平均至多带来对数级的帮助，逐频绝对预算仍比名义体积大一个正幂。这个结论也适用于保留真实 Vaughan 权 \(B(e)B(e+cj)\) 的完成法。

### 从 #905 的真实非对角地址出发

沿用 \(De+w=cK_1,\ D(e+cj)+w=cK_2\)，其中 \(w=h/g\)，\(K_i=\ell_i r_i\) 是互不共享素数的两组真实低轴乘积。先固定 \(c,j,g\) 和两枚来自不同组的素数，令 \(M=\ell_1\ell_2\)。对每个真实地址，\((w,M)=1\)：若 \(\ell_i\mid w\)，原方程会迫使 \(\ell_i\mid D e_i\)，而 \(D\) 的因子来自较小的 \(m,d\)，且 \(e_i<\ell_i\)。

令 \(D_w(e)\) 为下列两个逆元地址的 CRT 合并：
\[
D_w(e)\equiv-w\bar e\pmod{\ell_1},\qquad
D_w(e)\equiv-w\overline{e+cj}\pmod{\ell_2}.
\]
对实际标签地址的系数 \(\eta_w\)，先合并重复的 \(w\)，再设
\[
\mathcal K_\eta(A,B)=
\sum_w\eta_w\sum_{e\bmod M}' e_M\!\big(A D_w(e)+Be\big).
\]
系数允许有符号，也允许按真实标签、掩码或窗口兼容性选取。每次只在落于所选标签**各自实际窗口内**的共同矩形格上使用这一平均。固定 \(m,a\) 保留 \(b(m)b(a)\) 和 \((m,a)=1\)。目标同余可用仿射进程保留，其步长与 \(M\) 互素，重编号只改变频率的单位缩放和常相位。 [#553 的真实切片与标签](https://github.com/Samsen879/a303656/pull/553/files)

### 真实标签平均后的低频平方和

设 \(N_h\) 为非零合并系数的个数。原标签域给出 \(N_h\ll L^4\)，且不同 \(w\) 的差小于 \(M\)。对固定单位 \(A\) 和任一连续 \(B_0\) 个频率，有
\[
\sum_B|\mathcal K_\eta(A,B)|^2
=
B_0\sum_{w,w'}\eta_w\overline{\eta_{w'}}\,c_M(w-w')
+O\!\left(M^{3/2}\log(2M)\|\eta\|_1^2\right),
\tag{1}
\]
其中 \(c_M\) 是 Ramanujan 和。

证明是在两个素数模上分别计算交叉平方的 Fourier 变换。零频为 \(p\,c_p(A'(w-w'))\)。非零频归到
\[
p\sum_{x\ne0,-z}e_p\!\left(a/x-a'/(x+z)\right),
\]
其中 \(a,a'\) 都是单位。代换 \(y=(x+z)/x\) 后，所得是一个 Kloosterman 和删去一项，故为 \(O(p^{3/2})\)。乘回 CRT 两分量并完成 \(B\) 区间即得 (1)。若完成频率仅在一个素数分量为零，则用另一个分量的实际频率间距求和，仍落在同一误差内。 [Weil 的 Kloosterman 界](https://doi.org/10.1073/pnas.34.5.204)

现在令 \(E\) 为实际 \(e\) 格的长度，取 \(B_0=\lfloor M/(10E)\rfloor\)。因为 \(E\ll X^{19/50}\)、\(\sqrt M\gg X^{5/12}\)，有 \(B_0\gg\sqrt M\,N_h\log M\)。Gram 主项的对角为 \(\varphi(M)\)，非对角至多为 \(\max(\ell_1,\ell_2)\)。因此
\[
\sum_{1\le B\le B_0}|\mathcal K_\eta(1,B)|^2
=(1+o(1))B_0\varphi(M)\|\eta\|_2^2.
\tag{2}
\]
这一步已先完成实际 \(h\) 的有符号平均。结论不依赖标签相位独立。

### 对实际权重的预算后果

在每个格上取 \(V(e)=B(e)B(e+cj)\) 乘原允许条件。它非负，因此在 \(1\le B\le B_0\) 上，其 Fourier 权绝对值至少为常数乘 \(\sum V\)。同理，长度 \(H\ll M\) 的 \(D\) 格内，任意非负权 \(U(D)\) 的频率 \(1\) Fourier 权至少为常数乘 \(\sum U\)。

结合 (2) 和 \(|\mathcal K_\eta|\ll\sqrt M\|\eta\|_1\)，仅这些低频的逐项绝对预算，相对名义零频预算 \((\sum U)(\sum V)\|\eta\|_1/M\)，至少大
\[
\gg \frac{\sqrt M}{E}\frac{\|\eta\|_2^2}{\|\eta\|_1^2}
\ \ge\ \frac{\sqrt M}{E N_h}
\ \gg\ \frac{X^{11/300}}{L^4}
\]
倍。**因此这种求和次序即使先付完整的原生标签平均，也不能靠随后逐频取绝对值闭合。**

若固定全部四个真实素数角色，可改用 \(M=K_1K_2\)，同一个 CRT 证明有四个素数分量。如果 \(2K_i\) 已超过原低乘积窗口上端，则在实际窗口内 \(K_i\mid(De_i+w)/c\) 精确等价于 \((De_i+w)/c=K_i\)。这一版本保留四枚素数及各自的符号。上述下界始终针对**绝对完成预算**，不是真实有符号误差的下界。

