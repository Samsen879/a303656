**原生 \(\rho=-1\) 支持有了实际因子下界和一个可直接查询的阶索引。** 两块真实余因子的定向 gcd 均排除了 \(q\le 67{,}108{,}864\) 的 \(\rho=-1\) 素因子。阶索引精确重构了四个已知真因子，剥除它们后，已知阶的联合查询仍为 \(1\)。没有取得新数值因子。

### 真支持的大小与阶

令 \(D_\rho=3\cdot29\cdot5501=478587\)。原生余块的素因子均为 \(1\bmod4\)，故二次互反给出
\[
\rho(q)=\left(\frac{D_\rho}{q}\right).
\]
固定上界 \(2^{26}\) 后，因子基先按 \(\rho(q)=-1\) 和各块的四次字符约束预筛，再与字面 \(C_1,C_2\) 做分批乘积 gcd。两块分别测试 **247,188** 和 **247,010** 个支持素数，均无命中。

因此，若真实 \(e=1\) 分划存在，前轮所需的选入侧 \(\rho=-1\) 奇赋值素因子必满足
\[
2^{26}<q\le\lfloor H/C_i\rfloor .
\]
两个上界分别为 **35860 位、35856 位**。选入商中 \(\rho=-1\) 素因子的总赋值数，按重数计，必为 \(1,3,\ldots,1379\) 之一。这个数值范围是必要条件。

设 \(s=v_2(q-1)\)。对于 \(\rho(q)=-1\)，有 \(v_2(\operatorname{ord}_q(D_\rho))=s\)。令 \(L\) 为不超过 \(511\) 的正奇数的最小公倍数。实际余块上，对每个 \(2\le s\le16\) 均核验
\[
\gcd\!\left(C_i,D_\rho^{\,2^{s-1}L}+1\right)=1 .
\]
因此在这些 \(s\) 支路，\(\operatorname{ord}_q(D_\rho)\) 的奇部不整除 \(L\)，特别是大于 \(511\)。另记 \(a=v_2(\operatorname{ord}_q(3))\)。若 \((q/29)(q/5501)=+1\)，则 \(a=s\)；若该乘积为 \(-1\)，则 \(a<s\)。两支路都有 \(v_2(\operatorname{ord}_q(T))=\max(a-2,0)\)。

### 字面阶索引

给定阶 \(j\)，可在模实际余块的高斯环中计算 \((13+4i)^j\)。取坐标 \(B_j\) 如下：

- 第一块且 \(j\) 为奇数，取实部。
- 其余情形，取虚部。

对两个原块或各自剥离后的余块 \(Q\)，都有**包含素数幂深度的精确等式**
\[
\gcd(Q,B_j)=\gcd(Q,T^j-1).
\]
原因是每个 \(q^a\mid Q\) 只在一个高斯取向出现，在该取向上 \(\bar z/z=-T\) 或 \(T\)，其中 \(z=13+4i\)。因此对应坐标模 \(q^a\) 消失当且仅当 \(T^j\equiv1\bmod q^a\)。这还给出一个整数大小门：若 \(j=\operatorname{ord}_{q^a}(T)\)，则 \(q^{2a}<185^j\)，因为 \(z^j\) 的两个坐标都非零。

从 \(j\) 的 gcd 中剥去所有 \(j/\ell\) 的素支持，\(\ell\) 遍历 \(j\) 的不同素因子，再补回实际赋值，即得 **\(\operatorname{ord}_q(T)=j\) 的完整真因子包**。原生控制依次恢复 \(1093,353,3557,2956614893\)。其阶的公倍数为 `750980182568`，两个剩余块在这一联合索引上的 gcd 都是 \(1\)。这给出了确定性子问题的输入与输出，仍缺一个能在剩余块上命中的真实索引。


## Reproduce

Run `python3 -I -B verify.py --order` for the complete 2^26 rho/genus-targeted factor base, exact four native factors and joint index, and both 15-level higher order ladders. The restoration after stripping proper indices refers to primes of exact order modulo the prime, with their full valuation in Q; the unreduced coordinate gcd itself tracks the precise prime-power order. No new numerical factor or sixth row. Depends on #1752, #1756, #1784, #1804.
