**The frozen mod-49 branch and the \(631\) certificate for \(e=73\) can coexist with two more named frozen certificates.** At \(n=10752\) on the rational orbit \([n]P\), \(P=(1,6)\) on \(y^2=x(x-5)(x-10)\), the exact valuations are
\[
v_{631}(2t+73)=v_{227}(2t+37)=v_{431}(2t+61)=1,
\qquad v_7(t)\ge4.
\]
There are exactly **489,787,200 index classes modulo 5,003,880,604,938** satisfying those three valuation-one conditions and the frozen mod-49 condition.

The named \(359\) certificate for \(e=65\) is a genuine alternative. It coexists with the \(631\) certificate at \(n=8\), but cannot coexist with either the \(227\) or the \(431\) certificate anywhere on this orbit. The obstruction is a shared ternary index, already visible before lifting to prime squares.

### Exact index conditions

Write
\[
D(x)=5(x^2-20x+50),\quad Z=\frac{2y}{D(x)},\quad
t=500Z^4+180Z^2,\quad H_e=2t+e .
\]
These are the rational common traces. For instance, \(s=x/y\) gives
\[
A=\frac{1+5s^2}{1-5s^2},\qquad
B=\frac{(2x-15)s^2-1}{1-5s^2},
\]
with \(A^2=1+125Z^2\) and \(B^2=1+250Z^2\) by the curve equation. The function \(Z\) extends with value zero at the identity.

The frozen mod-49 condition is exactly \(2\mid n\). Indeed, \([2]P=(2401/144,-62279/1728)\) reduces to \((0,0)\) modulo 49. Its multiples reduce to the identity or \((0,0)\), where \(Z\) is regular and zero, so \(Z\equiv0\bmod49\) and \(v_7(t)\ge4\). Odd multiples reduce modulo 7 to \(\pm P\), where \(t\equiv5\bmod7\).

On the even branch, each row below requires its first congruence and excludes its indicated second congruence.

| \(p\) | \(e\) | Required \(n\bmod h\) | Excluded \(n\bmod ph\) |
|---:|---:|---|---|
| 631 | 73 | \(\pm8\bmod158\) | \(\pm73952\bmod99698\) |
| 227 | 37 | \(\pm36\bmod114\) | \(\pm11664\bmod25878\) |
| 431 | 61 | \(\pm6\bmod54\) | \(\pm60\bmod23274\) |
| 359 | 65 | \(\pm8\bmod30\) | \(\pm638\bmod10770\) |

Each new order shares a factor 2 with 158. The restrictions at 227 and 431 also share a factor 3 with the order at 359. In fact, even on the full orbit, **every** index with positive valuation at 227 for \(e=37\), or at 431 for \(e=61\), is divisible by 3. None of the indices with positive valuation at 359 for \(e=65\) is divisible by 3. This proves incompatibility at the named primes regardless of the higher valuation digits.

For the compatible three rows, generalized CRT gives eight classes modulo \(81054=\operatorname{lcm}(158,114,54)\):
\[
10752,\ 19758,\ 27168,\ 36174,\ 44880,\ 53886,\ 61296,\ 70302.
\]
On each class, one lift is excluded independently at each of \(631,227,431\), because those three primes are distinct and coprime to 81054. The resulting count is \(8\cdot630\cdot226\cdot430\). At \(n=10752\), the respective values of \(H_e/p\bmod p\) are \(548,76,427\). At \(n=23111142\) all three first congruences still hold, but those digits are \(495,117,0\), so the new \(431\) valuation-one condition genuinely removes a lift.

### Finite-prime join method

For a good prime \(p\), compute the order \(h\) of \(P\bmod p\) and the hits \(r\bmod h\) on its cyclic orbit. At a zero of \(D(x)\bmod p\) in these rows, \(y\) is a unit, so \(v_p(Z)<0\). The leading term of \(H_e\) gives \(v_p(H_e)=4v_p(Z)<0\) there. At the identity \(H_e=e\) is a unit. Thus all positive-valuation hits come from the regular affine chart.

For a hit \(r\), \(L=[h]P\) lies in the kernel of reduction. Its formal parameter \(u=-x/y\) is divisible by \(p\) and is additive modulo \(p^2\). Expanding the regular function \(H_e\) at \([r]P\) along that kernel gives
\[
H_e([r+hj]P)/p\equiv a+bj\pmod p,\quad
a=H_e([r]P)/p,\quad b=\bigl(H_e([r+h]P)-H_e([r]P)\bigr)/p,
\]
where \(a,b\) are read modulo \(p\). This needs only two evaluations per hit. If \(b=0\), the second digit either keeps every lift or excludes every lift, according to \(a\). Otherwise it excludes exactly one lift. The join uses generalized CRT on the actual index moduli, including their common factors. Here \(H_e\) is invariant under elliptic negation, so each negative branch follows from the positive branch. [Sage elliptic formal-group reference](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/formal_group.html)

The replay checks the second digits by exact rational additions at small indices and independently verifies that \(227,431,359\) are the named primes on the literal frozen progression. The obstruction concerns these certificates on \([n]P\). It leaves open alternate primes for the same offsets, the other H91 gates, and integer norm witnesses.



## Replay

Run `python elliptic_join.py`. These are exact named-prime conditions on a rational subfamily, not integer H91 witnesses.
