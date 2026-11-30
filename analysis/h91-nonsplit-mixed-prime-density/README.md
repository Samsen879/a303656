# Nonsplit Pell primes: exact conditional density of disjoint marker roots

**非分裂 Pell 群也有正素数密度的混合签名类。** 在一个由真实素数 \(22956499\) 验证非空的公共基域 Frobenius 类中，两支同时满足外层的二进制条件。再条件化于生成元七门后，混合签名的精确条件密度为
\[
\boxed{\frac{4176}{937890625}}.
\]
若再要求冻结外层非空，条件密度为 \(\boxed{4176/19189625}\)。这次使用的是非分裂处的 \(p+1\) 幂读数。数值素数 \(22956499\) 验证公共基域条件，并非混合签名的数值见证。

## 非平凡 Frobenius 的读数

沿用已核验的
\[
F=\mathbb Q(s,\theta,U_\pm,V_\pm,\mu_{6125}),\quad
\xi_\pm=U_\pm+V_\pm,\quad \eta=19+6\sqrt{10},
\]
其中 \(s^2=-11,\ \theta^2=250,\ U_\pm^2=-44\pm10s,\ V_\pm^2=U_\pm^2-1\)，且 \(\varepsilon=\eta^5\)。联合奇阶 Kummer 域 \(L/F\) 的群为 \((\mathbb Z/125)^3\times(\mathbb Z/49)^3\)，坐标来自 \(\xi_+,\xi_-,\eta\)。

在所选非分裂基类中，Frobenius 固定 \(s,U_\pm\)，翻转 \(\theta,V_\pm\)，并在 \(\mu_{6125}\) 上取逆。因此它把三个 Kummer 单位都送到各自的逆。若 \(r^m=x\)，其中 \(m=125\) 或 \(49\)，任一 Frobenius 提升形如
\[
r\longmapsto \zeta_m^c r^{-1}.
\]
在剩余域中这恰好读出
\[
x^{(p+1)/m}=r^{p+1}=\zeta_m^c.
\]
左乘一个把 \(r\) 乘上 \(\zeta_m^j\) 的 Kummer 自同构，会将 \(c\) 改为 \(c-j\)。满秩给出各坐标的独立均匀取值。这里单位反演和圆分反演在共轭作用中相消；没有把非平凡 Frobenius 当作分裂处的恒等元。

## 二进制门与纠缠

取 \(B=2M\)、\(C=\operatorname{lcm}(8,B,625,343)\)、\(J_0=F(\mu_C)\)。已核验的交换子论证给出 \(L\cap J_0=F\)。现在另外取
\[
J=J_0(i,\sqrt{\xi_+},\sqrt{\xi_-}).
\]
加入 \(i\) 是为了覆盖根的负号，使该扩张在有理数上 Galois。\(J/J_0\) 的次数为二的幂，而 \(L/F\) 为奇阶。因此 \(L\cap J=F\) 仍成立。这个步骤保证了二进制 Frobenius 条件和奇阶 Kummer 符号可以**联合**指定。

在 \(p_0=22956499\)，有 \(p_0\equiv3\bmod8\)、Pell 域非分裂，且 \(\gcd(p_0+1,B)=700\)。两支有下列真实范数一平方根，坐标都采用 \(U+Z\theta\)：

| 支 | \(\xi=(U,Z)\) | 范数一平方根 |
|---|---|---|
| \(+\) | \((20368542,20198501)\) | \((15443944,20846011)\) |
| \(-\) | \((18957853,5492690)\) | \((13562601,3055669)\) |

取 \(p_0\) 在 \(J\) 的 Frobenius 共轭类作公共基族。圆分限制固定 \(d=\gcd(p+1,B)=700\) 和 \(v_2(p+1)=2\)。平方根条件也随 Frobenius 保持：若 \(r^2=\xi\)，则 \(r^{p+1}=\xi^{(p+1)/2}\)，其读数为 \(1\) 正是范数一群中的平方条件。每支的四个带符号根都为平方，其中恰有两个是四次幂且互为逆元，因为 \(-1\) 是平方而不是四次幂。冻结平移 \(a=\varepsilon^{2R}\) 本身为四次幂。

## 条件计数与同根门

令 \(n=p+1\)，再条件化于 \(\eta\in G_p^7\)。其概率为 \(1/7\)。此时 \(a\) 的七层符号为零，五层符号 \(A\) 在模 \(125\) 的 25 个五的倍数上均匀。选出每支的两个四次幂代表后，设其高层坐标为 \(X,Y\)，则除以 \(a\) 的两组符号为
\[
(X-A,Y),\qquad(-X-A,-Y).
\]
因此外层要求五符号被 \(25\) 整除、七符号被 \(7\) 整除。两门分别要求对应符号为零。逐根计数在公共分母 \(25(125\cdot49)^2\) 下给出混合项 \(3840+288+48=4176\)，外层非空项 \(19189625\)。

一个可指定的联合 Frobenius 读数令 \(\eta\) 两个高层符号都为一，并令
\[
(\xi_+^{n/125},\xi_+^{n/49})=(1,\zeta_7^2),\qquad
(\xi_-^{n/125},\xi_-^{n/49})=(\zeta_5^3,1).
\]
在四个外层代表上，实际两门指数为 \(n/3500,n/4900\)。由于 \(3500/125=28\)、\(4900/49=100\)，两门值恰为
\[
(1,\zeta_7),\ (1,\zeta_7^{-1}),\
(\zeta_5,1),\ (\zeta_5^{-1},1).
\]
没有同一个根通过两门。原轨道精确门为 \(y^{T_p}=1\)，其中 \(T_p=\operatorname{ord}_p(\varepsilon^B)\mid n/24500\)，所以这些根也都失败。Chebotarev 将联合群计数转移到素数条件密度。 [Chebotarev 定理陈述，Thorner–Zaman §1.1](https://arxiv.org/pdf/1803.02823)

## 本地复验

我用[冻结评价器](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py)复核了 \(p_0\) 和两组真实平方根。以下脚本也重放有限计数。


Run `python -I -B nonsplit.py` from this directory. The frozen sibling verify.py is the #1400 evaluator. The numerical prime certifies the base class, not an actual mixed signature. See #1453 for the split case.
