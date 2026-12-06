**原 \(C\) 仍是 UNKNOWN。** 固定指数给出的五个混合精确阶壳均为空，未取得字面高斯种子。我得到了一种确定性的替代输入。对有序高斯乘积取加权本原商，可以避免共轭取向相消。只需给出该商模 \(C\) 的两个坐标，即可用一次高斯 gcd 恢复整个已覆盖的分裂素数块及其整数范数坐标。

### 固定指数给出的精确阶检查

写
\[
X=3^{427},\quad Y=5^{70},\quad
U=3^{113}(X-1),\quad V=5^{200}(Y-1),\quad W=7986363.
\]
字面分子是 \(U+V+W\)。取
\[
k=\tfrac12\operatorname{lcm}(427,70)=2135.
\]
对单位比 \(\rho\) 和任一 \(p\mid C\)，有精确等价
\[
\rho^{2k}=-1\bmod p
\quad\Longleftrightarrow\quad
\operatorname{ord}_p(\rho)=4d,\qquad d\mid k.
\]
命中时 \(r=\rho^k\) 给出 \(-1\) 的模 \(p\) 根。对 \(r+i\) 取足够高的整数幂，再与 \(C\) 作高斯 gcd，可直接饱和到 \(p^{v_p(C)}\)。这是因为 \(r+i\) 只含 \(p\) 的一侧高斯取向。

我检查了由三项余量和两个指数差给出的五个比 \(U/V,U/W,V/W,X/Y,XY\)。五个 \(\gcd(C,\rho^{2k}+1)\) 均为 \(1\)。量词限于这五个比、所有 \(d\mid2135\)。正控 \(p=29,\rho=2\) 的精确阶为 \(28\)，该壳得到 \(r=12\)，而直接测试阶 \(4\) 会漏掉它。

### 不丢失取向的乘积商

给定有限有序序列 \(z_j\in\mathbb Z[i]\)，每项坐标互素、范数为奇数。令
\[
H=\max_j\operatorname{bitlength} N(z_j),\qquad B=H+1,
\quad P=\prod_j z_j^{B^j},\quad
w=\frac{P}{\gcd(\Re P,\Im P)}.
\]
对任一分裂素数 \(p=\pi\bar\pi\)，\(w\) 恰在至少一个 \(z_j\) 命中 \(p\) 时保留 \(p\) 的一个取向。

证明只需看整数差 \(d_j=v_\pi(z_j)-v_{\bar\pi}(z_j)\)。本原性保证每项只含一侧，所以命中等价于 \(d_j\ne0\)。又有 \(|d_j|\le H\)。在 \(\sum_j B^j d_j\) 里，最高非零位的绝对值超过所有较低位的总和，因此不能相消。除去坐标公因子后，恰留下赋值较高的一侧。普通乘积做不到这一点，例如 \((1+2i)(2+i)=5i\)，取本原部分会丢掉 \(5\)。

因此对奇数 \(n\)，只要得到 \(w\bmod n\)，取
\[
\delta=\gcd_{\mathbb Z[i]}\!\left(n,w^{\operatorname{bitlength}(n)}\right),
\qquad Q=n/N(\delta)
\]
就有 \(N(\delta)\) 等于所有被覆盖分裂素数的**完整素幂乘积**。若 \(Q\) 是平方，\(\sqrt Q\,\delta\) 是可直接验收的整数坐标，无需假定序列完备。若已证明序列覆盖每个分裂素因子，则 \(Q\) 只含惯性素数，\(Q\) 非平方即为负证书。一个无需预知 \(n\) 分解的完备序列是所有奇范数不超过 \(n\) 的本原高斯对，每个分裂素数自身就有这样一对。

这给出确定性归约，也明确了字面计算的停点。先在模 \(C\) 下乘再除内容，遇到非单位内容时并不合法。需要的是**取本原部分以后**的模 \(C\) 剩余；完整乘积可能极大，本轮未生成它。

### 标准库复验

See `verify.py`.

复验得到正控坐标 \((126,-7)\)，反控余因子 \(161=7\cdot23\)，以及字面五个空支撑。原 \(C\) 尚无整数两平方坐标或奇赋值惯性证书。

Root independently checked the weighted controls, all literal empty shells and order-28 example. This is a structural deterministic reduction, not an efficient factorization or any changed C decision.
