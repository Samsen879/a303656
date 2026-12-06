**The rational slope family excludes at least \(Z^2/25600\) normalized values of \(D\) for every integer \(Z\ge80\).** On the protected H91 suborbit \(k=K+5Tn\), at least \(\sqrt Z/64\) of the excluded values have primitive Gaussian support and pass all four local square tests at \(2,5,11,29\). The proof counts disjoint intervals, so it does not rely on enumerating the frozen values of \(Z\).

### Classification and exact interval certificate

Write \(F=D(200Z^2+36+11D)-16\), with the original normalization \(D=2hr^2\equiv2\pmod{40}\). For \(D\sim\lambda Z^2\), the positive rational leading square roots are exactly parametrized by
\[
\lambda=\frac{200}{t^2-11},\qquad t\in\mathbb Q,\quad t>\sqrt{11}.
\]
Indeed, \(t\) is the leading square root divided by \(\lambda\). The irrational \(\sqrt{10}\) branch has the parallel parametrization \(\lambda=200/(10t^2-11)\) with \(t\in\mathbb Q_{>0}\) and \(10t^2>11\).

For a reduced rational \(t=p/q\in[4,5]\), put
\[
K_Z=200Z^2+36,\quad N=p^2-11q^2,\quad d=2pq,\quad
J=ND-K_Zq^2,\quad B=(p^2+11q^2)D+K_Zq^2.
\]
The coefficient identity is
\[
d^2F=B^2-J^2-16d^2.
\]
In particular the remainder is strictly negative. Whenever \(0<J^2+16d^2<2B-1\), the value \(d^2F\) is strictly between \((B-1)^2\) and \(B^2\).

This certifies the entire interval
\[
\boxed{\quad q\le Z/20,\qquad
\left|D-\frac{K_Zq^2}{N}\right|\le\frac Zq.\quad}
\]
Indeed, \(|J|/d\le(7/4)Z/q\), and \(S=B/d>20Z^2\). The downward error from \(S^2\) is at most \((49/16+1/25)Z^2/q^2\), while the gap to the preceding square on the \(1/d\) grid is \(2S/d-1/d^2\ge4Z^2/q^2-1/(64q^4)\).

Two different reduced fractions have centers separated by at least \(8Z^2/(qq')\), by differentiating \(K_Z/(t^2-11)\). Their combined radii are at most \(Z(q+q')/(qq')\), so the intervals are disjoint. Each contains an integer \(D\equiv2\pmod{40}\). With \(Q=\lfloor Z/20\rfloor\), there are at least \(\sum_{q=2}^Q\varphi(q)\ge Q^2/16\) fractions. The last bound follows by counting coprime pairs in \([1,Q]^2\) and using \(\sum_{j\ge2}j^{-2}\le3/4\). This gives \(Z^2/25600\) distinct exclusions before support screening.

### Gaussian support and local passes on the protected suborbit

The frozen replay gives the following residue data on \(k=K+5Tn\):
\[
m=1276000,\qquad Z\equiv775808\pmod m,\qquad
(x_0,y_0)=(56191,551941)\pmod m.
\]
For \(x\equiv x_0,\ y\equiv y_0\pmod m\), the norm \(D=x^2+y^2\) is \(2\bmod40\), and \(F/100\) has unit-square residues \(1,1,9,1\) modulo \(8,5,11,29\). The residue classes impose no common prime on \(x,y\) at any prime dividing \(m\).

To put a primitive norm in **each** interval with \(q\le Z^{1/4}\), let \(D_0\) be its center and \(\ell=Z/q\). Take \(x\) to be the largest integer in its residue class at most \(\sqrt{D_0-\ell}\). The real interval of positive \(y\) with \(D_0\le x^2+y^2\le D_0+\ell\) has length at least
\[
\frac{\sqrt Z}{2q\sqrt{2+14m}}.
\]
This follows from \(0<D_0-x^2\le(1+14m)Z\) and the difference-of-square-roots formula. In the class \(y_0\bmod m\), every prime of \(x\) outside \(m\) forbids one residue of the progression index. Inclusion–exclusion guarantees a coprime choice as soon as the number of terms exceeds \(4^{\omega(x)}\).

The threshold is effective. Since \(x<7Z\), separating the primes below \(65536\) gives \(4^{\omega(x)}\le4^{65536}(7Z)^{1/8}\). For \(Z\ge2^{2\,000\,000}\), the progression has more terms than this bound. The frozen orbit is above that threshold, since its Pell exponent is at least \(2R\) and the positive Pell coordinate more than doubles at every step. Each interval therefore contains a primitive odd Gaussian pair. Its norm has only split odd prime divisors, as required. Counting the disjoint intervals with \(2\le q\le\lfloor Z^{1/4}\rfloor\) gives at least \(\sqrt Z/64\) such values of \(D\).

### Replay and scope

I checked the integer certificate on all **1,494** normalized values in these intervals at \(Z=1000\), with no overlap. I also ran the primitive rounding construction in the frozen residue class at a finite test height. The frozen verifier reproduced the residue data above, and the separate verifier passed the nine positive identities and 47 negative blocks. The protected suborbit inherits \(e73\). [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

The finite interval census is standalone:

See `verify.py`.

These are exclusions of normalized \(D\) candidates at protected targets. The Gaussian-supported count is an absolute lower bound for the excluded family, with no density claim among all supported values. The complement remains open, and no tenth integer-coordinate witness was found.

Root independently replayed the exact checker and its stated native controls. The construction supplies exclusion/certificate information only.
