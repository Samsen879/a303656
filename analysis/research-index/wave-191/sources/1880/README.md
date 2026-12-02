# Build coprime H91 denominator blocks from step divisors and reach 850000

A factorization-free strong-divisibility rank decomposition constructs coprime denominator blocks for step divisors j|S even when j∤E. Root exact certificate covers 1,068 active primes through 850000, requiring a split prime above 850000 for any genuine frozen positive. 9/47/e73 retained; no tenth positive. Independent proof queued.

把分母的指数条件从 \(j\mid\gcd(E,S)\) 放宽到 **\(j\mid S\)**，得到了一批可无分解构造的互素分母。取 \(j\le256\) 且 \(j\nmid E\)，恰有 **165 个非平凡分母**。用这批分母重放，若冻结 \(W=hr^2\) 是两平方数，则 **\(h\) 必含一个严格大于 850000 的分裂素因子**。

旧 3251 列族在 815501 首次不相容。加入 165 列后，覆盖截至 850000 的全部 1068 个实际活跃素数，最后一个是 849533。520 项证书中有 85 项来自新族。没有检查 850000 以后的失配，也没有找到第十个受保护整数正项。

### 分母定理与出现秩分解

写 \(\gamma^j=X_j+Z_j\sqrt{250}\)。若 \(M\mid Z_j\)，则 \(\gamma^j\) 在模 \(M\) 的 Pell 环中等于标量 \(X_j\)，且 \(X_j^2=1\)。因此
\[
W(Z_{kj\pm r})\equiv W(Z_r)\pmod M .
\]
于是 \(j\mid S\) 已足以保证整条冻结轨道使用同一余数。正确的读数是 \(W(Z_r)\)，其中 \(r\equiv\pm E\bmod j\)，不必为 5。对标量步长而言，完整的模数条件恰是 \(M\mid Z_S\)。这个刻画限于标量步长，可能还有别的模数使 \(W\) 恒定。

对固定 \(j\)，用以下步骤构造分母：

1. 从 \(Z_j\) 中剥掉 2、5 的全部幂。
2. 对每个素数 \(q\mid j\)，用反复 gcd 删除与 \(Z_{j/q}\) 共有的全部素数支撑。
3. 再用同样方法删除与 \(W(Z_r)\) 共有的支撑。

这恰好保留**首次出现指数为 \(j\)**、且在冻结 \(W\) 上为单位的素因子，并保留它们在 \(Z_j\) 中的完整幂。因为
\[
\gcd(Z_m,Z_n)=Z_{\gcd(m,n)},
\]
最小出现指数必整除每个后续出现指数；若它是 \(j\) 的真因子，必整除某个 \(j/q\)。强整除等式本身由 \(Z_{m-n}=X_nZ_m-X_mZ_n\) 和 \(\gcd(X_n,Z_n)=1\) 作欧几里得下降得到。因此不同 \(j\) 的分母两两互素。这是素数支撑的精确分解，不声称已经分解了每块内部的整数。

对所得分母 \(D\)，有 \(\gcd(W,D)=1\) 且 \((h/D)=(W(Z_r)/D)\)。若 \(W\) 为两平方，二次互反律把左边写成 \(h\) 的分裂素因子在 \(D\) 上的特征乘积。将证书所选关系相乘，就得到上述界。

**原式正反控。** 首次旧冲突涉及 526 行，新族中有 84 列在该依赖上读到 1，首个是 \(j=15,r=3\)。这一列在实际 \(E\) 和 \(E+S\) 上均读为 \(-1\)，若误用 \(W=5\) 则读为 \(+1\)。815501 的未平方 Pell 步长阶为 135917，实际根地址是 \(33159,93812\bmod135917\)。九个原整数正项、47 个负条件和 \(e=73\) 保护读数均已重跑。没有写入 GitHub。

### 完整标准库复验

Run `python3 -I -B check.py` in this directory.
