**得到一个不需要分解余块的更强互斥。** 在固定原 \(\Xi\) 的任何合格分划中，除了原有的 \(\psi\) 异号分配，**至少一个余块必须在选入侧和互补侧各含一个新字符为负的奇赋值支持**。末两行中的任意一行，还能单独排除余块互补交换，以及同一余块范数的两种不同已知因子分配。两条结论都在模 \(p\) 层成立。

### 新的真实因子支持条件

沿用 \(D=uC/E,\ C=C_1C_2,\ u\mid P\)。令 \(s_q(n)\) 为模 \(q\) 的二次非剩余位，\(s_2(n)\) 为 \((2/n)\) 的符号位。用四位联合字符
\[
J(n)=\big(
s_{73}+s_{29},\
s_3+s_{5301533},\
s_3+s_{29}+s_{5501},\
s_3+s_{53}+s_{956353}\big)(n),
\]
各位相加模 2。前一位是原来的 \(\psi\)，第三位记为 \(\rho\)。

四个已知素因子均落在 \(J\) 的核。实际余块和物理行分别给出
\[
J(C_1)=J(C_2)=(1,0,0,1),\qquad
J(D)=(1,0,1,1).
\]
这里 \(s_3(D)=0\) 来自原三进头，其余各位由真实物理行的完整根表确定。因而
\[
\boxed{J(E)=J(C/E)=(1,0,1,1).}
\]

写 \(E=e_1e_2,\ e_i\mid C_i\)。由于 \(\rho(E)=1\)，恰有一块的 \(e_i\) 满足 \(\rho(e_i)=1\)。而 \(\rho(C_i)=0\)，同一块的 \(C_i/e_i\) 也满足 \(\rho=1\)。两侧各自必须有一个奇赋值素因子 \(q\) 满足
\[
\left(\frac q3\right)\left(\frac q{29}\right)\left(\frac q{5501}\right)=-1.
\]
若该块只有一个这样的素因子，它在全块中的赋值必须为偶数，且分到两侧的赋值均为奇数。这个结论保留了同一素因子的幂可分配到两侧的情形。

一个精确反控是实际因子 \(E=C_1\)。它与 \(C/E=C_2\) 都通过旧 \(\psi\) 条件，但均失败于新的 \(\rho\) 条件。因此无论如何分配已知素因子，这个余块分划都无法通过原生行。

### 末两行分别排除两种配对

令 \(S_p\) 为行 \(p\) 允许的四个 \(D\bmod p\) 根。对 \(p=956353\) 和 \(p=5301533\) **分别**核验得到：

| 配对 | 必须命中的集合 | 实际命中 |
|---|---|---:|
| 同一个 \(E\)，两个不同的 \(u,v\) | \(v/u\bmod p\in S_p/S_p\) | \(0/120\) |
| 交换 \(E\) 与 \(C/E\)，允许任意 \(u,v\) | \(uvC\bmod p\in S_pS_p\) | \(0/136\) |

第二式来自 \(D_1=uC/E,\ D_2=vE\)，故 \(D_1D_2=uvC\)。两条互斥都无需高度条件或余块分解。

二进、三进头和 \(73,956353\) 两行还给出一个直接的 **\(u\) 解码器**。固定 \(E\) 的字符与二进分支后，四个已知素因子的选入位全部确定。换二进分支恰好翻转 \(353\) 和 \(2956614893\) 的选入位。下方代码用原高度窗口里的形式立方对照复核这两个输出，且保留它在真整除处失败的检查。


## Reproduce

Run `python3 -I -B verify.py`. It independently verifies all seven complete physical roots, no ordered ambiguity (ratio sets are symmetric) or reciprocal pairing in each of the two late rows, actual character signatures, and the formal in-height cube decoder control that fails true divisibility. The outlying support separation does not produce any actual new numerical factor or sixth row. Dependencies: #1756, #1766, #1776 and #1780.
