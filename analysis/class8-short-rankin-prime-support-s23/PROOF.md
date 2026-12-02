# Short Rankin cutoff for the finite class-8 certificate

Use the original physical cuts \((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\) with denominator \(W=U-L\).
The original labels are \(\lambda=(c,d)\) with \(c,d\ge0\) and
\(s_\lambda=3^c+5^d\le U\). Write \(N\) for their count with
multiplicity. In particular the two labels of shift 28 keep their
distinct original phase marks. The frozen positive score, actual
preperiod marks, canonical norm count and support comparison are those
in the [pinned phase ledger](sources/PHASE_LEDGER_PROOF.md).

Put \(B=\lfloor\log_2 U\rfloor\), \(q=\lfloor\log_2 B\rfloor\).
The new argument prices only the reciprocal-divisor split for the
physical block \(q=23\). The pinned \(q\ge24\) certificate covers the
rest. Each endpoint is classified by its own \(U\), so the two cuts
may be in different blocks at the same real \(X\).

## 1. Rankin estimate with a prime-support bit budget

Let \(0<h\le U\) be the absolute difference of two unequal numerical
shifts, and assume \(2^{23}\le B<2^{24}\). Then \(h<2^{2^{24}}\).
Rankin's inequality with \(\alpha=1/8\) gives, for every integer \(T>0\),
\[
 \sum_{\substack{r\mid h\\r>T}} \frac1r
 \le T^{-1/8}\prod_{p\mid h}(1-p^{-7/8})^{-1}.
\]
It follows by multiplying each qualifying summand by
\((r/T)^{1/8}\ge1\), then extending to all prime powers of the distinct
primes dividing \(h\). Prime-power multiplicities require no additional
bound.

The primes \(2,3,5\) contribute a product at most
\((9/4)(5/3)(4/3)=5<2^3\). These single-prime bounds follow from
\(2^{-7/8}<5/9\), \(3^{-7/8}<2/5\), and \(5^{-7/8}<1/4\).
For \(p\ge7\) let \(x=p^{-7/8}<1/5\). Then
\[
 -\log_2(1-x)\le\frac{x}{(1-x)\ln 2}<\frac{15}{8}x.
\]
Here \(\ln2>2/3\) follows, for example, by the midpoint bound for the
strictly convex \(1/t\) on \([1,2]\).

Use \(J=21\) as a separate threshold for the prime support, and set
\(a=6/11\). Since \(2^{-7/8}<a\), each prime in
\([2^j,2^{j+1})\) contributes less than \(a^j\).
For \(2\le j<J\), price all integers at least 7 in this dyadic
interval coprime to six. If \(C(x)=\lfloor(x+5)/6\rfloor+
\lfloor(x+1)/6\rfloor\), their number is
\[
 c_j=C(2^{j+1}-1)-C(2^j-1)-\mathbf 1_{\{j=2\}} .
\]
The subtraction removes 5 already paid in the head.
At or above \(2^J\), if \(k\) distinct primes divide \(h\),
\[
 2^{Jk}\le \prod_{\substack{p\mid h\\p\ge2^J}}p\le h
   <2^{2^{24}},
 \qquad k\le\left\lfloor\frac{2^{24}-1}{J}\right\rfloor .
\]
This uses the product budget of the actual support, and holds
irrespective of how many small primes also divide \(h\). Consequently
\[
 \log_2\prod_{p\mid h}(1-p^{-7/8})^{-1}
 \le 3+\frac{15}{8}
       \left[\sum_{j=2}^{20}c_j(6/11)^j
          +\left\lfloor(2^{24}-1)/21\right\rfloor (6/11)^{21}\right]
 <42 .
\]
The terms in square brackets have respective directed upper values
\(18.261746269984537495\) and \(2.368265808975233052\).
The logarithm bound is below \(41.681272648049569773\).
These checks use only rational arithmetic on 19 dyadic bins.
In particular, with \(T=2^{560}\) the strict reciprocal tail is
bounded uniformly by \(2^{42-560/8}=2^{-28}\).

More generally the same estimate works for \(1\le h<2^M\) with
\(2^{24}\) replaced by an integer \(M\), and any integer \(J\ge3\).
It does not require a table of primes or any independence among
the prime divisors of \(h\).

## 2. Substitution in the signed finite ledger

Keep the prefix \(r\le4096\). The near range is the disjoint integer
range \(4096<r\le T\), and the far range is \(r>T\).
Let \(S\) be any of the three pinned scores, and \(E(S)=\max|S_{xy}|\).
Each unequal-shift divisor term has nonnegative scalar at most
\(3/(8r)\) and kernel at most 2. The positive-length availability control uses
\[
 {\cal A}_{L,U}(s,t)=
 \frac{(U-\max(s,t))_+-(L-\max(s,t))_+}{W}\in[0,1].
\]
The far-loss argument uses only that the pinned multiplier lies in [0,1]; the discrete convention that includes the zero endpoint also has this property. No change to the pinned prefix or endpoint accounting is made. Thus the absolute far loss per ordered pair is bounded by
\((3/4)E(S)2^{-28}\). The same bound applies after averaging over
original ordered pairs with denominator \(N^2\). In particular the
replacement applies to the signed drop, the negative unweighted
energy and the negative weighted energy carried by the finite
comparator.

For the near range use the pinned phase-resolved harmonic coefficient
with its actual transient marks. In the notation of the phase ledger
and the adaptive input, for each divisor type \(\tau=(b,i,k)\) the
coefficient is
\[
 c_\tau\left[\frac{1/8+11/B}{B}\sum_y M_{\tau,y}
                       +\frac{10 T_\tau}{B^2}\right].
\]
Here \(T_\tau\) is the transient endpoint height, distinct from the
new cutoff \(T\). Multiply by the pinned type-specific reciprocal
bound with exponent 560 in place of 3075. This is legitimate for
the whole block by the same partial summation over exact divisor
types. The full order envelopes over \(r>4096\) still dominate
their restriction to \(r\le T\). All first-moment, prefix, physical
repeat and unequal-shift analytic allowances are inherited, and the
replay checks that the signed order cost is identical for every score.
The two changed weighted allowances are the only difference between
the old and new \(q=23\) rooms.

For comparison, denote by \(m_v^-\) the directed weighted first
lower enclosure, by \(m_0^+\) the unweighted first upper enclosure,
by \(D_{\rm lo}\) the square-drop lower bound and by \(Z_{\rm hi}\)
the unweighted second cap. The unchanged finite comparison criterion
is
\[
 D_{\rm lo}> Z_{\rm hi}\max\{0,1-(m_v^-/m_0^+)^2\}.
\]
For absolute support, if \(V_{\rm hi}\) is the weighted second cap,
the within-class lower bound is
\(60(m_v^-)^2/( (1+2^{-40}) V_{\rm hi})\). Both follow from
the actual physical denominator in the pinned proof. Tests evaluate
these directed inequalities with the actual frozen weights.
Availability is charged on the same integer cuts, and equal numerical
shifts, including the two labels of 28, use the physical repeat term.

## 3. Native controls

Use the original labels \((1,2),(1,24)\) with shifts \(28,3+5^{24}\).
Their gap is \(25(5^{22}-1)=2^3\cdot3\cdot5^2\cdot23\cdot67
\cdot5281\cdot12207031\). Both actual marks are 28 and the
\((0,0,0)\) kernel in class 8 is positive. The verifier checks
the factorization and the primality of these seven factors, then
compares the exact reciprocal sum above \(2^{21}\) to the one with
large primes discarded. Discarding the factor \(12207031>2^{21}\)
loses at least \(1/12207031\) in that nonzero native gap. The test
is about the support split, separate from the numerical threshold
\(2^{560}\) on all qualifying divisors.

At \(X=3+5^{24}+7/4\) the pair has availability length one on
the literal initial cut, and full length \(W\) on the dyadic cut.
The dyadic upper endpoint is \(2\lfloor X\rfloor+1\).
A separate native gap 16 checks the strict far endpoint, and
\((3,0),(1,2)\) checks the two marked labels of shift 28.

## 4. Exact directed result

The old and new upper allowances on the weighted energy at \(q=23\)
are in the same normalization. Entries are rounded upwards.

| Allowance | Old split | Short split |
|---|---:|---:|
| Typed near harmonic | \(1.149272306228\cdot10^{-6}\) | \(2.05644107371\cdot10^{-7}\) |
| Far reciprocal | \(8.16806175386\cdot10^{-7}\) | \(6.381298246\cdot10^{-9}\) |
| Prefix | \(1.693940184316\cdot10^{-6}\) | \(1.693940184316\cdot10^{-6}\) |
| Physical repeats | \(1.1854726180\cdot10^{-8}\) | \(1.1854726180\cdot10^{-8}\) |
| Signed order surplus | \(5.428360927\cdot10^{-9}\) | \(5.428360927\cdot10^{-9}\) |
| Unequal-shift analytic | \(2^{-80}\) | \(2^{-80}\) |

The exact directed room at the 86.8% target rises from
\([-0.000001125279677958,-0.000001125279677957]\) to
\([0.000000628773398039,0.000000628773398040]\).
The directed finite weighted-versus-unweighted quotient comparison
has positive margin greater than \(0.00002852831155327\).
The resulting support lower certificate, as a proportion of the
class, lies in \([0.868240808490216098,0.868240808490216099]\).

For \(q\ge24\) on a given cut, the pinned half-line certificate is
at least \(0.868262142587199827\), and its true finite relative test
has positive directed margin. Thus for every real \(X\ge2^{2^{23}}\)
the original score certifies more than **86.82408084%** witness
support within \(8\bmod60\) on each of the original cuts. The
quantity compared is the finite unweighted quotient on each cut,
with its own physical \(W\) and its original labels.

