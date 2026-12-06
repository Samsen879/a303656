# Fresh odd prime divisors and inert witnesses for the Pell hard shifts

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(n_j=70u_j^2+4=42v_j^2+32\) for \(j\ge0\).
Put \(R_s(j)=n_j-s\), \(s\in\{2,6,10\}\). These residuals are positive.

## 1. Unconditional fresh odd support

For any finite prime set \(P\), every sufficiently large \(j\) simultaneously has three distinct primes outside \(P\), each to odd depth in its respective residual. This holds on any full native return progression. The primes in this assertion can have either odd residue class modulo 4.

Adjoin 2 to \(P\). If all primes occurring to odd depth in \(R_s(j)\) are in \(P\), then \(R_s(j)=d z^2\) with \(d\) from the finite set of squarefree products of primes in \(P\). The native equalities give
\[
 [210d\,u_jv_jz]^2=15d(n_j-4)(n_j-32)(n_j-s).
\]
For each \(d,s\) the right-hand side as a polynomial in \(n_j\) has three distinct roots. Siegel's integral-point theorem gives finitely many possible \(n_j\), and \(n_j\) is strictly increasing. This proves a finite exceptional set of indices. Any common prime divisor of two selected residuals divides 4 or 8. The three fresh primes are therefore distinct. The proof provides no computed onset.

## 2. Prime classes valid inside any locked progression

Put \(K=\mathbb Q(\sqrt{15})\), \(\lambda=4+\sqrt{15}\), and \(Y_j=\lambda^{2j+1}\). Multiplication by \(\lambda\) sends \(5u_j+\sqrt{15}v_j\) to its successor. The initial square is \(10\lambda\), and the norm is 10. Thus
\[
 R_s(j)=18-s+7(Y_j+Y_j^{-1})
       =7(Y_j-\beta_s)(Y_j-\beta_s^{-1})/Y_j,
 \qquad
 (\beta_2,\beta_6,\beta_{10})
 =\left(\frac{-8+\sqrt{15}}7,\frac{-6+\sqrt{-13}}7,
         \frac{-4+\sqrt{-33}}7\right).
\]

Fix a progression \(j\in e+D\mathbb Z_{\ge0}\), with \(e\ge0,D\ge1\). Put
\(C=\operatorname{lcm}(120120,\operatorname{rad}_{\rm odd}(D))\). Use a reduced
prime class \(c\bmod C\) given by
- \(p=11\bmod24,\ p=4\bmod5,\ p=3\bmod11,\ p=2\bmod13\).
- \(p=2\bmod7\) for \(s=2\), and \(p=3\bmod7\) for \(s=6,10\).
- At each additional odd \(\ell\mid D\), use any residue other than 0 and 1, for example \(-1\).

Discard \(p\le13\) and \(p\mid D\). Then \(h=(p-1)/2\) is odd and coprime to \(D\).
By reciprocity \((3/p)=(5/p)=1\), \((2/p)=(-1/p)=-1\), and \((-13/p)=(-33/p)=1\). The symbol \((7/p)\) is \(-1\) for \(s=2\), \(+1\) for \(s=6,10\).
In either split coordinate, \(\lambda\) and the two applicable targets are nonsquares, by
\[
 \lambda=\frac{(3+\sqrt{15})^2}{6},\quad
 \beta_2=\frac{(1-\sqrt{15})^2}{-14},\quad
 \beta_6=\frac{(1+\sqrt{-13})^2}{14},\quad
 \beta_{10}=\frac{(3+\sqrt{-33})^2}{42}.
\]
The two targets are distinct modulo \(p\). If the reduction of \(\lambda\) has order \(p-1\), the reductions of \(Y_j\) on the original progression cover the full nonsquare coset, since \(\lambda^{2D}\) generates the squares. Each target has a branch \(j=j_0+Dh\,t\), \(t\ge0\), with \(j_0\ge e\). The starting period for return modulo \(M\) is always \(\operatorname{ord}_M(T)\) or a multiple. In particular the criterion retains the complete original matrix condition.

## 3. Exact lifting on either root branch

In the chosen split \(p\)-adic coordinates put \(w=v_p(\lambda^{p-1}-1)\)
and \(b=v_p(\beta_s^{p-1}-1)\). They are finite and positive. The two choices of sign in either square root preserve the respective depths since they replace the base by its inverse. The target is no root of unity by Section 6, and \(\lambda>1\) at the real place.

On a root branch \(Y_j^h=-1\bmod p^w\). Both \(Y_j\) and its target \(\beta\) are equal units modulo \(p\), and raising them to the \(h\)-th power preserves the depth of their difference. Also \(v_p(\beta^h+1)=b\), because \(\beta^h=-1\bmod p\) and \(\beta^h-1\) is a unit. The factorization in Section 2 now gives
\[
 \min(v_p(R_s(j)),w)=\min(b,w).
\]
When \(b<w\) the depth is exactly \(b\) everywhere on the branch. Otherwise every depth \(\ge w\) occurs. Indeed the difference of two residuals is \(7(Y_j-Y_{j'})(1-(Y_jY_{j'})^{-1})\), with the last factor a unit. Using \(\lambda^{2Dh}=(\lambda^{p-1})^D\) and \(p\nmid D\) gives by binomial lifting
\[
 v_p(R_s(j_0+Dh\,t)-R_s(j_0+Dh\,t'))=w+v_p(t-t')\qquad(t\ne t').
\]
After division by \(p^w\) this is an isometry and hence a permutation on residues modulo every \(p^a\). Selecting a digit class realizes and preserves any requested depth at least \(w\). The exact odd gate is \(b\) odd or \(b\ge w\). Exact depth one is available precisely when \(\min(b,w)=1\).

## 4. Finite Chebotarev product and the Artin hypothesis

For odd \(\ell\nmid C\), let \(E_\ell=K(\zeta_\ell,\lambda^{1/\ell})\). The unit \(\lambda\) is not an \(\ell\)-th power in \(K\): a root would be an integral unit of norm 1 with its real value in \((1,\lambda)\). Its coefficient of \(\sqrt{15}\) would be strictly between 0 and 1, impossible in \(\mathcal O_K=\mathbb Z[\sqrt{15}]\). Since \(K\) has discriminant 60, ramification gives \(K\cap\mathbb Q(\zeta_\ell)=\mathbb Q\). Taking norms to \(K\) and using \(\gcd(\ell,\ell-1)=1\) shows \(\lambda\) is also not an \(\ell\)-th power in \(K(\zeta_\ell)\).

The Kummer extension over \(K(\zeta_\ell)\) is cyclic of degree \(\ell\), and the full cyclotomic action on the radical kernel makes \(E_\ell/K\) nonabelian. Also \(E_\ell/\mathbb Q\) is Galois since the other conjugate of \(\lambda\) is \(\lambda^{-1}\). For a finite set \(S\) of these odd primes, take \(F=\mathbb Q(\zeta_{C\prod_{\ell\in S}\ell})\), which contains \(K\) since \(60\mid C\). The degree of \(F(\lambda^{1/\ell})/F\) is still \(\ell\). Otherwise the radical root and \(\zeta_\ell\) would put \(E_\ell\) inside the abelian extension \(F/K\). The cyclic extensions over \(F\) of distinct prime degrees are jointly linearly disjoint.

Within \(p=c\bmod C\), the residue \(p\bmod\ell\) is uniform by the cyclotomic CRT and Chebotarev. Only \(p=1\bmod\ell\) permits an \(\ell\)-th-power obstruction. In that residue the Frobenius on \(K(\zeta_\ell)\) is trivial, and exactly one of the \(\ell\) equally frequent radical-kernel actions is trivial. This is equivalent to \(\lambda\) being an \(\ell\)-th power modulo \(p\). The two split coordinates of \(\lambda\) are reciprocals, so this condition is conjugacy invariant. The lifts for different \(\ell\) are independent by the disjointness over \(F\). Thus the exact unconditional relative natural density after testing \(S\) is
\[
 \prod_{\ell\in S}\left(1-\frac1{\ell(\ell-1)}\right).
\]
At 2 the obstruction is excluded by the nonsquare property, and at odd \(\ell\mid C\) it is excluded by the chosen residue.

For the all-prime limit use the generalized Artin density assertion for \(\langle\lambda\rangle\) in the prescribed class. Lenstra's theorem (3.1) supplies this assertion under GRH for the Dedekind zeta functions of all \(K(\zeta_n,\lambda^{1/n})\) with \(n\) squarefree. Apply it over \(K\), with index bound 1 and the specified Frobenius in \(\mathbb Q(\zeta_C)/K\). Each rational prime in the given class gives two degree-one ideals with the same Frobenius and primitive-root property. Prime ideals of greater residue degree have density zero by norm. One can also assume just the direct tail statement that the limsup relative fraction of primes in the class with an offending \(\ell>Y\) tends to zero as \(Y\to\infty\). Under either input the relative primitive-root density is the positive infinite product.

## 5. The independent lifting hypothesis and simultaneous return

Assume that, for each \(s\), the set of rational primes \(p>13\) splitting both applicable quadratics and satisfying
\[
 v_p(\lambda^{p-1}-1)\ge2,\qquad v_p(\beta_s^{p-1}-1)\ge2
\]
has upper natural density zero relative to all rational primes. This is a simultaneous Wieferich-type hypothesis. Ordinary zero density for split \(\lambda\)-Wieferich primes would suffice. Alternatively the exceptional set can have any upper relative density in each used class strictly smaller than its Artin supply. Section 4's GRH input supplies the Artin step only.

With these two inputs there are infinitely many admissible primes \(p\equiv3\bmod4\) for each \(s\) on each prescribed progression, with depth one realized at an actual index by Section 3. Start at the full order \(\operatorname{ord}_M(T)\) and exclude any prescribed finite set of primes. Choose the first witness, then lock its depth with a step divisible by both the current step and \(\operatorname{ord}_{p^2}(T)\). Repeat within this new actual progression, excluding the used primes. In this way all three distinct inert primes have depth one at every index of a single progression with the original full return. The method also preserves previously locked conditions on an input progression. It requires no simultaneous prime pattern. The conclusion concerns these three selected shifts.

## 6. Obstruction to direct use of Lucas index translation

In the quadratic field of each \(\beta_s\), the prime 7 splits because \(15,-13,-33\) are all nonzero squares modulo 7. The numerator of \(\beta_s\) has norm 49 and vanishes at exactly one prime above 7. The two valuations of \(\beta_s\) there are \(1,-1\) and remain nonzero in the compositum with \(K\). The unit \(\lambda\) has valuation zero there. In a progression \(j=e+Dt\) the target for \((\lambda^{2D})^t\) is \(\beta_s/\lambda^{2e+1}\). No nonzero power of that target equals an integer power of \(\lambda^{2D}\) times a root of unity. Thus a fixed index translation, even with powers cleared, cannot give a root-of-unity target for the same base. This rules out the direct Lucas primitive-divisor substitution by those operations.

## Replay

Run `python3 -I -B -O replay.py`. It checks
\(M=3220058340=60\cdot9\cdot211\cdot479\cdot59\), with exact full order
\(66121740\), and depth-one units \(28610,520133,10329\) for the respective
primes \(133499,819899,940019\) at a single full return. The script checks
the preserving period and representative depths 1, 2 and 3 of differences
on each branch. At all returns modulo this \(M\), \(n_j=74\bmod M\), so the
older primes 211, 479, 59 miss shifts \(2,6,10\), respectively.

The adverse prime \(6225299\) meets the congruence and coprimality conditions
for \(s=6,10\). Its full order is \(366194\), and
\((\beta_s/\lambda)^{366194/2}\ne1\bmod p\) in both cases. This also excludes
the inverse root since its subgroup test differs by inversion and
multiplication by a power of \(\lambda^2\). Thus neither root occurs on
the original orbit for either of these shifts at this prime.

The replay uses fixed arithmetic fixtures. It checks no unbounded
prime-distribution assertion.

## References

- H. W. Lenstra Jr., *On Artin's conjecture and Euclid's algorithm in global fields*, theorem (3.1). https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1977d/art.pdf
- R. C. Mason, *The hyperelliptic equation over function fields*, introduction citing Siegel's number-field integral-point theorem. https://doi.org/10.1017/S0305004100060497
