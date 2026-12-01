**固定 \(\Xi\) 的两块得到了一条覆盖全部素因子的四次互反约束。** 它对未知大素因子同样成立，并能区分所有 \(p\equiv5\bmod8\) 的范数素因子属于哪一块。目前没有定位到新的数值因子或合格的真实 \(D\)。

### 两块的全素因子支持

保留 \(T=3^{34884}\)，\(z=13+4i\)，以及原生两块
\[
N_1=\frac{185(T^2+1)+306T}{26^2\cdot17},
\qquad
N_2=\frac{185(T^2+1)-306T}{8^2\cdot17}.
\]
对与 \(185\) 互素的整数 \(a\)，定义
\[
\chi(a)=i^{j_5+j_{37}},\qquad
3^{j_5}\equiv a\pmod5,\qquad
6^{j_{37}}\equiv a^9\pmod{37},
\]
两个指数取模 \(4\)。这就是 \((a/z)_4\)，因为在 \(z\) 的两个素因子上，\(i\) 的像分别为 \(3\bmod5\) 和 \(6\bmod37\)。

**每个正因子** \(d_1\mid N_1,\ d_2\mid N_2\) 都满足
\[
\boxed{\quad
d_1\equiv d_2\equiv1\pmod4,\qquad
\chi(d_1)=(-1)^{(d_1-1)/4},\qquad
\chi(d_2)=1 .
\quad}
\]
量词包括素数的任意实际幂次。模 \(1480\) 的 \(288\) 个可用分裂类中，每块各允许 \(72\) 类，交集 \(36\) 类，并集 \(108\) 类。这些是必要支持类的精确计数。

证明取 \(p\mid N_j\) 及整除 \(zT\pm\bar z\) 的首要高斯素数 \(\pi\)。原生两块的素因子都分裂，且避开 \(2,3,13,17,185\)。四次互反用于 \(z,\bar z\) 时，因两者范数相同，符号相消，得到
\[
\left(\frac{\bar z/z}{\pi}\right)_4
=\frac{(\pi/\bar z)_4}{(\pi/z)_4}
=\overline{\left(\frac{\pi\bar\pi}{z}\right)_4}
=\overline{\chi(p)}.
\]
而 \(\bar z/z\) 在第一块等于 \(-T\)，在第二块等于 \(T\)。\(T=(3^{8721})^4\)，故右侧只读 \(-1\) 的四次符号或恒为 \(1\)。对实际素因子逐幂相乘即得结论。此处使用的互反律见引理 3.6。[Quartic reciprocity law](https://arxiv.org/pdf/2109.14256#page=37)

原生控制如下。

- \(1093,3557\) 都实际整除 \(N_2\)，且均为 \(5\bmod8\)、\(\chi=1\)。同一个字符读数排除它们属于第一块。
- 第一块 \(N_1\equiv3\bmod5\)。因此它必含一个奇赋值素因子，在模 \(5\) 与模 \(37\) 下**同时**为二次非剩余。
- 剥掉实际一次因子 \(P=353\cdot1093\cdot3557\) 后，\(Q=N_2/P\equiv5\bmod8\)。因此 **\(Q\) 仍含一个奇赋值的 \(p\equiv5\bmod8,\ \chi(p)=1\)** 的未知素因子。它与原来三个已知素因子不同。

另外，对 \(n=N_1,Q\) 直接计算 \(u=2^{(n-1)/2}\bmod n\)。两次都得到 \(u\ne\pm1\)，且 \(\gcd(u-1,n)=\gcd(u+1,n)=1\)。低 \(32\) 位依次为 `2199513124`、`2582923320`。独立的整数完美幂测试对两块均返回假。因此两块各至少有两个不同素因子，这次 gcd 没有提取出其中任何一个。[Euler 复验](/workspace/scratch/fano-xi-quartic/euler.cpp) · [完美幂复验](/workspace/scratch/fano-xi-quartic/no_power.cpp)

### 精确高度分划

令 \(b=3^{46189}\)、\(h=185^2\)、\(R=N(\Xi)=3^{45216}N_1N_2\)。对真实范数因子，\(U=(hD+R/D)/2\) 是整数。设
\[
V=\lfloor\sqrt{2b^4+25}\rfloor,\qquad
J=\lfloor\sqrt{V^2-hR}\rfloor.
\]
普通高度的上界**恰好**给出闭整数区间
\[
L_D=\left\lceil\frac{V-J}{h}\right\rceil
\ \le D\le\
H_D=\left\lfloor\frac{V+J}{h}\right\rfloor .
\]
这是将 \(hD^2-2VD+R\le0\) 配方后得到的。已复核区间两端通过、各自相邻的外点失败。两端模 \(2^{32}\) 分别为 `3880551174`、`2156302209`。

剥去 \(P\) 后，每个候选必须写成 \(D=u d_1d_2'\)，其中 \(u\mid P,\ d_1\mid N_1,\ d_2'\mid Q\)，且
\[
\left\lceil L_D/u\right\rceil\le d_1d_2'\le
\left\lfloor H_D/u\right\rfloor.
\]
原生整数核验给出 \(P\max(N_1,Q)<L_D\le H_D<N_1Q\)。所以两块都必须贡献未知部分，且至少一块必须贡献一个严格非平凡的真因子。以下标准库代码独立复验支持计数和高度端点：

Replay: `python3 -I -B verify.py`. Support classes do not certify a literal factor split.
