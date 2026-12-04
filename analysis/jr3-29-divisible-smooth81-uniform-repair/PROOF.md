# An order-81 mark covers the 29-divisible Pell remainder

Let \(T=\begin{pmatrix}4&3\\5&4\end{pmatrix}\), \((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4\), \(\lambda=4+\sqrt{15}\), and \(g=\lambda^2\). Let \(k\) be the actual full matrix order at a modulus \(M\). The requested slice has
\[
  2\cdot3\cdot5\cdot23^2\cdot29\cdot47\cdot89\cdot709\cdot698471\mid k,
  \qquad 9\nmid k,\quad 11\nmid k,\quad 53\nmid k.
\]
The retained shift-2 and shift-10 phases on that slice are \(j=56\bmod106\) and \(j=21\bmod297\), or \(j=20514\bmod31482\).

## A fully smooth mark

For \(Y=\lambda^{2j+1}\), the original residual is
\[
 R_s(j)=n_j-s=18-s+7(Y+Y^{-1}).
\]
This follows by squaring \(u_j=x_j+3y_j\), where \(\lambda^j=x_j+y_j\sqrt{15}\). The roots at shift 6 are \(\beta,\beta^{-1}\), with \(\beta=(-6+\sqrt{-13})/7\). Their marked ratios are \(\eta=\beta/\lambda\) and \(\eta'=\beta^{-1}/\lambda\).

The forced index has 3-adic valuation one. A primitive mark of order 81 therefore requires scalar 3-conductor \(3^5\). To target this order, let \(C_d\) be the difference of the two trace recurrences with traces \(56,-12\) and common product 49. Thus
\[
 C_d=7^d(\lambda^d+\lambda^{-d}-\beta^d-\beta^{-d}),\qquad
 P_{81}=C_{81}/C_{27}=(7\lambda)^{54}\Phi_{81}(\eta)\Phi_{81}(\eta').
\]
A certified prime divisor of \(P_{81}\) is \(p=30006084203\equiv3\bmod4\), with \(v_p(P_{81})=1\). The following calculations are exact:
\[
 \operatorname{ord}_p(g)=h=7501521051=3^5\cdot30870457,\qquad
 a=1759616049=57\cdot30870457.
\]
Binary modular powering certifies the order and \(R_6(a)=0\bmod p\). Orient the roots so that \(g^a=\eta\). Then \(h/\gcd(h,a)=81\), while the reflected phase \(b=-1-a\bmod h=5741905001\) has mark order \(h\). In particular \(a=21\bmod27\) and \(v_3(a)=1\). The primitive trace detects the selected depth alone since \(h\nmid81\). The original residual gives a direct lift check. At \(j=a\bmod h,\ j=0\bmod p\), it is \(8539524829p\bmod p^2\), and \(g^{hp}=1\bmod p^2\). The analogous reflected unit is \(24398659013\).

## Exact coverage and finite-panel basis

The selected phase is compatible with \(j=0\bmod k\) exactly when \(9\nmid k\). Its prime-to-3 component is zero throughout the scalar period, and its 3-component has valuation one. It agrees with the retained shift-10 phase on their common period 27 and is independent of the shift-2 period 106. On the entire requested slice the CRT therefore gives
\[
 j=0\bmod k,\quad j=56\bmod106,\quad j=a\bmod h,\quad
 j=21\bmod297,\quad j=0\bmod211,30006084203,1187.
\]
These zero prime digits hold the original residuals at exact depth one. Each digit remains compatible when \(k\) contains any power of its witness prime. Write \(r=30870457\). For the fixed triple \(211,p,1187\), the exact coverage on arbitrary actual orders requires \(53\nmid k\) and either both \(9\nmid k,\ 11\nmid k\) (selected pair) or both \(3\nmid k,\ r\nmid k\) (reflected pair). The reflected shift-10 phase \(275\bmod297\) pays its 11-part, while the reflected shift-6 phase has full marked order \(h\).

With the full retained shift-2 and shift-10 menus, the new prime can be used exactly when
\[
  4717\nmid k,\quad 9\nmid k,\quad
  \bigl(47\nmid k\ \text{or}\ 11\nmid k\ \text{or}\ (3\nmid k\ \text{and}\ r\nmid k)\bigr).
\]
Indeed, at shift 2 either 211 or 179 is available unless \(53\cdot89\mid k\). At shift 10, the selected phase pairs with 1187 at \(21\bmod297\), allowed when \(11\nmid k\), and with 283 at \(42\bmod141\), allowed when \(47\nmid k\). The 107 phases \(1,25\bmod27\) match neither \(21\) nor \(5\bmod27\) of the new prime. The reflected 1187 and 283 pairs require \(3\nmid k\) and \(r\nmid k\). The 1187 pair pays its 11-part, while the 283 pair still requires \(47\nmid k\). Distinct primes and their zero digits are compatible on each feasible triple. The phase pairs are exhaustive since the residual is a quadratic in \(Y\) on the scalar orbit.

The new route fails on multiples of \(9,1551,4717,15960026269\), where the last term is \(11\cdot47\cdot r\). Intersect this union with the [verified predecessor basis](https://github.com/Samsen879/a303656/blob/6e744ec9fcd032d9e8d9514288f56ec7552aa6e0/analysis/jr3-23squared-reciprocal29-repair/PROOF.md) by taking pairwise lcms and deleting multiples. The minimized basis after adding this one prime is
\[
                 \boxed{\{423,\ 1551,\ 4717,\ 1468363815\}}.
\]
The fourth term contains \(3^3\) and lies outside the requested slice. This basis is exact for the specified finite panel. The witness proves the claimed uniform repair on the slice with the retained phases. The original unrestricted conjecture remains open.

## Literal full return

Set
\[
  D=\{3,5,19,29,31,47,89,529,709,698471\},\qquad
  M=\operatorname{lcm}_{d\in D}y_d.
\]
For \(d\ge2\), \(T\) has exact full order \(2d\) modulo \(y_d\). The norm identity supplies the return at \(2d\). A proper order divides \(2d\) and is at most \(d\). The off-diagonal entries of \(T^v\) are \(3y_v,5y_v\), so \(0<v<d\) cannot be an order by strict increase of \(y_v\). At \(v=d\), \(3y_d<x_d-1<4y_d\) excludes return. These inequalities follow by squaring \(3y_d+1\) and \(4y_d+1\) and using \(x_d^2=15y_d^2+1\). Entrywise identity at the lcm is equivalent to identity at all the component moduli. Hence the full order is \(k=561529657158778008390\).

At the literal positive full return
\[
 j=3279130681565408613073639942881179923469685167430
\]
the least nonnegative residues of \(R_2,R_6,R_{10}\) modulo the corresponding witness prime squares are \(19412,\ 256237701072583176287,\ 280132\), respectively. They have units \(92,\ 8539524829,\ 236\), all at depth one. Since all three primes are \(3\bmod4\), these positive residuals are excluded as sums of two squares.

Run the standard-library check with `python3 -I -B -O replay.py`. It checks the displayed prime, periods, original residues, native modulus data and basis intersection. Its inputs include the predecessor's already verified six-element basis.

The identity and exact lcm-order rule used for the native modulus are also available in [the independent Lean packages #3678](https://github.com/Samsen879/a303656/blob/7e56ff680539c5a088e8c1aba18a5912c332e295/analysis/lean-exact-native-pell-fundamental-order/README.md) and [#3688](https://github.com/Samsen879/a303656/blob/4894f9fba20b8e35045a73f4725ecc2c964410bd/analysis/lean-exact-pell-lcm-3676-phase/README.md). Run `python3 -I -B independent.py` for separate direct matrix arithmetic and a CRT control on the added route, including the nine-fold boundary.
