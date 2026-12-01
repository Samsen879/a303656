**固定原 \(\Xi\) 的任何合格真实分划，都必须把两块未分解余因子的异号二次字符分到相反侧。** 这排除了整类因子分配，并证明互补范数 \(E\) 和选入余范数 \(C/E\) 都不是平方。七个原生行还排除了 \(E\) 为五次幂，以及若干更高幂型。

### 两个原生行强制相反分配

沿用 \(C=C_1C_2\)，其中 \(C_1=N_1/2956614893,\ C_2=N_2/(353\cdot1093\cdot3557)\)，以及 \(D=uC/E,\ u\mid P\)。定义
\[
\psi(n)=\left(\frac n{73}\right)\left(\frac n{29}\right).
\]
由 \(U=(185^2D+R/D)/2\) 消去 \(U\)，每个物理行的命中标签给出一个关于 \(D\) 的四次方程。直接核验了四个不同的根，因而以下列表完整：

| 物理行 | 允许的 \(D\bmod p\) | 二次字符 |
|---|---|---|
| \(73\) | \(23,35,38,50\) | 全为 \(+1\) |
| \(29\) | \(2,14,15,27\) | 全为 \(-1\) |

四个已知素因子各自的 \(\psi\) 都是 \(+1\)。两个实际余块的字符对为
\[
\begin{array}{c|rr}
 &(\cdot/73)&(\cdot/29)\\\hline
 C_1&-1&+1\\
 C_2&+1&-1
\end{array}
\]
于是 \(\psi(u)=\psi(C)=1\)，而 \(\psi(D)=-1\)，故
\[
\boxed{\psi(E)=\psi(C/E)=-1.}
\]

具体地，写 \(E=e_1e_2,\ e_i\mid C_i\)。恰有一个 \(\psi(e_i)=-1\)。另一块的商 \(C_j/e_j\) 又有 \(\psi=-1\)。因此每个合格分划都要求**两个来自不同余块的未知素因子，在相反侧贡献奇赋值**，且这两个素因子各自的 \(\psi\) 都为 \(-1\)。这是对真实因子支持的限制。它也排除了上一轮规范互补高斯因子是单位乘以高斯平方的情形。

### 幂型分类及原生高度反控

对 \(E=t^k\)，在每个物理行 \(p\) 上，只保留能以同一个 \(u\mid P\) 满足
\[
\left(uC/D\right)^{(p-1)/\gcd(k,p-1)}\equiv1\pmod p
\]
的 \(D\) 根。设 \(M=\operatorname{lcm}_{p}(p-1)=28072204767911304000\)。在 \(M\) 的 **43,008** 个因子中，七行交集只留下以下 **18** 个 \(\gcd(k,M)\)：
```text
1  3  7  9  11  13  17  19  57  77  79  119  133  187  209  237  711  1309
```
所以所有偶数次幂、五次幂和例如 \(21,33,39\) 次幂都被整类排除。若 \(k\) 与七个行素数均互素，这也是七个独立 \(p^2\) 行的精确局部分类。每个模 \(p\) 的允许根都核验有合法物理提升，而单位的 \(k\) 次幂映射在主单位上可逆。

两个反控都使用**原生精确高度不等式**：

- 一个 **74688 位的立方 \(E\)**，取 \(u=1\)，通过两个头、全部七个 \(p^2\) 行和六个惯性筛，但 \(C\bmod E\) 的低 32 位为 `1391272931`。它确定地失败在真整除。
- 一个 **74699 位的平方 \(E\)**，取 \(u=3557\)，通过两个头和完整 \(73^2\) 行，在 \(29\) 行失败。这直接检验了两行联合阻碍。


## Reproduce

Run `python3 -I -B verify.py`. The checker independently verifies four complete roots for each physical row (one required hit has degree four), local lifts, all 43,008 power profiles, two exact-height controls, and the previous actual Gaussian reconstruction. The cube control passes all local screens but fails actual divisibility; the square control fails the independent 29 row. Conditional character support is not a numerical factor. The five genuine original rows remain the record. Dependencies: #1752, #1756, #1766 and #1776.
