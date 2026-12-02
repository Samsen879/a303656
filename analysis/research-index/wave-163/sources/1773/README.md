**原 \(C\) 与 genus-16 的 \(T\) 仍为 UNKNOWN。** 这轮得到一个与分母大小无关的平方类限制。对字面 \(k=bc\)，任何满足 \(C\mid z,\ \gcd(q,C)=1\) 的有理提升
\[
X=x/q,\qquad Y=z/q^2,\qquad X^4-Y^2=k^2
\]
都必须落在下列两支之一：

- **平方类 \(\delta=1\)**：分母 \(q\) 必为偶数，提升会给出一个实际的 \(\sqrt2\bmod C\)，以及两个互素饱和真因子，**均为 \(7\bmod8\)**。
- **平方类 \(\delta>1\)**：\(\delta\) 必含一个不整除 \(2370\)、在 \(b\) 中有奇赋值的 \(1\bmod4\) 素因子。只用已知的 \(2370\) 素因子无法产生这一支。

### 平方类约束

取 \(\gcd(x,q)=1\)。两个正整数 \(x^2+kq^2,\ x^2-kq^2\) 的乘积是 \(z^2\)，所以有同一个正平方自由核 \(\delta\)，可写成
\[
x^2+kq^2=\delta u^2,\qquad x^2-kq^2=\delta v^2,\qquad |z|=\delta uv .
\]
它们的公因子只含 \(2k\) 的素因子，故 \(\delta\mid 2k\)。

在奇素数 \(p\) 处比较 \(2v_p(x)\) 与 \(v_p(kq^2)\)，得到两条限制。若 \(p\mid\delta\)，则 \(p\nmid q\)，两式必须同时有奇赋值。这要求 \(v_p(k)\) 为奇数，且两式去掉该素幂后的首单位之比为 \(-1\bmod p\)，故 \(p\equiv1\bmod4\)。若 \(v_p(k)\) 为奇数而 \(p\nmid\delta\)，则两式的首单位都来自 \(x^2\)，故 \((\delta/p)=1\)。

以字面 \(N\) 的本原坐标复验得到
\[
 k\equiv28\pmod{128},\qquad
 (v_2(k),v_3(k),v_5(k),v_{79}(k))=(2,1,2,1).
\]
因此 \(3,5,79\) 都不能进入 \(\delta\)。又因 \(v_3(k)=1\)，必须有 \((\delta/3)=1\)，排除了 \(\delta=2\)。如果 \(\delta=1\) 且 \(q\) 奇，则 \(x\) 奇时两式均为 \(5\bmod8\)，\(v_2(x)=1\) 时至少一式为 \(8\bmod16\)，\(4\mid x\) 时至少一式为 \(12\bmod16\)。三种情况都不可能，故 \(q\) 偶。

### \(C\) 所支持的素数处，局部条件精确到此

由两平方式相加及 \(C\mid z\)，直接得到
\[
\left(\frac{\delta(u+v)}{x}\right)^2\equiv 2\delta\pmod C .
\]
这里 \(x\) 是单位，因为 \(x^4\equiv k^2\pmod C\)。所以对于固定 \(\delta\)，每个 \(p^e\parallel C\) 处除了弱四次根条件，还必须有 \((2\delta/p)=1\)。这两条也是该处的完整局部条件：任选 \(Y\in p^e\mathbb Z_p\setminus\{0\}\)，从弱根用 Hensel 提升 \(X^4=k^2+Y^2\)。此时 \(X^2\pm k\) 中的单位项除以 \(\delta\) 是平方，另一项的平方性由乘积 \(Y^2\) 保证。因而继续提高这些素数处的精度不会产生额外障碍。

在 \(\delta=1\) 支，实际根 \(\sqrt2\bmod C\) 强制 \(C\) 的所有素因子均为 \(1\) 或 \(7\bmod8\)。同时弱四次证书与字面 \((k/C)=-1\) 给出两个 \(3\bmod4\) 的饱和块，因此两块实际都为 \(7\bmod8\)。目前只有合成符号 \((2/C)=1\)，没有这个模根，也没有字面提升。


## Reproduce

Run `python3 -I -B verify.py`. Both controls are genuine unrelated integer lifts and do not change the literal (C). Dependencies: #1760, #1768, #1772. The congruence by itself is not a global lifting sufficiency statement.
