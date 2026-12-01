The prime-restricted block has a power-saving signed estimate on the actual physical integers. In particular, it covers **sharp dyadic intervals of inert inner primes up to \(q\le X^{0.505}\)** and **smooth blocks of inner divisors \(br\), with \(r\) inert prime and \(b\le X^{0.01}\), up to \(q\le X^{0.509}\)**. The latter includes products of two actual primes when \(b\) is chosen to be prime. The input is the published Fouvry–Kowalski–Michel prime trace-function theorem. The physical progression can be imposed without asking that theorem for a growing-modulus progression estimate.

### Physical block and bounds

Use \(I=(X,X+Y]\), \(X/\log^C X\le Y\le X\), and distinct native shifts \(s,t\) whose powers are at most \(X^{b_1}\), \(b_1<1/2\). Keep a feasible physical cell \(n\equiv a_*\pmod W\), with \(4\mid W\) and \(W\) polylogarithmic. This includes the previous small square-root congruences and the \(1\bmod4\) conditions. Put \(\Delta=t-s\).

Let \(q\) be prime, \(X^{1/2+\epsilon}\le q\), and let \(g\) be polylogarithmic with \((g,Wq)=1\). Take \((q,W)=1\), \((b,Wq)=1\), \(D\asymp q\), and \(R=D/b\). For inert primes \(r\in(R,2R]\) coprime to \(Wgq\), count
\[
 N_b(r)=\#\{n\in I:n\equiv a_*\pmod W,\ br\mid n-s,\ gq\mid n-t\}.
\]
Write \(h=(b,g)\) and \(B=Wg/h\). If \(h\nmid\Delta\), the whole block is zero. Otherwise its individual CRT main term is \(Y/(Bbrq)\).

For a compatible block let \(\mathcal M=\sum_r w(r/R)Y/(Bbrq)\). The estimates are uniform in the stated physical cells, native labels and \(b,g,q\).

| Inner divisor block | Upper limit on \(q\) | Signed error relative to \(\mathcal M\) |
|---|---:|---:|
| \(b=1\), sharp interval \(R<r\le2R\) | \(X^{0.505}\) | \(O(X^{-1/25000})\) |
| \(1\le b\le X^{0.01}\), fixed nonnegative smooth \(w\) supported in \((1,2)\) and positive on an interval | \(X^{0.509}\) | \(O(X^{-1/4000})\) |

Either block permits \(q\) to be inert. The second estimate can be summed against arbitrary coefficients in \(b\), with the error measured against the sum of main terms weighted by their absolute coefficients. In particular, the coefficient sign can be the actual Möbius sign on \(br\). In this range \(r>b\), so \(\mu(br)=-\mu(b)\) exactly.

### Reduction and uniformity

For \(h\mid\Delta\), put \(n-s=brj\). On each eligible class of \(r\bmod B\), the simultaneous congruences
\[
 j\equiv(a_*-s)(br)^{-1}\pmod W,\qquad
 j\equiv(\Delta/h)((b/h)r)^{-1}\pmod{g/h}
\]
fix one residue \(j_0\bmod B\). With \(j=j_0+Bk\), the remaining congruence is
\[
 k\equiv k_0(r)=B^{-1}\bigl(\Delta(br)^{-1}-j_0\bigr)\pmod q .
\]
The two floors counting \(k\) have arguments
\[
 x_T(r)=\frac{T-s}{Bbrq}-\frac{j_0}{Bq}-\frac{k_0(r)}q,
 \qquad T=X,\ X+Y.
\]
Their linear difference is exactly \(Y/(Bbrq)\). In particular, the shared determinant factor reduces the physical period by \(h\), and it never gets charged as a generic endpoint error.

At a frequency \(1\le \ell<q\), the periodic part of \(e(\ell x_T(r))\) is a constant times \(e_q(A/r)\), with \(A=-\ell B^{-1}b^{-1}\Delta\ne0\bmod q\). The native bound gives \(0<|\Delta|<q\) uniformly. Impose the class \(r\bmod B\) by its additive expansion. Each term introduces a real linear frequency \(m/B\). Choose the nearest \(L/q\), and absorb the difference, at most \(1/(2q)\), in the smooth weight or by partial summation. On scale \(R\ll q\), this costs a bounded factor. The inert condition \(r=3\bmod4\) is already a union of the \(B\)-classes.

The applicable trace function is \(e_q(A/r+Lr)\), with zero value at \(r=0\bmod q\). Its rank-one Artin–Schreier sheaf has uniformly bounded conductor and is wildly ramified at zero since \(A\ne0\). This excludes the exceptional Kummer times linear Artin–Schreier family. Theorem 1.5 therefore applies uniformly in \(A,L,q\). Its bounds (1.2) and (1.3) give the following prime-sum scales for the smooth and sharp cases, respectively.
\[
 F_{\rm sm}=R(1+q/R)^{1/6}q^{-1/25},\qquad
 F_{\rm sh}=R(1+q/R)^{1/12}q^{-1/50}.
\]
The sharp bound for a subinterval follows by differencing the initial sums in (1.3). In the smooth case the derivative parameter in (1.2) is \(O(1+\ell X/(BqD))\) after including the real endpoint phase. Partial summation gives the same factor in the sharp case. The additive expansion of one residue class has coefficient absolute sum one. [Fouvry–Kowalski–Michel, *Algebraic trace functions over the primes*, Theorem 1.5](https://arxiv.org/pdf/1211.6043)

Apply the weighted Erdős–Turán inequality to the fractional parts of the two floor arguments, with nonnegative weights. The sum of fractional parts differs from half the total weight by at most the interval discrepancy, by integration. This also handles arguments lying exactly at integers. Summing over the residue classes gives, at any integer \(2\le H<q\),
\[
 \left|\sum_r w(r/R)\left(N_b(r)-\frac{Y}{Bbrq}\right)\right|
 \ll \frac RH + BF\log(2H)+\frac{FXH}{qD}.
\]
Here \(F\) is the appropriate prime-sum scale. The fixed-modulus prime number theorem in \(3\bmod4\) gives \(\mathcal M\gg YR/(BDq\log X)\). Put
\[
 A_0=\frac{qD}{X},\qquad \Theta=A_0\,\frac FR.
\]
After division by \(\mathcal M\), the three terms are bounded by
\[
 O\!\left(B\log X\frac X Y
 \left[\frac{A_0}{H}+B\Theta\log(2H)+\frac{\Theta H}{A_0}\right]\right).
\]
Choose \(H=\lceil A_0/\sqrt{\Theta}\rceil\). Since \(D\asymp q\) and \(q\ge\sqrt X\), this lies in the required interval \(2\le H<q\) for all sufficiently large \(X\) in either stated range: here \(\Theta\gg q^{1.96}/X\) and \(A_0\ll X^{0.018}\), so \(H=O(X^{0.028}+1)\). The resulting relative error is
\[
 O\!\left(B\log X\frac X Y\,[\sqrt{\Theta}+B\Theta\log X]\right).
\]
In the sharp block \(\Theta\ll q^{1.98}/X\), giving exponent at most \(-0.0001\) for \(\Theta\). In the smooth block \(\Theta\ll q^{1.96}b^{1/6}/X\), giving exponent at most \(-0.0006933\ldots\). Both choices have \(H<q\) for sufficiently large \(X\). These powers give the relative savings in the table after absorbing the polylogarithmic factors.

This controls a literal prime portion of the pair expansion, with the complete CRT main terms and changing shifts. The remaining long composite coefficients and the unrestricted true Boolean pair estimate are open.

### Exact physical control

The replay compares the inverse reduction with direct enumeration on the five-row cell. The \(b=5,13\) blocks each have both live shared-factor cases and exact determinant zeros. The finite parameters test the identities, independently of the asymptotic estimates.

Run `python3 verify.py` for the exact finite controls and inequalities.
