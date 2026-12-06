# The split second band and an exact cross-band collision

Fixed draft inputs:
[#3569 at d60451eee997c05a936afb636c46af5f9a0eefb5](https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md)
and [#3577 at a296087f64ff52ee92965d4d769453b6de6835f3](https://github.com/Samsen879/a303656/blob/a296087f64ff52ee92965d4d769453b6de6835f3/analysis/jr6-shift10-first-band-triple/PROOF.md).
For even \(B\ge10\) use the actual \(M_B\) and the full matrix order
\(k=2\operatorname{lcm}(1,\ldots,B)\) of the original
\(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\).
Write \(j=kt\), \(t\ge0\), on full returns.
The original residuals are \(R_j=n_j-s=70u_j^2+4-s\),
where \(s=2,6,10\) and \((u_j,v_j)^T=T^j(1,1)^T\).
They are positive even at \(j=0\).

## 1. All split second-band shapes

Take \(p\equiv3\bmod4\) prime, \((15/p)=1\), in the literal band
\(4B-1<p<8B-1\). Use either split coordinate of
\(\lambda=4+\sqrt{15}\), put \(N=(p-1)/2\), and write
\(h=\operatorname{ord}(\lambda^2\bmod p)\mid N\).
Here \(N\) is odd and \(2B<N<4B\).
When \(h\mid k\), \(\lambda^j=\pm1\bmod p\) at every return and
\(R_j\equiv74-s\not\equiv0\bmod p\). Thus a witness needs a missing
prime power \(>B\) in \(h\). Two such powers would exceed \(B^2>4B\).

For \(q\) the missing prime, let \(Q=q^a\) be its full power in \(N\).
Then \(Q>B\) and \(N/Q\) is either 1 or 3. If \(q=3\), maximality
forces \(N=3^a\). In this case \(h/\gcd(h,k)\) is at most 9,
and if nontrivial it is 3 or 9, since \(h<4B\).
If a full return hits a hard residual, the trace product below implies
\(p\mid K_{s,3}\) or \(K_{s,9}\), respectively.
The replay proves the complete factorizations of these six fixed integers.
None has an inert prime factor of form \(2\cdot3^a+1\).
This excludes the split cubic-power exception without assuming anything
from an unavailable prime search or from a nonsplit classification.

Hence \(q\ge5\), \(Q/q<B\), and \(h\) must contain \(Q\).
The shape list, with the literal band retained in both rows, is

| Prime | Range forced for \(Q\) | Possible \(h\) |
| --- | --- | --- |
| \(p=2Q+1\) | \(2B<Q<4B\) | \(Q\) |
| \(p=6Q+1\) | \(B<Q<4B/3\) | \(Q,\ 3Q\) |

In both rows \(h/\gcd(h,k)=q\). The cofactor 3, when present,
is already in the native order. For \(a=1\) the full \(q\)-part
of \(h\) is automatic in both rows: otherwise \(h\mid3\) so
\(\lambda^3=\pm1\), forcing \(488=\lambda^3+\lambda^{-3}\equiv
\pm2\bmod p\), whose prime divisors in the two differences are
at most 7.

## 2. Exact native phases and depth

With \(Y_j=\lambda^{2j+1}\), the original quadratic identity gives
\(R_j=18-s+7(Y_j+Y_j^{-1})\).
Let \(\beta,\beta^{-1}\) be its reciprocal trace roots, and define
\[
 c_0=2,\quad c_1=s-18,\quad c_{r+2}=(s-18)c_{r+1}-49c_r,\qquad
 K_{s,m}=c_m-7^m(\lambda^m+\lambda^{-m}).
\]
The roots are \((-8\pm\sqrt{15})/7\), \((-6\pm\sqrt{-13})/7\),
and \((-4\pm\sqrt{-33})/7\) in shift order. In any splitting field,
\[
 K_{s,m}=-7^m\lambda^m
      \big((\beta/\lambda)^m-1\big)
      \big((\beta^{-1}/\lambda)^m-1\big).
\]
Since \(Y_{kt}\) runs exactly over \(\lambda\mu_q\), \(p\mid K_{s,q}\)
is the exact scalar test (and likewise with \(m=3,9\) in the excluded
case above). The accessible group recovers an actual return phase:
if an unrestricted root has index \(a_0\bmod h\), with
\(g=\gcd(k,h)\), require \(g\mid a_0\) and solve
\[
 t\equiv (a_0/g)(k/g)^{-1}\pmod q .
\]
There are two accessible roots when \(h=q\) and the gate passes,
because this coset is inversion-stable. If \(h>q\), there is only
one: a second would put \(\lambda^{-2}\) in \(\mu_q\).

Write \(\lambda^h=x_h+y_h\sqrt{15}\), \(w=v_p(y_h)\),
and \(b=v_p(K_{s,q})\). The integer \(K_{s,q}\) is nonzero:
for \(s=2\), \(q\) is odd and both unscaled real trace roots are
negative; for \(s=6,10\), they have complex modulus one after
division by 7, whereas \(\lambda^q+\lambda^{-q}>2\).
When the gate passes the depths on each accessible phase are

| Case | Attainable depths |
| --- | --- |
| \(h>q,\ b<w\) | only \(b\) |
| \(h>q,\ b\ge w\) | all depths \(\ge w\) |
| \(h=q,\ b<2w\) | only \(b/2\), with \(b\) even |
| \(h=q,\ b\ge2w\) | all depths \(\ge w\) |

In the hit coordinate lift the roots by their unit derivatives,
and use \(\lambda^{2h}-1=2\lambda^h\sqrt{15}\,y_h\).
Since \(h\mid jq\), \(Y_j^q\equiv\lambda^q\bmod p^w\);
truncated root depth is \(\min(w,v_p((\beta/\lambda)^q-1))\),
using the appropriate inverse if needed. This follows by
factoring the residual, whose other root is a unit away, and
because taking \(q\)-th powers preserves the difference
valuation of units agreeing mod \(p\).
If \(h=q\), then \(\lambda^q\equiv\pm1\bmod p^w\) and
the two truncated depths agree by inversion. The product
identity gives the frozen rows of the table.
On a lifting phase the index step is \(kq\). For two phase
parameters \(z,z'\), the difference of residuals has valuation
\(w+v_p(z-z')\), by binomial lifting in
\(7(Y_j-Y_{j'})(1-(Y_jY_{j'})^{-1})\); the final factor is a unit.
Hence the normalized digits are bijective mod every \(p^r\).
Depth \(d\ge w\) can be locked by a congruence of \(t\) modulo
\(q p^{d+1-w}\); a frozen depth needs only \(q\).

For **\(p=6q+1\), \(a=1\)**, the distinct new scalar test can
be stated in the quotient of order 6. In addition to splitting
of the target field, \(\beta^q\) must equal \(\lambda^q\)
or its inverse. Equivalently, their characters of order 2
must agree and their characters of order 3 must either both
be trivial or both be nontrivial. Quadratic compatibility by
itself is insufficient, even with \(a=1\). For \(p=103\),
\(q=17\), \(B=14\), \(h=17\), the shift-2 ratio is square,
but \(\lambda^{17}=-1\), \(\beta^{17}=47\bmod103\), and
\(K_{2,17}\equiv35\); the cubic gate rejects this actual band.
In contrast \(B=40,\ p=283=6\cdot47+1,\ h=141\) gives
a genuine shift-10 depth-one native return with digit 122.
These are fixed arithmetic controls.

## 3. Cross-band compatibility and real prescribed-depth failure

A first-band scalar order is \(Q_F=q_F^{a_F}\in(B,2B)\)
at \(p_F=2Q_F+1\). Its \(q_F=3\) case is excluded by the
same independently verified \(K_3\) products.
There is **no shared order prime** with the split second band.
For its cofactor-1 row, \(Q>2B\) and a higher power of
\(q_F\ge5\) already exceeds \(4B\).
In the cofactor-3 row a shared \(q\) would give the same \(Q\),
since both powers lie in \((B,2B)\).
But first-band primality forces \(Q\equiv2\bmod3\), so
\((3/p_F)=1\) and splitting at 15 implies \(Q\equiv0,4\bmod5\).
For \(p=6Q+1\), one has \((3/p)=-1\), so splitting requires
\(Q\equiv1,2\bmod5\), a contradiction.
The two split second-band rows have distinct order primes
by the same power-ratio argument. A nonsplit second-band shape
\(p_N=4Q_N-1,\ B<Q_N<2B\) is separated from the cofactor-1
row by range, and from the cofactor-3 row by its own elementary
condition \(Q_N\equiv0,3\bmod5\) if \(q_N\ne3\).
No nonsplit lifting conclusion is needed for these checks.

Nevertheless a **witness prime can equal an order prime**.
Apart from disjoint locks, the only interaction involving
a split second-band row is \(p_F=q_S\) in its cofactor-1 row.
Indeed \(p_F>2B-1\), while all other order primes are below
\(2B\); second-band witness primes exceed all order primes.
In this collision \(a_S=1\) and \(p_S=2p_F+1\).
The chosen first-band depth may impose \(t\bmod p_F^{r_F}\)
and the second root locks \(t\bmod p_F\).
Generalized CRT is therefore exactly a test on this common
digit, or equivalently on \(j\bmod p_F\) since \(p_F\nmid k\).

For a frozen odd first depth there is no extra digit.
On a lifting first phase let \(d_0\bmod p_F\) be the
unique \(j\)-digit where depth reaches \(w_F+1\).
To request depth exactly \(w_F\), avoid \(d_0\); to
request any larger depth, require \(d_0\), after which
the higher digits are free for the first lift.
Both second-band inverse phases have identical attainable
depth sets, since \(h_S=q_S\).
Consequently if \(w_F\) is odd and depth is free one can
always take \(w_F\) and choose the second root avoiding
the single bad digit. If \(w_F\) is even and the first
phase reaches \(w_F\), attaining odd depth instead
requires the digit match. These are exact conditional
claims about choices of actual witnesses.

**A genuine prescribed-depth obstruction.** At \(B=122\)
take first-band 359 for shift 2, with scalar order 179,
and split second-band 719 for shift 10, with scalar order 359.
On the original first roots \(8,170\bmod179\) the
bad digits mod 359 are \(303,55\), respectively.
The second scalar roots impose \(j\equiv9,349\bmod359\).
The sets are disjoint. Exact shift-2 depth 3 is attained
individually on this actual \(M_B\), at \(j/k=9885800\),
but cannot coexist with any 719 hit for shift 10.
There is nevertheless a same-return \((1,1)\) control
at \(j/k=40924042\), with unit digits 293 and 301.
Thus this countercontrol obstructs a prescribed depth,
not simultaneous odd depth for this pair.

Run `python3 -I -O -B replay.py | cmp - REPLAY.txt`.
The script verifies the exact trace factorizations, the cubic
failure, the cofactor-3 witness, the actual native modulus
and both depth controls. No new Hall rows or prime-existence
assertions are used. All conclusions are for the selected
hard shifts and the named bands, not the full original menu.
