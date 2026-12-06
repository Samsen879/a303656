固定原 \(\Xi\) 的两个真实余块有了一个本原因子筛。**对任一余块的任意素因子 \(p\)，若 \(k=\operatorname{ord}_p((13-4i)/(13+4i))\)，则 \(\varphi(k)>1024\)。** 取 \(i\) 的另一个平方根会把比值取逆，\(k\) 保持相同。这个界也覆盖所需的 \(\rho=-1\) 支撑。没有发现新的数值因子，原指数下仍只有五条已证完整 Fano 行，第六行和固定 \(\Xi\) 的真实分划仍未知。

### 证明

令 \(z=13+4i\)、\(T=3^{34884}\)，并保留字面余块
\[
 C_+=\frac{185(T^2+1)+306T}{26^2\cdot17\cdot2956614893},\qquad
 C_-=\frac{185(T^2+1)-306T}{8^2\cdot17\cdot353\cdot1093\cdot3557}.
\]
写 \(\gamma=\bar z/z\)。分子在高斯环中分解为 \(185(T+\sigma\gamma)(T+\sigma\gamma^{-1})\)，其中 \(\sigma=\pm1\)。脚本检验余块与 \(2\cdot3\cdot5\cdot13\cdot17\cdot37\) 互素。若素因子 \(p\equiv3\bmod4\)，有限域共轭固定 \(T\) 并把 \(\gamma\) 取逆，因而 \(\gamma=\pm1\)。这要求 \(p\mid104\cdot153\)，与已检验的互素性矛盾。因此所有支撑素数都分裂，且 \(k>1\)。

设 \(j=\operatorname{ord}_p(T)\)、\(a=\operatorname{ord}_p(3^4)\)。在 \(C_-\) 中 \(j=k\)。在 \(C_+\) 中，当 \(k\) 为奇数、恰被 \(2\) 整除、被 \(4\) 整除时，\(j\) 分别为 \(2k,k/2,k\)。由 \(T=(3^4)^{8721}\)，全部可能的 \(a\) 恰由
\[
 a=jd,\qquad d\mid8721,\qquad \gcd(jd,8721)=d
\]
给出。复验器用原余块重算原有的 110 个幂同余 gcd。每个 gcd 都为 1，所以 \(a/\gcd(a,2)\) 不得整除其中任何一个时钟。间隔集合保持原样。

对幸存的 \(k\)，直接计算整数
\[
 \Phi_k(z,\bar z)=
 \prod_{d\mid k}\bigl(\operatorname{Im}(z^d)\bigr)^{\mu(k/d)}.
\]
这是齐次分圆多项式的值，因为 \(k>1\) 时 \(2i\) 的指数总和为零。各虚部非零，因为 \(\gamma\) 在 \(2+i\) 处有非零高斯估值，故不是单位根。若 \(p\) 的本原阶为 \(k\)，则 \(p\mid\Phi_k(z,\bar z)\)，而每个真因子 \(d\mid k\) 对应项都是 \(p\)-单位。由此还有一个可复用的任意深度接口。在选定分裂取向下，
\[
 t_0=v_p(\Phi_k(z,\bar z))=v_p(\gamma^k-1),\qquad
 \operatorname{ord}_{p^e}(\gamma)=k\,p^{\max(0,e-t_0)} .
\]
后一式由奇素数 LTE 得到。批量取得 gcd 后，可以用同一个本原项区分基阶和后续升阶。

完全性只需一个小索引界。逐素数幂比较可得 \(\varphi(k)^2/k\ge1/2\)，因此 \(\varphi(k)\le1024\) 时 \(k\le2\cdot1024^2\)。最小八个素数的积已超过该值，而 \(k/\varphi(k)\) 在取最小的不同素因子时最大。所以
\[
 k\le\left\lfloor1024\prod_{p\in\{2,3,5,7,11,13,17\}}\frac p{p-1}\right\rfloor=5672.
\]
这个范围内共有 2,002 个度数合格索引。旧时钟为每块留下 1,999 个。两块的全部本原 gcd 都等于 1，所求分圆值最大仅 3,862 位。剥离前的真实对照在 \(k=7,88,889\) 分别精确命中 \(1093,353,3557\)。另一个真实对照 \(2956614893\) 的 \(\varphi(k)=575352000\)，远在本次度数范围之外。

### \(\rho\) 与 genus 实际给出的限制

由 \(4a\mid p-1\)，若 \(3\cdot29\cdot5501\mid a\)，则 \(\rho(p)=+1\)。特别地，\(3\cdot29\cdot5501\mid k\) 的整个索引族都不能提供 \(\rho=-1\) 因子。若进一步要求 \(p\equiv5\bmod8\)，则 \(a\) 必为奇数，所以 \(C_+\) 只容许 \(k\equiv2\bmod4\)，\(C_-\) 只容许奇 \(k\)。继承的 quartic genus 在 \(C_+\) 的这个分支还给出 \(185\nmid k\)。否则 \(p\equiv1\bmod185\)，genus 字符会取 \(+1\)，与该分支要求的 \(-1\) 矛盾。

在本次度数范围内，联合字符条件把 **同时要求 \(\rho=-1,\ p\equiv5\bmod8\)** 的索引分别压到 **659、664**。一般的 \(\rho=-1\) 菜单仍各有 1,999 项。脚本显式检查这两个一般菜单与只用时钟的菜单完全相同，因此主排除无需把 genus 当作额外假设。两余块各自模 \(8\) 为 \(5\)，故各有一个 \(5\bmod8\) 素因子以奇次出现。该事实本身无法确定这些素因子的 \(\rho\)。


## Reproduce

Run `python3 -I -B verify.py`. All 110 literal orders on both blocks, 2002 totient-qualified indices and the necessary analytic indexing identities are covered with exact controls for known factors. The main no-prime result is independent of extra rho restrictions. No numerical factor or sixth row. Dependencies: #1752, #1756, #1811, #1815.
