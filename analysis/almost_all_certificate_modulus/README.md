**The least deterministic CRT certificate modulus has a growing lower bound for almost all actual endpoint shifts.** Put
\[
\mathcal H=\{3^c+5^d:c,d\ge0\},\qquad
L=\log X,\quad \ell=\log\log X,
\]
and let \(M_*(H)\) be the least modulus of a residue class whose local two-square tests admit \(H\) and exclude every distinct lower shift. The modulus may use arbitrary dyadic depth and arbitrary odd prime-power depths. Then
\[
\boxed{\displaystyle
\#\{H\in\mathcal H:H\le X,\ M_*(H)\le B\}
\ll
L+\frac{B^{3/2}}
{\sqrt{\log(2B)}\,\sqrt\ell\,(\log\ell)^{3/2}}
+B^{5/4}.}
\]
In particular, for every \(B(X)=o\!\left(L^{4/3}\ell^{2/3}\log\ell\right)\), all but a vanishing fraction of the distinct shifts \(H\le X\) have \(M_*(H)>B(X)\).

The new step is to count a requirement inside each fixed small-prime CRT class. If its first admitted shift is below the proposed endpoint, a larger prime must reject that particular shift. This saves a factor \(Z\log Z\) over counting all residue classes, where \(Z\) is the small-prime cutoff.

## Proof

**Effective moduli.** Split odd primes impose no local two-square constraint, since a square root of \(-1\) modulo \(p^e\) gives coordinates for any residue. At an inert prime, odd depth pulls back from the preceding even depth. Thus a least certificate modulus has the form \(2^a m^2\), with every prime factor of \(m\) inert. The dyadic test keeps zero and the last unresolved odd bit, and otherwise requires the odd part to be \(1\bmod4\). A finite certificate always exists, by giving each lower shift a fresh inert prime that separates it from \(H\).

**A small admitted shift for every successful small-prime class.** Consider any class whose primes are at most \(Z\), with arbitrary depths. Suppose it admits an actual \(3^c+5^d\). Set
\[
D_0=\operatorname{lcm}\bigl(2,\{p-1:p\text{ is an odd prime of the class}\}\bigr),
\qquad s_p=v_p(5^{D_0}-1),\qquad J=\prod_p p^{s_p}.
\]
Reduce \(c\) while keeping \(3^c\bmod J\). The eventual period is at most \(J\), with transient \(s_3\) when 3 occurs in the class. Reduce \(d\) modulo \(D_0\) as well. The resulting label has the original residual digits through \(\min(e_p,s_p)\) at every prime.

Vary the second exponent by \(D_0t\). Binomial lifting makes the next two digits of \(5^{d+D_0t}\) range over all \(p^2\) possibilities as \(t\bmod p^2\) varies, independently across primes. These two digits suffice:

- At an inert prime, an already nonzero residual has a fixed legal valuation. If the residual is zero through \(s_p\), choose the first possible even valuation using the next two digits. If the precision ends first, zero at that precision is legal.
- At 2, a valuation at most \(s_2-2\) already has both odd-part bits fixed. A valuation \(s_2-1\) needs one bit repair. A zero prefix can be lifted to valuation \(s_2\) with odd part \(1\bmod4\) using two digits.

CRT therefore gives an admitted label with exponents bounded by \(s_3+J\) and \(D_0\prod_{p\le Z}p^2\). For odd \(p\), lifting gives
\[
s_p\log p
\le (p-1)\log 5+v_p(D_0)\log p.
\]
At 2 use \(s_2=2+v_2(D_0)\). With \(\log D_0=O(Z)\) and \(\sum_{p\le Z}p=O(Z^2/\log Z)\), the label is at most
\[
T_Z=\exp\!\exp\!\bigl(O(Z^2/\log Z)\bigr).
\]
The bound is independent of the original row depths.

**Count the forced large-prime rejection.** For a fixed modulus \(M=2^a m^2\), split off its prime powers at primes \(\le Z\). Fix one class on this small part. If a completion has first admitted shift \(H>T_Z\), the small class admits \(H\) and thus has a first admitted shift \(h_0\le T_Z\). The label \(h_0\) depends only on the small class. A larger prime must reject it, requiring \(n\equiv h_0\pmod p\). Exactly a \(1/p\) fraction of the completions of the fixed small class have that residue. Hence the number of complete classes with first shift above \(T_Z\) is at most
\[
M\sum_{\substack{p\mid m\\p>Z}}\frac1p .
\]
Each complete class supplies at most one first shift. This counts possible endpoints even when they have many different certificates.

**Sum over moduli.** Write \(A(Y)\) for the count of inert-supported integers up to \(Y\). The bound
\[
A(Y)\ll Y/\sqrt{\log(2Y)}
\]
follows from the Euler-product bound \(\sum_{m\le Y,\ m\text{ inert-supported}}1/m\ll\sqrt{\log(2Y)}\). Indeed, expand \(\log m=\sum_{p^k\mid m}\log p\) and apply \(\sum_{p^k\le u}\log p\ll u\). This bounds the log-weighted count by \(O(Y\sqrt{\log(2Y)})\), and splitting at \(\sqrt Y\) removes the log weight. The Euler-product estimate uses prime Mertens in the class \(3\bmod4\). [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)

For \(Y=(B/2^a)^{1/2}\), the contribution before the factor \(2^a\) is at most
\[
Y^2\sum_{Z<p\le Y}\frac{A(Y/p)}p
\ll
\frac{Y^3}{\sqrt{\log(2Y)}\,Z\log Z}+Y^{5/2}.
\]
For \(p\le\sqrt Y\) use the bound on \(A\) and \(\sum_{p>Z}p^{-2}\ll1/(Z\log Z)\). For \(p>\sqrt Y\), use \(A(Y/p)\le Y/p\). Summing in \(a\), the range \(2^a\le B^{1/2}\) preserves the first denominator up to constants. The other \(a\)'s contribute \(O(B^{5/4})\) even if every residue is counted. Thus the number of endpoints above \(T_Z\) with \(M_*(H)\le B\) is
\[
\ll \frac{B^{3/2}}{\sqrt{\log(2B)}\,Z\log Z}+B^{5/4}.
\]

Take \(Z\) a sufficiently small constant times \(\sqrt{\ell\log\ell}\). Then \(T_Z\le\exp(\sqrt L)\), which leaves only \(O(L)\) smaller endpoint shifts to count separately. This gives the stated bound. The denominator for the vanishing-fraction assertion is \(\Theta(L^2)\) distinct endpoints. A matching lower count follows by taking \(X^{1/4}\le3^c\le X^{1/2}\) and \(5^d\le X^{1/8}\). The resulting sums lie in disjoint intervals for distinct \(c\), and are distinct within each interval.

This is a lower bound on the **optimum certificate modulus**. It does not impose a lower bound of the same size on the first actual witness beyond its trivial height constraint \(n\ge H\). A certificate class supports constructed targets \(H+x^2+y^2\) by CRT on square coordinates. The prescribed-target problem is separate.

## Native controls and replay

- A true endpoint class with depths \((17,12,8)\) at \((2,3,7)\) and exponents \((1000,20000)\) admits the strictly earlier label with exponents \((16,8594)\).
- The census checks 45 effective moduli through 1600 on actual shifts through 600. It finds 462 instances where the first shift moves strictly upward upon adding the large-prime rows, and verifies the count bound in each fixed small-prime class.
- An independent literal enumeration of square sums modulo **every integer modulus through 288** gives \(M_*(14)=288\), attained in class zero. The true target is \(288=14+7^2+15^2\), with all five lower shifts excluded.


## Replay

Run `python count102.py`. The theorem counts distinct endpoints by least CRT certificate modulus. It does not lower-bound the size of the first actual witness in the same way.
