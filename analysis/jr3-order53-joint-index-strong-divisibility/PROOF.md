# Strong divisibility for the order-53 joint index

Fix \(m=53\) and the required 211-arm phase \(A=1593\).
It combines \(42\bmod47\) at 283 with \(3\bmod53\) at 211.
Use the quadratic ring \(\mathcal R=\mathbb Z[W]/(W^2+96W+3084)\)
and the same primitive element \(F\) as in the
[quadratic-intersection proof](https://github.com/Samsen879/a303656/blob/813ef2e0d9f12e5ce14ee7aa9a46aa861dd3e730/analysis/jr3-supported-arms-quadratic-intersection/PROOF.md).
For the trace polynomials \(V_j\), with
\(V_j(t+t^{-1})=t^j+t^{-j}\), one has
\[
 F=7^{26}\left(1+\sum_{j=1}^{26}V_j(W/7)\right)=a+bW,\qquad
 V=\operatorname{Norm}(F)=a^2-96ab+3084b^2>0 .
\]
The replay computes \(V\) and \(\gcd(b,V)=\gcd(7,V)=1\).
Consequently \(w_0=-a/b\bmod V\) is a root of the quadratic
modulo \(V\), and evaluation identifies
\(\mathcal R/F\mathcal R\) with \(\mathbb Z/V\mathbb Z\).
The two rings have the same size \(V\), and evaluation is
surjective. In particular the primitive and phase conditions
continue to use the same root at every prime of the quotient.

Let \(K_0=W,\ K_1=63W+96,\ K_{i+1}=62K_i-K_{i-1}\), and
let \(J=K_A(w_0)/7\bmod V\).
The earlier joint index therefore has the scalar form
\[
                 I(E)=\gcd\bigl(V,V_E(J)-2\bigr).
\tag{1}
\]
The factor \(7^E\) in its integral phase generator is a unit
modulo \(V\).

## Strong divisibility

For all positive integers \(m_1,m_2\),
\[
          \gcd(I(m_1),I(m_2))=I(\gcd(m_1,m_2)).
\tag{2}
\]
To see this, let \(d=\gcd(m_1,m_2)\), \(s=m_1/d\), \(t=m_2/d\).
Write \(L_j(X)=(V_j(X)-2)/(X-2)\).
The polynomials \(L_s,L_t\) have unit resultant over \(\mathbb Z\).
Over an algebraic closure of any residue field, a common root
\(x\ne2\) would give \(z+z^{-1}=x\) with \(z^s=z^t=1\);
coprimality forces \(z=1\) and \(x=2\).
At \(x=2\) their values are \(s^2,t^2\), by differentiating the
recurrence for \(V_j\), and cannot both vanish in any characteristic.
The same argument excludes a common root in characteristic zero.
This proves the resultant claim, including when one quotient is 1.
Now \(V_{jd}(X)=V_j(V_d(X))\). Substituting \(V_d(X)\) in the
integral Bézout identity shows that
\(V_{m_1}(X)-2\) and \(V_{m_2}(X)-2\) generate the ideal
\((V_d(X)-2)\). Evaluating modulo \(V\) gives (2).

For each prime \(q\mid V\), take a root \(z_q\) of
\(z^2-Jz+1\) over \(\mathbb F_{q^2}\), and let \(r_q\) be its
multiplicative order. The other root is its inverse, so the order
is well defined. The order divides \(q-1\) in the split case
or \(q+1\) when Frobenius exchanges the roots.
A repeated root lies in \(\mathbb F_q\) and gives order 1 or 2.
Hence \(r_q\le V+1\), and
\[
                     q\mid I(E)\iff r_q\mid E.
\tag{3}
\]
In particular one can saturate a set of allowed small prime
factors by a single exponent evaluation.

## An infinite excluded class and genuine ambient exponents

Here \(\operatorname{bitlength}(V+1)=301\).
The replay confirms \(I(460)=1\) and the single saturation
\[
                         I(230^{301})=1,\qquad 230=2\cdot5\cdot23.
\tag{4}
\]
It follows that \(I(E)=1\) for **every** \(E>0\) whose prime
factors are in \(\{2,5,23\}\) or exceed \(V+1\).
Indeed, if \(q\mid I(E)\), then the factors of \(r_q\) must
all be in \(\{2,5,23\}\) by (3) and the bound on \(r_q\).
Their exponents are at most 301, so \(r_q\mid230^{301}\),
contradicting (4). This includes all multiples \(460u\) with
every prime factor of \(u\) greater than \(V+1\).

The latter class contains infinitely many genuine reduced
exponents for every prescribed \(b_0=v_{47}(p+1)\ge0\) and
\(c_0=v_{53}(p+1)\ge1\). To prove this, use
\[
 p\equiv3\pmod 8,\qquad p\equiv4\pmod{25},\qquad
 p\equiv22\pmod{23^2}.
\]
At 47 impose \(p\equiv1\pmod{47}\) if \(b_0=0\), or impose
\(p\equiv47^{b_0}-1\pmod{47^{b_0+1}}\) otherwise.
At 53 impose \(p\equiv53^{c_0}-1\pmod{53^{c_0+1}}\).
At each other odd prime at most \(V+1\), impose \(p\equiv1\).
These unit residues specify a reduced arithmetic progression,
so there are infinitely many primes in it.
[Dirichlet's theorem](https://math.gordon.edu/ntic/ntic/section-primes-seqs.html)

For these primes \(p\equiv3\bmod4\), with
\((3/p)=-1,\ (5/p)=1,\ (-13/p)=-1\) by reciprocity.
Thus the common sign is \(\epsilon=-1\) and the ambient
order is \(N=p+1\). The specified valuations give exactly
\[
 E=\frac{p+1}{47^{b_0}53^{c_0}}=460u
\]
with every prime factor of \(u\) greater than \(V+1\).
The CRT product is left symbolic. The certificate uses two
index-one evaluations and no enumeration of the primes in
that product or progression. At this fixed primitive label,
only the finitely many prime divisors of \(V\) can supply
marks. The infinitude concerns the eligible ambient primes
and their excluded reduced exponents.

## A literal control for stripping the ambient order

At \(p=24379\) the actual ambient order is \(24380=53\cdot460\).
The replay finds \(I(24380)=24379\), while \(I(460)=1\).
At its primitive root \(W=15471\bmod24379\), the translated
mark has exact order \(12190=2\cdot5\cdot23\cdot53\).
Thus using the unstripped exponent creates a phase hit on the
primitive root which disappears at the actual reduced exponent.

For a native check, let \(\lambda^d=x_d+y_d\sqrt{15}\),
and use \(M=\operatorname{lcm}(y_d:d\in\mathcal D)\) with
\(\mathcal D=\{27,5,529,29,709,19,31,15467,89\}\).
The full order modulo each \(y_d\) is \(2d\):
the norm gives the return, monotonic \(y_v\) excludes \(0<v<d\),
and \(3y_d<x_d-1<4y_d\) excludes \(d\).
The actual order at \(M\) is therefore \(2381085861359521410\).
At \(j=26629339463765432027044231770\), the original residuals are
\(358493195\bmod24379^2\) at shift 6 and
\(34526\bmod283^2\) at shift 10, both exactly at depth one.
The forced shift-2 witness has \(R_2=11\bmod211\) at this return.
The 53-clock obstruction at the primitive mark precedes any
terminal-parity test. The theorem excludes the stated exponent
class for label 53; uniform coverage of the 211 arm remains open.

Run `python3 -I -B replay.py`. The standard-library replay
checks the cyclic quotient, the two index-one certificates,
the false unstripped hit, and the literal full-order control.
