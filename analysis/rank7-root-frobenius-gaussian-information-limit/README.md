**得到一个字面 Frobenius 奇偶不变量，也找到了它的判别边界。** 原 \(C\) 至少有一个奇赋值素因子 \(p\)，在该素数处，原 26 次余因子的不可约因子数为奇数。但即使知道原多项式所有根上的完整 Frobenius 共轭类，也仍不能由此判定该素数在高斯环中分裂还是惯性。**原 \(C\) 仍为 UNKNOWN。**

### 字面不变量

设
\[
G(Y)=Y^{27}-Y^{20}+A,\quad F(X)=G(X^2),\quad
A=3^{540}-3^{113}+7986363,\quad t=5^{10},
\]
并记 \(B=27^{27}A^7-7^7\,20^{20}\)。直接计算判别式得到
\[
\Delta_G=-A^{19}B,\qquad \Delta_F=-4^{27}A\Delta_G^2.
\]
对字面 \(C=G(t)/(441\cdot39929)\)，精确复验是
\[
\gcd(C,2AB)=1,\qquad
\left(\frac{\Delta_G}{C}\right)=-1,\qquad
\left(\frac{\Delta_F}{C}\right)=+1.
\]

在每个 \(p\mid C\)，原根 \(t\bmod p\) 是 \(G\) 的简单根。记去掉它以后 26 次余因子的不可约因子数为 \(k_p\)。Frobenius 在该余因子上的符号为 \((-1)^{26-k_p}=(-1)^{k_p}\)。因此
\[
\sum_{p\mid C}v_p(C)k_p\equiv1\pmod2.
\]
这给出了实际 \(C\) 上一个非零加权奇偶约束。它尚未指出对应的素因子。

### 为什么完整根分解也不给出高斯符号

记 \(M,L\) 分别为 \(G,F\) 的分裂域。可以确定它们的 Galois 群：

1. \(G\) 模 \(2\) 的不可约因子次数是 \(8,19\)，模 \(5\) 是 \(10,17\)，故 \(G\) 不可约。模 \(2\) 的 Frobenius 有型 \((8)(19)\)，八次幂给出 \(19\)-循环。传递群若有非平凡块，其块大小只能是 \(3\) 或 \(9\)，无法容纳这个 \(19\)-循环。因此它是原始群。由 Jordan 定理及 \((8)(19)\) 的奇符号，\(\operatorname{Gal}(M/\mathbb Q)=S_{27}\)。 [Jones 对原始群含循环定理的证明](https://doi.org/10.1017/S000497271300049X)
2. 在 \(3\) 处恰有 20 个根 \(\beta_j\) 的赋值为 \(1/20\)，其余七个为零。取 \(\lambda^{20}=3\)，则 \(G(\lambda Z)/3\) 的约化为 \(-Z^{20}+A/3\)，可分。故这 20 个根在加入 \(\lambda\) 及非分歧扩张后全部提升，另外七根只需非分歧扩张。于是 \(M\) 在该处的分歧指数恰为 20。若 \(\prod_j\beta_j^{\epsilon_j}\) 在 \(M\) 中为平方，比较 \(S_{27}\) 共轭的这些赋值可知，每个 20 元子集上的 \(\epsilon_j\) 和都为偶数。交换子集中的一项即得所有 \(\epsilon_j\) 相同。它们不能全为一，因为 \(\prod_j\beta_j=-A\)，而 \(A\equiv1\pmod8\)，\(M\) 在 \(2\) 非分歧，不含 \(\sqrt{-A}\)。
3. 所以 \(\operatorname{Gal}(L/\mathbb Q)=C_2^{27}\rtimes S_{27}\)。它的三个二次子域的平方类为 \(-A,-AB,B\)，来自换号总奇偶与置换符号。由 \(v_3(A)=1\)、\(B\equiv2\pmod3\)、\(B\equiv3\pmod8\)，三者都不是 \(-1\) 的平方类。它们也都是奇数的平方类，故
   \[
   L\cap\mathbb Q(\zeta_8)=\mathbb Q.
   \]

**信息界限由此可以精确表述。** 固定任意一个 \(L\) 的 Frobenius 共轭类，仍有无穷多个同类素数分别落在 \(1\bmod8\) 和 \(7\bmod8\)。例如，取实测 \(p=19\) 的共轭类和恒等类各一次。选两素数都为 \(1\bmod8\)，或都为 \(7\bmod8\)，可以得到两个平方自由半素数，具有同样的完整根 Frobenius 记录、同样的模 \(8\) 剩余，以及同样的聚合判别式符号 \((-1,+1)\)。前者是两平方和，后者不是。两种记录都可标记一个 \(F\) 的简单根，因为 \(19\) 的类和恒等类都有不动根。这个结论限定于来自 \(L\) 的 Frobenius 信息，并不声称这些辅助素数整除字面 \(C\)。 [切博塔廖夫定理原文](https://doi.org/10.1007/BF01206606)

### 精确复验

See `verify.py` (independent standard-library replay) or `verify.gp`.

复验输出 `[-1, 1, -1]`。本轮没有得到原 \(C\) 的非平凡因子、奇赋值惯性素数或整数两平方坐标。新的界限说明，继续增加仅来自这两个根域的 Frobenius 记录，仍缺少决定高斯分裂的独立字符。

Root independently certified each required squarefree factor-degree profile and exact arithmetic signs with modular polynomial gcd, not the PARI runtime. The synthetic Frobenius records separate available information; neither auxiliary semiprime is the literal C.
