# Directed physical equal-shift bounds for the frozen class-8 score

Use \(X=2^{2048}+3/4\) and the original cuts \((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), with \(W=U-L\) and \(J=8\bmod60\).
The eligible labels are \((c,d)\ge0\) with \(s=3^c+5^d\le U\), counted
by \(N\). Let \(r(k)=\#\{(a,b):0\le a\le b,\ a^2+b^2=k\}\), including
\(r(0)=1\) and \(r(k)=0\) for \(k<0\).
The phase weights \(v_x>0\) are the exact frozen rational ones.
The two labels of shift \(28\) retain their original phases \(28,52\).

For a given numerical shift \(s\), write \(m_s\) for its label multiplicity
and \(V_s\) for the sum of the weights of those labels. The grouped
coefficients of its physical diagonal, for the square drop \(D\),
negative unweighted moment \(Z\), and negative weighted moment \(V\), are
\[
 c_D(s)=m_s^2-V_s^2,\qquad
 c_Z(s)=-m_s^2,\qquad
 c_V(s)=-V_s^2.
\]
These are exact ordered-label contractions. They act on the same
nonnegative count \(\sum_{L<n\le U,\ n\in J}r(n-s)^2\).
For a directed lower bound take the adverse coefficient
\(w(s)=(-c(s))_+\) after grouping. The exact zero atom, when
\(L<s\le U,\ s\in J\), still carries the full \(c(s)\).
In particular \(c_V=c_D+c_Z\), so the combined moment can use
the direct \(V\) diagonal budget while retaining separately
certified unequal-shift budgets for \(D\) and \(Z\).
The pointwise difference
\[
 (-c_D)_++(-c_Z)_+-(-c_V)_+=(m_s^2-V_s^2)_+
\]
explains the saving from the direct weighted diagonal allowance.

## Exact parity and inert-prime reduction

All original shifts are even. Put \(d_2=4\) when \(s\equiv8\bmod4\)
and \(d_2=2\) otherwise, so every candidate \(k=n-s\) is a multiple
of \(d_2\). The map \((a,b)\mapsto (b-a,b+a)\) is a canonical bijection
from norm \(q\) to norm \(2q\). For the inverse, an even norm forces the
two coordinates to have the same parity. This also gives \(r(4q)=r(q)\).
Writing \(k=d_2 u\), the original mark is
\[
 u\equiv j_0=(8-s)/d_2\pmod{M_0},\qquad M_0=60/d_2.
\]
If \(j_0\equiv0\bmod3\), every representation in that class has both
coordinates divisible by 3. Divide \(u\) by 9 using \(r(9z)=r(z)\).
The resulting total scale is \(d=9d_2\), modulus \(M=M_0/3\), and
residue \(j=(j_0/3)3^{-1}\bmod M\). In the other case use
\(d=d_2,\ M=M_0,\ j=j_0\). This preserves the odd mark when
\(d_2=2\). Here \(d\mid360\), and the reductions and marks depend only
on the actual shift modulo 360. The replay uses the representative
of \(j_0\bmod M_0\), which gives the same reduced residue.
Representability of multiples of 5 is retained in the residue
calculation.

For each shift, put
\[
 X_1=\max(0,\lfloor(L-s)/d\rfloor),\qquad X_2=\lfloor(U-s)/d\rfloor .
\]
Then the physical positive diagonal is exactly
\(\sum_{X_1<k\le X_2,\ k\equiv j\ (M)}r(k)^2\).
The formula applies when the physical cuts are empty after the
reduction. The original value \(k=0\) is handled at its exact
integer endpoint separately.

## An elementary residue-specific bound for the positive diagonal

Let \(a(n)\) for \(n\ge1\) be one fourth of the count of signed ordered
representations of \(n\) by two squares. The Gaussian integers are
Euclidean for the norm (round the two coordinates of the quotient),
hence have unique factorization. The prime \(2\) ramifies through
\(1+i\), primes \(p\equiv1\bmod4\) split, and primes \(p\equiv3\bmod4\)
are inert. For the splitting assertion, \(-1\) has a square root
mod \(p\equiv1\bmod4\) by Wilson's theorem, so \(p\) divides a
product \((u+i)(u-i)\) without dividing a factor in \(\mathbb Z[i]\).
An irreducible \(p\) would be prime, and its nonunit proper factors
must have norm \(p\). For \(p\equiv3\bmod4\), irreducibility follows
from the absence of a square root of \(-1\bmod p\), since a proper
factor would have norm \(p\). The units give precisely the factor four.
It follows that \(a=\mathbf1*\chi_4\), using the sign character
modulo 4 with value zero on even inputs. On each prime power, its
values are \(1\) at 2, \(e+1\) at split primes and \(1,0\) at even
and odd inert exponents. Thus
\[
 a(n)^2\le (a*a)(n).
\]
At a split prime this is \((e+1)^2\le\binom{e+3}{3}\).
At 2 the convolution has value \(e+1\).
At inert primes the convolution vanishes for odd \(e\) and has
value \(1+e/2\) for even \(e\). Multiplicativity proves it globally.

The exact canonical correction is
\[
 r(n)=\tfrac12(a(n)+\epsilon(n)),\qquad
 \epsilon(n)=\mathbf1_{n\ {\rm square}}+\mathbf1_{n\ {\rm twice\ a\ square}}
 \quad(n>0).
\]
This comes from the eight signed ordered variants off the axes
and diagonals, and four variants on each of those boundaries.
The flags are disjoint at positive \(n\). Discarding these
flags would already fail at \(n=1\).

For a modulus \(M\), write
\(\rho_b=M^{-2}\#\{(x,y)\bmod M:x^2+y^2\equiv b\}\), and
\(A_b(t)=\sum_{1\le n\le t,\ n\equiv b\ (M)}a(n)\).
For \(\mu=\pi/4\) a disk calculation gives
\[
 |A_b(t)-\mu\rho_b t|
 \le 4M\rho_b\sqrt t+M^2\rho_b+\tfrac14\mathbf1_{b=0}
 \qquad(t\ge0).
\]
Indeed in each coordinate coset tile by \(M\)-squares centered at
the coset points. The area of the radius-\(M\) neighborhood of
the circle of radius \(\sqrt t\) is at most \(4\pi M\sqrt t+\pi M^2\).
This holds also when the inner radius is negative, by discarding
the inner disk. Divide by \(M^2\), sum the cosets, divide by four
and remove the origin. The constants use \(\pi<4\).
In particular \(A(t)=\sum_{n\le t}a(n)\le7t\) for \(t\ge1\)
by \(M=1\).

Let \(\mu_+\) be the rational upper bound for \(\pi/4\) from the
arctangent series in the pinned first-moment inputs. For
\(U\ge2\), obtain a rational bound \(H_b(U)\) for
\(\sum_{u\le\sqrt U,\ u\equiv b\ (M)}a(u)/u\) as follows.
Sieve \(a\) up to \(B=2^{16}\) and take an upper rounded sum
\(\overline H_b(B)\), rounding each summand up to the next
multiple of \(2^{-32}\) when necessary.
If \(\sqrt U\le B\), this upper prefix is sufficient.
Otherwise put
\[
 H_b(U)=\overline H_b(B)
   +\mu_+\rho_b\tfrac7{10}\bigl(\tfrac12\lceil\log_2 U\rceil-16\bigr)
   +\frac{12M\rho_b}{\sqrt B}
   +\frac{2M^2\rho_b+\tfrac12\mathbf1_{b=0}}B .
\]
To see the last two terms, apply Abel summation on \((B,Y]\),
\(Y=\sqrt U\), with
\(A_b(t)=\mu\rho_b t+E_b(t)\) and \(|E_b(t)|\le D\sqrt t+C\).
The error is at most \(3D/\sqrt B+2C/B\) by integrating the same
bound divided by \(t^2\) and using the two endpoints.
The analytic length uses \(\log2<7/10\), which follows by
summing the first four terms of the series for \(e^{7/10}\).

For an interval \(0\le X_1\le X_2\le U\), every product \(uv\) in it
has \(u\le\sqrt{X_2}\) or \(v\le\sqrt{X_2}\). By positivity its
marked convolution count is bounded using twice the former case.
For a fixed \(u\), the inner interval \(X_1/u<v\le X_2/u\) has
\(uv\equiv j\bmod M\). Its main term is
\(\mu(X_2-X_1)u^{-1}\sum_{d:ud\equiv j}\rho_d\), and its discrepancy
is at most \(8M\sqrt{X_2/u}+2M^2+1\).
Indeed the residue densities of the inner classes sum to at most
1, and at most one origin term occurs in each endpoint.
From \(A(t)\le7t\) and Abel summation,
\(\sum_{u\le\sqrt{X_2}}a(u)/\sqrt u\le14X_2^{1/4}\).
The resulting slope for the canonical square bound is
\[
 C_{M,j}(U)=\frac{\mu_+}{2}\sum_{bd\equiv j\ (M)}H_b(U)\rho_d.
\]
The factor \(1/2\) is twice the hyperbola count divided by four
for \(a(n)^2/4\).

There are at most \(2\sqrt U\) flagged square or twice-square
values. At their locations the excess over \(a(n)^2/4\) is
\(a(n)/2+1/4\). We use
\(\tau(n)\le2^{24}n^{1/3}\) and \(a(n)\le\tau(n)\).
The divisor bound follows at \(p\ge8\) from \(e+1\le2^e\le p^{e/3}\).
For \(p=2,3,5,7\), the factor \((e+1)p^{-e/3}\) is bounded by
\((1-p^{-1/3})^{-2}<36<64\); multiply the four factors.

Putting these bounds together, let \(R=\lceil\sqrt U\rceil\),
\(P=\lceil U^{3/4}\rceil\), and \(A_*=2^{24}\lceil U^{1/3}\rceil\).
We have the explicit uniform directed inequality
\[
 \sum_{\substack{X_1<k\le X_2\\ k\equiv j\ (M)}} r(k)^2
 \le C_{M,j}(U)(X_2-X_1)+
            56 M P+\tfrac72(2M^2+1)R+(A_*+\tfrac12)R .
\]
The interval length here is the actual reduced difference of the
two integer endpoints. The proof applies whenever \(X_2=0\)
as the left side then vanishes.
The main coefficient is a positive convolution upper bound.
The claimed result is a directed cap, with no use of a conjectural
or unpriced classwise leading term.

## Exact label aggregation and budget

For each cut, \(\sum_{s\ {\rm eligible}} w(s)(X_2-X_1)\) and the
adverse count \(\sum_s w(s)\) are computed separately by the reduced
norm mark. Start with each original singleton label. In a fixed
row \(c\), split \(d=0\) from the six positive \(d\)-classes modulo 6.
Each class has fixed actual shift mod 360 and fixed phase. The
admissible powers along it form a prefix, permitting exact counts
and shift sums by bisection. If a group has count \(b\), shift sum
\(S\) and representative \(z\bmod360\), its sum over shifts at most
an endpoint \(C\) of \(\lfloor(C-s)/d\rfloor\) is
\[
 b\lfloor(C-z)/d\rfloor-(S-bz)/d .
\]
Use the two actual endpoints. Then replace the singleton entries
at every repeated numerical shift by its grouped \(m_s,V_s\)
entry before multiplying by the slope and remainder caps.

The repeat enumeration is exhaustive with no scan over the
represented integers. Order a putative collision by \(c<c'\)
and \(d>d'\), and put \(h=d-d'\). Its equation forces
\[
 c=v_3(5^h-1),\qquad 3^{c'-c}=1+5^{d'}(5^h-1)/3^c .
\]
Test the right-hand side against the bounded table of powers of 3.
Eligibility and original exponent bounds are checked exactly.
On both large cuts this finds one distinct-label collision,
\((1,2),(3,0)\) at \(s=28\). Self-pairs remain counted for every
eligible label. The zero-norm terms are summed separately using
\(L<s\le U\) and \(s\bmod60=8\), including the same grouped
replacement.

The weighted main and remainder caps, less the signed exact zero
term, are divided by the original \(W N^2\). With the quantities
so normalized the physical diagonal is at least the negative of
the resulting allowance. No halved width is substituted in the
denominator.

## Comparison at the original numerical scale

The initial cut has \(N=1141715,\ W=2^{2048}\). The dyadic cut
has \(N=1141719,\ W=2^{2048}+1\).
The following numbers are rounded outwards for the repeat
and prefix bounds. The first line describes a signed difference
of first moments, whose units differ from the second-moment costs.

| Item | Initial cut | Dyadic cut |
|---|---:|---:|
| Weighted first moment minus its limit | between \(-1.116\cdot10^{-5}\) and \(-1.115\cdot10^{-5}\) | between \(3.437\cdot10^{-6}\) and \(3.438\cdot10^{-6}\) |
| Directed square-drop prefix loss | \(<1.553\cdot10^{-6}\) | \(<3.704\cdot10^{-7}\) |
| Previous square-drop diagonal allowance | \(<0.002744\) | \(<0.005493\) |
| New square-drop diagonal allowance | \(<3.468\cdot10^{-7}\) | \(<3.478\cdot10^{-7}\) |
| New unweighted diagonal allowance | \(<2.437\cdot10^{-6}\) | \(<2.444\cdot10^{-6}\) |
| Direct weighted diagonal allowance | \(<2.677\cdot10^{-6}\) | \(<2.685\cdot10^{-6}\) |
| Extra finite square-drop signed-tail allowance | \(<0.000797407\) | \(<0.000797533\) |
| Unequal-shift analytic allowance for the square drop | \(\le1.333108930\cdot10^{-14}\) | \(\le5.261015298\cdot10^{-14}\) |

The first, prefix and tail line items come from the pinned
finite-prefix replay. The analytic line comes from the
conductor-average replay. The finite tail is a surcharge beyond
the limiting tail allowance already priced in the square-drop
margin. The new diagonal proof leaves that surcharge separate.
The repeat caps fit comfortably within the margin
\(0.000031255556441\) to \(0.000031255556442\), while the available
finite tail allowance exceeds it. A finite support onset remains
open.

## Exact controls and cold replay

The verifier checks the divisor convolution and canonical flags
through \(512\) by direct arithmetic. It also checks the mod-30
harmonic bound beyond the short head, through \(131072\).
It enumerates actual
canonical diagonal contributions on the native initial and
dyadic cuts with \(X=188+3/4\) and \(X=94+1/4\).
The occurrence at \(n=188\) is tested as an included upper endpoint
and an excluded lower endpoint. Positive marked examples are
\((s,n)=(6,8)\) for the odd mark after halving,
\((8,188)\) for the inert reduction by \(36\), and
\((28,68)\) for both labels of shift \(28\).
The zero atom at \(s=n=8\) is checked exactly.
Direct label listing on these small windows verifies all
multiplicities and the grouped floor sums.

Run **python3 -B verify.py** with Python 3.10 or later and compare
with **ROOT_REPLAY.txt**. The replay sieves only the short
one-dimensional harmonic heads up to \(2^{16}\), plus the stated
native fixtures. At the large cuts it only uses the power lists
and the grouped label arithmetic.
