# Exact Gaussian recovery from a literal rank-7 thin-band hit

**原窄带方程可以直接接到两个高斯理想块。** 任何精确命中的 \(k,b\) 都能用一次高斯 gcd 恢复原 \(C\) 的整数两平方坐标，无需展开实二次基本单位或另求 \(C\) 的模根。对字面原数，还能排除整个已知素集支路，并证明奇 \(k\) 支必须引入一个不整除 \(C\) 的新素数。没有找到命中或奇赋值惯性因子，**\(C\) 仍为 UNKNOWN**。

### 窄带命中后的无分解恢复

沿用原数 \(u=2370,\ M=C-u^2\) 和正范数方程
\[
b^2=Mk^2+\sigma4uk-4,\quad k>0,\quad b\equiv k\bmod2,
\qquad \sigma\in\{\pm1\}.
\]
若 \(k\) 为偶数，比较 \(b^2+4=k(Mk+\sigma4u)\) 的 2 进赋值，得 \(v_2(k)=1\) 且 \(4\mid b\)。所以取 \(\lambda=1\) 或 \(2\)，分别对应奇、偶 \(k\)，并写
\[
n=k/\lambda,\qquad c=2/\lambda,\qquad B=b/\lambda,\qquad
d=Mn+\sigma2cu .
\]
此时 \(n,d\) 为奇数，而且
\[
B^2+c^2=nd,\qquad w=\sigma c+iB.
\]

\(w\) 与 \(\bar w\) 在高斯整数环中互素，因为其公因子只能在 2 上，而范数为奇数。因此 \(n,d\) 的所有素因子都为 \(1\bmod4\)。取
\[
G=\gcd_{\mathbb Z[i]}(n,w),\qquad H=w/G .
\]
逐素幂比较可得 \(N(G)=n,\ N(H)=d\)，包括 \(n,d\) 有共同素因子的情况。现在令 \(A=uH+M\bar G\)。由 \(\Re(GH)=\sigma c\)，
\[
N(A)=u^2d+M^2n+2uM\sigma c=Cd.
\]
又因 \(\gcd(M,d)=1\) 且 \(\bar G,H\) 互素，得 \(\gcd(A,H)=1\)。于是 \(A\bar A=C H\bar H\) 强制 \(\bar H\mid A\)，故 **\(A/\bar H\) 就是范数为原 \(C\) 的高斯整数**。

### 字面原数上的整族限制

由于 \(u=2\cdot3\cdot5\cdot79\)，而 \(n,d\) 的素因子都分裂在高斯整数环，\(\gcd(n,d)\) 只能是 1 或 5。用已认证素数 \(M\) 计算四次特征，令 \(i_0=2^{(M-1)/4}\bmod M\)，则
\[
\left(5^{(M-1)/4},4740^{(M-1)/4},(-4740)^{(M-1)/4},
9480^{(M-1)/4},(-9480)^{(M-1)/4}\right)
\equiv(1,1,-1,i_0,-i_0)\pmod M .
\]

- **奇 \(k\) 支。** \(c=2\)，故 \(d\) 模 \(M\) 必为二次非剩余。于是某个 \(p\equiv1\bmod4\) 以奇次幂整除 \(d\)，且 \((p/M)=-1\)。该素数不整除 \(C\)：若 \(p\mid C\)，则 \(M\equiv-u^2\bmod p\)，由二次互反反而有 \((p/M)=1\)。它也不整除 \(n\)，因为公因子只能是 5，而 5 的特征为 1。
- **两支都排除 \(\operatorname{supp}(nd)\subseteq\{5,M\}\)。** 在上述支撑假设下，\(d\) 只能是 5 的幂，因为 \(M\nmid d\)。奇支已被特征排除。偶支中，比较 5 进赋值可知只能有 \(n=5M^t,\ d=5^a\)，否则 \(d\) 只能为 1 或 5，与 \(d\ge M-9480\) 冲突。于是 \(5^{a-1}=M^{t+1}\pm948\)。模 3 要求 \(a-1\) 与 \(t+1\) 同奇偶，模 8 要求异奇偶，矛盾。

更一般地，若**事先**限制 \(n,d\) 的全部素因子属于任意固定有限集，就可把 \(d-Mn=\sigma2cu\) 除以右侧常数，得到有效有限的二元 \(S\)-单位方程。这给出了一个严格可判的受限参数类。原数目前没有把这两个块限制在某个有限素集内的证据。继续加宽 8192 位窗口也不会补上这个缺口。


`python3 -I -S -B verify.py` checks independent odd and even controls and the literal quartic classes. The target C remains UNKNOWN.
