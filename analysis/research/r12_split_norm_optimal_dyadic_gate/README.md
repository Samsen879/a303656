# Optimal full dyadic gate for the split-rectangle true-indicator upper bound

**完整的二进奇数部分门严格降低了分裂素数矩形的上界主项。** 对固定 \(h>0\)，它把恢复惯性平方层后的主系数乘以
\[
C_2(h)=
\begin{cases}
\tfrac12,&h\text{ 为奇数},\\[2pt]
1-\dfrac{3}{2^{v_2(h)+1}},&h\text{ 为偶数}.
\end{cases}
\]
原生位移 \(6\) 和 \(12\) 的保留比例分别为 \(1/4\) 和 \(5/8\)。两者都比仅检查 \(n\bmod8\) 更强。

## 定理

取 \(D=X^\alpha,\ E=X^\beta,\ K=X/E,\ R=X^\gamma\)，其中
\[
0<1-\beta<\alpha,\qquad 0<\gamma<\alpha,\qquad
\alpha+2\gamma+2\delta<\beta/2,\qquad 0<2\delta<1-\beta .
\]
在实际矩形
\[
\mathcal R_h^+
=\{(d,e,n):D<d\le2D,\ E<e\le2E,\ d,e\text{ 为 }1\bmod4\text{ 素数},
\ X<n\le2X,\ d\mid n,\ e\mid n+h\}
\]
上，令 \(b\) 为真两平方指示，\(M_b=\sum b(n+h)\)，\(M_{bb}=\sum b(n)b(n+h)\)。令 \(W_R\) 为对所有惯性素数 \(p\equiv3\bmod4\) 取的标准最优单根 Selberg 平方，\(V(R)\) 为其归一化分母。定义
\[
 g(n)=\mathbf1_{\{n/2^{v_2(n)}\equiv1\bmod4\}},\qquad
 M_{*,g}
 =\sum_{\mathcal R_h^+} b(n+h)g(n)
      \sum_{\substack{m\le X^\delta,\ m^2\mid n\\p\mid m\Rightarrow p\equiv3(4)}}
            W_R(n/m^2).
\]
则
\[
\boxed{\displaystyle
 \lim_{X\to\infty}\frac{V(R)M_{*,g}}{M_b}
   =C_2(h)\prod_{p\equiv3(4)}\sum_{j=0}^{v_p(h)}p^{-j},\qquad
 \limsup_{X\to\infty}\frac{V(R)M_{bb}}{M_b}
   \le C_2(h)\prod_{p\equiv3(4)}\sum_{j=0}^{v_p(h)}p^{-j}.}
\tag{1}
\]

| 原生位移 | 只用模 \(4\) | 只用模 \(8\) | 完整门 \(C_2(h)\) | 完整上界主系数 |
|---|---:|---:|---:|---:|
| \(6=(27+5)-(1+25)\) | \(1/2\) | \(3/8\) | \(1/4\) | \(1/3\) |
| \(12=(9+5)-(1+1)\) | \(1\) | \(3/4\) | \(5/8\) | \(5/6\) |

表中前三个系数是相对于无二进门的同一平方层上界。两个位移的惯性因子都为 \(4/3\)。

## 证明

**整数上界。** 若 \(b(n)=1\)，则 \(g(n)=1\)，并且 \(n\) 有唯一规范分解 \(m^2j\)，其中 \(m\) 由惯性素数组成，\(j\) 没有惯性素因子。因此 \(W_R(j)=1\)。规范 \(m>X^\delta\) 的真实贡献为 \(O(X^{1-\delta})\)，因为每个 \(n\) 在两个素数区间内各有 \(O(1)\) 个可能除数。故 \(M_{bb}\le M_{*,g}+O(X^{1-\delta})\)。乘除奇平方不改变 \(g\)。 [两平方判据](https://arxiv.org/abs/2111.12662)

**固定二进精度的实际换元。** 对 \(J\ge2\)，定义模 \(2^J\) 的上下门 \(g_J^\pm\)。当 \(v_2(n)\le J-2\) 时两者都等于 \(g(n)\)；在 \(2^{J-1}\mid n\) 的未决类上，上门取 \(1\)，下门取 \(0\)。于是 \(g_J^-\le g\le g_J^+\)。上门在 \(J=2,3\) 时分别就是模 \(4\) 和模 \(8\) 的平方和剩余类门。

换元 \(n+h=ek\) 后，\(b(ek)=b(k)\)，真实端点始终为
\[
 I_t=\big((X+h)/t,\ (2X+h)/t\big],\qquad E<t\le2E.
\]
展开 \(W_R(j)=\sum_{r\mid j}\rho(r)\)，其中 \(r\le R^2\) 平方自由，\(|\rho(r)|\le3^{\omega(r)}\)。对于 \(m^2r\mid ek-h\)，素数模数的奇部为 \(dq\)，\(q=m^2r/(m^2r,k)\)。固定 \(k,q\) 后，\(p\mid q\) 的指数唯一决定；其余 \(p\mid k\) 处的可能指数在 \(0\) 与 \(v_p(k)\) 之间。由于 \(v_p(m^2r)\) 的奇偶性唯一分解出 \(m,r\)，模数的系数总量至多 \(3^{\omega(q)}\tau(k)^2\)。二进门只把模数扩大到 \(2^Jdq\)，对固定 \(J\) 至多增加 \(2^{J-2}\) 个单位类。由 Bombieri–Vinogradov 和 Cauchy，任意固定 \(A\) 下，合并的最大端点误差为 \(O_{A,J}(X/\log^A X)\)。这里使用 \(2^JDX^{2\delta}R^2<E^{1/2-\varepsilon}\)，以及 \(\sum_{k\le4K}\tau(k)^2\ll K(\log K)^3\)。 [Bombieri，On the large sieve](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0025579300005313)

在主项中，CRT 将 \(e\bmod2^J\) 的单位平均与奇素数平均分开。对真 \(b(k)=1\)，其奇数部分恒为 \(1\bmod4\)。因此在给定 \(v_2(k)=v\) 后，\(ek\bmod2^J\) 在奇数部分为 \(1\bmod4\) 的相应剩余类上均匀。没有使用增长模数下的两平方等差数列渐近。

**通过真实商计数取得联合分布。** 将 \(k=\ell^2j\)，其中 \(\ell\) 由惯性素数组成，\(f(j)=1\) 表示余商没有惯性素因子。对固定的有限惯性素数集，\(v_p(k)\) 由 \(\ell\) 决定。另一方面，\(f(2j)=f(j)\)。所以在每个 \(I_t/\ell^2\) 中，\(v_2(j)=v\) 的计数是两个真实区间计数之差，缩放分别为 \(2^{-v}\) 和 \(2^{-v-1}\)。半维计数及收敛的 \(\sum_\ell\ell^{-2}\) 给出
\[
 \Pr(v_2(k)=v)=2^{-v-1},\qquad
 \Pr(v_p(k)=2a)=(1-p^{-2})p^{-2a},
\]
并给出这些固定坐标的联合乘积极限。未决的高二进赋值可以合并为一个事件。所有计数在 \(I_t\subset[K/2,4K]\) 上一致，且 \(|I_t|=X/t\ge K/2\)。 [半维计数所用的 Selberg–Delange 定理](https://link.springer.com/article/10.1007/s11139-018-0119-3)

恢复第一轴平方层时，奇素数部分仍可支配求和。具体地，归一化单位平均 \(G_{m,h}(k)\) 满足
\[
 0\le G_{m,h}(k)\ll_h C^{\omega(m)}
   \frac{(m^2,k)}{m^2}\!
   \prod_{\substack{p\equiv3(4)\\p\mid k}}(1+3/(p-1)).
\]
这是把 \(V(R)W_R\) 展成 \(H_p=1-p\mathbf1_{p\mid n}\) 的乘积后，用系数界 \(3^{\omega(q)}\prod_{p\mid q}(p-1)^{-1}\) 所得。对真 \(b(k)\)，要求 \(q\mid k\) 等价于要求 \(q\) 的每个惯性指数向上补偶后所得的 \(q^+\mid k\)。由 \(q^+\le m^2\le X^{2\delta}\) 和规范平方分解，上式在真 \(b(k)\) 下的和至多
\[
 \ll_h \frac K{\sqrt{\log K}}\,
        \frac{C_1^{\omega(m)}\tau(m^2)}{m^2}.
\]
故可先固定 \(m\) 和有限素数前缀，再恢复全尾。固定 \(p\) 上，若 \(a=v_p(m)\)，最优系数的极限将单位平均变成
\(\frac p{p-1}\Pr(v_p(ek-h)=2a)\)。对 \(a\ge0\) 求和并用第二轴的条件偶赋值分布，得到 \(\sum_{j=0}^{v_p(h)}p^{-j}\)。二进上下门均在 \([0,1]\) 内，上述奇部尾界原样适用。

**计算二进系数。** 令 \(S=\bigcup_{v\ge0}2^v(1+4\mathbb Z_2)\)，其 Haar 质量为 \(1/2\)。上面的真实商计数表明，固定 \(J\) 的二进因子为 \(\mathbb E[g_J^\pm(Z-h)\mid Z\in S]\)，其中 \(Z\) 为 \(\mathbb Z_2\) 的 Haar 元素。上下两因子的差至多 \(2^{2-J}\)，因为它们只在 \(2^{J-1}\mid Z-h\) 时不同。先让 \(X\to\infty\)，再让 \(J\to\infty\)，得到 \(C_2(h)=2\mu(S\cap(h+S))\)。

若 \(h\) 为奇数，\(Z,Z-h\) 必一奇一偶。两个方向各贡献 \(1/8\) 的无条件质量。若 \(v_2(h)=1\)，奇数分支不相容，偶数分支除以 \(2\)，质量为 \(1/8\)。若 \(v_2(h)\ge2\)，奇数分支贡献 \(1/4\)，偶数分支除以 \(2\) 后递推。因此得到所述公式。对本例 \(h=6,12\)，两者的奇数部分均为 \(3\bmod4\)。一旦 \(J\ge v_2(h)+3\)，未决类不可能命中真第二轴，所以分别在模 \(16,32\) 已得到完整因子。最后 \(M_b\asymp X/(\log X)^{5/2}\)，大平方尾在 (1) 的尺度上消失。

**局部最优范围。** 在所有只读 \(n\bmod2^J\)、并在每个整数两平方上取值至少 \(1\) 的非负门中，\(g_J^+\) 逐点最小。每个已决定的允许类都可表示为两平方：奇数部分若为 \(1\bmod8\)，它是模 \(2^J\) 的平方；若为 \(5\bmod8\)，则是平方加 \(4\)。再用两平方乘法恒等式乘 \(2^{v_2(n)}\)。两个未决类 \(0,2^{J-1}\) 也各有两平方代表。因而继续提高二进精度只能逼近完整奇数部分门；仅靠同类局部门无法再降低其系数。


Run `python replay.py` for the exact native CRT replays and 64 independent dyadic finite-precision checks. This gives the exact best local gate within the stated nonnegative 2-adic architecture, not the unrestricted two-square pair constant.
