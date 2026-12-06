# Prove a superpolynomial CRT core after every near-activation digit peel

**近激活顶位剥除后，原完整面板的核心仍有超多项式数量的 CRT 状态。** 对所有充分大的 \(Y\)、所有允许的近激活顶位选择、所有目标历史，剩余核心的两轴周期积 \(L_C\) 满足
\[
\boxed{\quad
\log L_C\ge
\left(\frac1{2\log 2}-o(1)\right)\log Y\,\log\log Y .
\quad}
\]
因此，即使能保证核心留下任意固定多项式数量的活格，仅凭逐格质量也达不到上一轮的 \(Y^{-\beta}\) 进入门槛。这是对该证书路线的确定性障碍，与选择了哪些目标余数无关。

### 所有近激活剥除都必须留下的行

沿用种子 `566731091`、相位 \((0,5)\) 和父纤维 \(u=315i,\ v=5j\)。令 \(x=\lfloor\sqrt{(Y-1)/2}\rfloor\)。每个 \(7\le p\le x\) 的惯性素数行，除去五个种子行，已经激活，因为原激活点至多 \(p^2\)。这些行也不会被本轮允许的任何顶位剥除删除。确实，允许的顶位满足 \(Y/2<\ell^{e+1}\le Y\)，故 \(\ell^e>\sqrt{Y/2}\)；而 \(p-1<\ell^e\)，两轴的有效阶都不可能含该位。

对 \(g=3^{630},5^{90}\)，令 \(L_g(x)\) 为这批必留行的实际阶 \(\operatorname{ord}_p(g)\) 的最小公倍数。下面的阶计数分别适用于两轴。

1. 若 \(x/2<p\le x\) 且 \(\operatorname{ord}_p(g)\le d\)，则 \(p\mid\prod_{j\le d}(g^j-1)\)。该积的对数是 \(O_g(d^2)\)，所以这样的素数至多 \(O_g(d^2/\log x)\)。
2. 固定足够小的 \(c_g>0\)，取 \(d=c_g\sqrt x\)。由模 \(4\) 的素数定理，仍有 \(\gg x/\log x\) 个必留行的阶大于 \(d\)。若某个阶等于 \(a>d\)，则 \(p\equiv1\bmod a\)，至多有 \(O(x/d)\) 个这样的 \(p\)。因此
   \[
   \tau(L_g(x))\gg_g\frac{\sqrt x}{\log x}.
   \]
   [Ramaré–Rumely 的固定模素数定理估计](https://doi.org/10.1090/S0025-5718-96-00669-2)
3. 使用 \(\log\tau(n)\le(\log 2+o(1))\log n/\log\log n\)。这个上界可直接按素因子是否超过 \(z=\log n/(\log\log n)^2\) 分组。小素因子的总贡献为 \(O(z)\)，大素因子用 \(e+1\le2^e\)，总贡献至多 \((\log 2)\log n/\log z\)。结合上一条，
   \[
   \log L_g(x)\ge
   \left(\frac1{2\log 2}-o(1)\right)\log x\,\log\log x.
   \]

剩余核心的每轴周期都必须是对应 \(L_g(x)\) 的倍数。将两轴相加并代入 \(x\sim\sqrt{Y/2}\)，即得所述下界。即使按**整个保留读数向量**合并等价格点，仍至少有 \(\max_g L_g(x)\) 个不同向量。固定一条轴时，另一轴的两个地址读数向量相同，当且仅当其差被该轴的全部实际阶整除。

### 对进入证书的具体影响

设剥除质量因子为 \(P_Y\le1\)。如果证书只保证有 \(K_Y\) 个完整核心格存活，则由上一轮剥除不等式得到的归一化下界为
\[
\frac{P_Y K_Y}{s_0\Delta_YL_C}.
\]
这里 \(\Delta_Y\asymp(\log Y)^{-1/2}\)。若 \(K_Y\le Y^C\)，即使令 \(P_Y=1\)，这个证书值也比任何固定负幂 \(Y^{-\beta}\) 小。若要用该证书进入此前的门，必须认证
\[
K_Y\ge s_0\Delta_Y Y^{-\beta}L_C/P_Y.
\]
因此下一步要控制成批活格的**质量**，或者使用比全读数向量更粗、且有误差证明的压缩。上述下界没有限制这种质量证书，也没有给出零路径或实际整数 Boolean 下尾结论。

### 原生复验

在 \(Y=10^8\)，仅取不可剥除的 \(p\le7071\) 子面板，便有 \(455\) 行。其两轴周期积已有 \(3268\) 位二进制。以下代码只计算必留行，不枚举目标和核心状态。



Replay: `python3 -I -S -B verify.py`. This is an explicit raw-state or exact-read-vector obstruction; it does not preclude weighted compression.
