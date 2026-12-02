# H91 literal residual torus: ordered equal-value reflection and a coverage obstruction

Exact finite-ring lemmas and controls for the original 1004-bit R. The result limits transplanting a *single equal-value certificate*; it does not decide the local-square condition at (7,44), classify all square values, or solve for a new frozen positive. The portable check constructs the double root and quotient by modular polynomial division, recovers both reflection branches and native Jacobi controls, and verifies the uniform residual order lower bound. No factorization of R is assumed.

**等值反射无法用 \((7,44)\) 的一个平方根证书覆盖整个原粗格。** 一次模幂与 gcd 核验表明，该粗格仅沿 \(j=7\) 的前 \(65537\) 个步进，在每个残余素数上就至少有 **32769 个不同的 \(V\) 值**。\((7,44)\) 的真模 \(R\) 平方性仍未决定；本轮没有增加 Jacobi 指数抽查。

### 有向反射判据

保留原有限 Hensel 中心 \(r\)，满足 \(f(r)=f'(r)=0\bmod R\)。写 \(s^2=250\)、\(Q(x)=Ax^2+Bx+C=f(x)/(x-r)^2\bmod R\)，以及
\[
X=\frac{a+bs}{a-bs},\qquad
L_\pm=250A+C\pm Bs,\qquad \rho=L_-/L_+.
\]
原纵坐标等式仍为
\[
4F(a,b)\equiv(a-rb)^2\,31^{2j}V(X)\pmod R,\qquad
V(X)=\frac{L_+X+2(250A-C)+L_-X^{-1}}{250}.
\]

取字面 \((7,44)\) 的 \(X_0\)。等值纤维在每个 \(p^h\parallel R\) 上只允许两个方向 \(X=X_0\) 或 \(X=\rho/X_0\)。已核验这两支的根差为单位，且两支都避开原双根。于是：

- 若实际指数实现了**混合反射**，则
  \[
  S_0=\gcd(R,\operatorname{Norm}(X-X_0)),\qquad S_1=R/S_0
  \]
  直接给出 \(R\) 的真互素因子切分。原粗格中的对应条件是步进乘积在 \(S_0\) 上为 \(1\)，在 \(S_1\) 上为 \(\rho X_0^{-2}\)。
- **全反射**保持范数一平方子群，当且仅当 \(-39\) 在模 \(R\) 有标量平方根。因为令 \(\eta=11+(4/5)s\)、\(X_r=(r+s)/(r-s)\)，则 \(\rho=(\bar\eta/\eta)X_r^{-2}\)。若 \(X=U^2,\ X'=U'^2=\rho/X\)，便可直接取 \(z=\eta X_rUU'\)，得到 \(z^2=-39\bmod R\)。在原粗格内实现该反射，还须验证步进子群成员资格。
- 三个旧负号控制与 \(V(X_{7,44})\) 的差均与 \(R\) 互素。因此它们在**任何**残余素数上都无法以同值反射把负证传给 \((7,44)\)。


Run `python3 -I -B check.py`. The checked lcm exponent has 94,449 bits.
