# Certified continuation through the preceding class-8 block

Keep the frozen positive weights \(v_x\), all original
labels \((c,d)\) with shifts \(3^c+5^d\le U\), and the
represented class \(8\bmod60\).
The cuts are \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\). On each literal
\((L,U]\) use \(W=U-L\), the original eligible label count
\(N\), and \(B=\lfloor\log_2 U\rfloor\).
The two tags of shift 28 keep their original multiplicity.
The comparison uses the original finite unweighted and
weighted Cauchy–Schwarz quotients. The support bound and
comparison retain their separate ledgers throughout.

The new certified block is \(8192\le B\le16383\).
The analytic allowances also fit the entire next earlier
block \(4096\le B\le8191\). At that earlier block's floor
the carried signed-prefix allowance has a separate
obstruction, even with all tail and first-ratio costs waived.

## 1. Analytic continuation with the actual polynomial

For a nonzero eligible gap \(h\), have
\(0<h<U<2^{B+1}\). Each positive chart determinant in the
pinned unequal-shift proof obeys \(J\le h/2<2^B\).
Using its exact reduced mod-4 chart bound gives the
normalized unequal-shift allowance
\[
 2^{53}(B+9)^5\,2^{-B/16}\mathcal D_*+
 2^{53}(B+9)\,2^{-B/6},
 \qquad
 \mathcal D(J)=\sum_{gd\mid J}\frac{\tau(d)^2}{(gd)^{3/4}}
 \le \mathcal D_*.
\]
This uses the fixed score bound 4 and the actual \(W\ge U/2\).
The first term pays completion and wedge geometry. The second
pays the minor stages, with the true endpoint and atom
contributions covered by their pinned constants.

The finite conductor product in the joint-pair theorem
uses the smallest-prime pool under the determinant bit cap.
Use \(\mathcal D_* = 2^{49}\) for all \(J<2^{8191}\), and
\(2^{54}\) for all \(J<2^{16383}\).
These are directed rational product checks on 758 and
1386 possible support primes, respectively. They bound
arbitrary exponents, even when \(J\) is very smooth.

A reusable continuation check holds for any integer block
\([b_0,b_1]\) with a uniform \(\mathcal D_*\).
The ratio of consecutive polynomial factors is
\((B+10)/(B+9)\), decreasing with \(B\).
Thus \(((b_0+10)/(b_0+9))^{80}<2\) and the analogous
sixth-power inequality make both displayed analytic terms
decrease throughout the block. Evaluate at \(b_0\) using
the exact polynomial, with the rational upper
\(2^{-\lfloor b_0/6\rfloor}\) on the second exponential.
The first-moment lattice allowance \(2^{19}2^{-B/2}\)
and the physical repeat remainder \(2^{29}2^{-B/6}\)
also decrease. This yields the following separate caps.

| Own bit-length block | First lattice at most | Repeat remainder at most | Unequal-shift sum below |
|---:|---:|---:|---:|
| 4096–8191 | \(2^{-2029}\) | \(2^{-653}\) | \(2^{-93}\) |
| 8192–16383 | \(2^{-4077}\) | \(2^{-1336}\) | \(2^{-339}\) |

The small head-geometric \(4/U\) allowance is also below
\(2^{-80}\) throughout. Every analytic charge therefore
still fits the carried \(2^{-80}\) cap on both earlier
blocks. At the floor \(B=2048\) of the next block, the same
completion-and-wedge majorant with certified
\(\mathcal D_*=2^{44}\) already exceeds \(2^{24}\), using
the literal \((2048+9)^5\). All the other analytic terms
still fit \(2^{-80}\) there. This is a limit of this
analytic majorant, as distinct from a lower bound on
the actual error.

The former \(B=16384\) scope boundary did not signal an
analytic barrier near that value. The two numerical ledgers
nevertheless fail at \(B=8192\) under the carried cutoff
and positive prefix. Those losses must be paid separately.

## 2. A typed finite Rankin continuation bound

Write \(\tau=(e_2,e_3,e_5)\) for a supported divisor type
and \(f=2^{e_2}3^{e_3}5^{e_5}\) for its compulsory factor.
A prime in \(\{2,3,5\}\) with \(e_p=0\) is absent
from every divisor of this type. The remaining such primes
may contribute higher exponents. Let the divisor coefficient
be \(a_\tau/r\). Put \(0<\theta<1\), \(\gamma=1-\theta\),
and \(T=2^L\) with \(L\ge12\).

If \(f\nmid h\), the type is empty. Otherwise, writing
\(r=f m\) and allowing each geometric series to continue
gives the directed bound
\[
 \sum_{\substack{r\mid h,\ r>T\\\tau(r)=\tau}}\frac1r
 \le T^{-\theta} f^{-\gamma}
 \prod_{p\mid f}(1-p^{-\gamma})^{-1}
 \prod_{\substack{p\mid h\\p\ge7}}(1-p^{-\gamma})^{-1}.
\]
The strict \(r>T\) cutoff keeps the exact near/far
partition, including its endpoint. For \(h<2^H\) the
optional distinct prime product is less than \(2^H/f\).
Take the longest initial list of primes at least 7 whose
primorial times \(f\) is below \(2^H\). It bounds the last
Euler product, since the \(i\)-th actual optional prime is
at least the \(i\)-th initial prime and each factor decreases
with \(p\). This charges the compulsory conductor before
pricing the remaining support. The envelopes may use
different maximizing gaps for different types, which is
safe when summing upper allowances over disjoint classes.

For a score \(S\), use its actual adverse height
\(u_{\tau,S}=\max(-S_{xy}K_\tau,0)\) over marked
label records. The pinned rounded height is an upper
bound. Multiplying the preceding sum by \(a_\tau u_{\tau,S}\)
bounds the per-type far adverse contribution. The proof
uses the exact integer availability
\[
 \frac{(U-\max(s,t)+1)_+-(L-\max(s,t)+1)_+}{W}\in[0,1].
\]
The inequality applies to the adverse part and keeps the
sign of the mixed score. Repeated numerical shifts are
covered by their separate physical charge. The normalized
average of eligible ordered pairs has its original
denominator \(N^2\).

In the near term use the pinned typed harmonic bound
\(\mathcal H_\tau(12,L)\). For fixed \(B\) its contribution
has the shape \(c_\tau(B)+s_\tau(B)(L-12)\), with
nonnegative coefficients. Here \(s_\tau(B)\) denotes the
slope of the charge, distinct from the divisor scalar.
The order part remains the old full order envelope. It
still pays the near order contribution for any selected
cutoff, while the far bound pays every remaining divisor
of that type.

With \(\theta=j/k\) and \(L\) a multiple of \(k\), the far
cap is multiplied by \(2^{-j}\) at the next step.
The forward difference in the combined charge is
\[
 k s_\tau(B) -(1-2^{-j})\operatorname{Far}_\tau(L).
\]
It is nondecreasing as \(L\) increases. Choose the first
nonnegative difference and also check the boundary where
the far range becomes empty. This gives the exact minimum
of the certified cost on that grid. The verifier compares
\(\theta=1/3\) and \(2/5\), using directed dyadic root
upper bounds for the prime factors and rounding the full
product upward once. The selected \(L\)'s are fixed at
the block floor, separately by type and by score. Their
near terms then decrease with \(B\) and their far terms
are fixed through the block. This choice can be applied
without assuming independent actual pair residues or
transferring a positive-branch inequality to the signed
comparison.

## 3. Keep the positive prefix change separate

The typed split alone gives a positive signed comparison
at \(B=8192\). The direct support budget still falls short
of 86.8% there. For the latter use the balanced-fibre lemma
on the actual weighted kernel, computed from its score
\(S_V=-v_xv_y\). That lemma bounds absolute higher-degree
deviation contractions with the type's actual height
and the balanced external factor. Reversing \(S_V\) gives
the same bound for the direct nonnegative kernel. It is
applied only to the upper bound for the raw weighted
prefix. Its first-degree term, physical retention factor,
and limiting energy remain pinned. The replay replaces
only the direct prefix charge in this ablation and checks
that both other score budgets are identical.

The first geometry and repeat formulas used in the earlier
block are the old formulas at the actual \(B\) and
\(q=\lfloor\log_2 B\rfloor\). Their elementary label bounds
hold for \(B\ge40\): \(C\ge3B/5,\ D\ge2B/5\) and
\(N\ge CD\), with the same phase caps and genuine heads.
The logarithmic distinct-repeat factor is
\(1+\lfloor q/2\rfloor\), using the actual \(q\).
The only analytic guards in those formulas are the lattice
and head-geometric costs already paid in Section 1.
The replay checks exact agreement with the pinned
first and repeat code at \(B=16384\).

The first lower bounds increase inside a fixed block.
The old phase-order, prefix, and repeat caps are
nonnegative inverse-power sums. The new typed caps
also decrease. The class census is at most \(W/60+1\).
With \(W\ge U/2\), its carried directed support numerator
is \(60(m^-)^2/(1+2^{-40})\) for the same first lower
bound \(m^-\). Hence the direct support bound and
the directed finite-comparison margin increase inside
the new block. At each cut's own \(B\ge16384\), the
predecessor's independently certified bridge and later
floors apply. This avoids a monotonicity assumption at
a block transition.

## 4. Directed outcomes and adverse controls

The native replay uses the actual adverse mixed kernel
for divisor 6643 on the original labels of shifts 28
and \(3^{13}+25\). At \(X=3^{13}+25+3/4\) the first
cut has this pair available at one integer, and the
second cut has it on its full integer width. The check
retains both denominators. It also runs the literal
endpoint and first-geometry controls and the duplicated
label tests for shift 28. A separate enumeration of a
small factored gap checks forbidden small primes and the
Rankin tail; an exhaustive short grid checks the optimizing
forward-difference criterion.

| \(B=8192\) calculation | Direct support, approximately | Directed comparison margin, approximately |
|---|---:|---:|
| Carried arithmetic ledger after paying the analytic terms | 83.74241% | \(-9.79004\cdot10^{-6}\) |
| New typed split alone | 86.05514% | \(+1.09016\cdot10^{-6}\) |
| New typed split and direct-only prefix | 87.63765% | \(+1.09016\cdot10^{-6}\) |

At \(B=8192\) the direct prefix charge falls from
\(5.4580439166333\cdot10^{-5}\) to at most
\(1.3367573128959\cdot10^{-5}\).
The new arithmetic suffices throughout \(8192\le B\le16383\),
with strict comparison and support above 87.63765077%
on each cut in that block. Bridging the two cuts
individually gives strict finite quotient improvement
and support above **87.15493516% within \(8\bmod60\)**
on both original literal cuts for every real
**\(X\ge2^{8192}\)**. All stronger already pinned later
floors retain their original starts.

At \(B=4096\) the analytic charges already fit, but
the carried signed-prefix loss by itself exceeds its
adjusted limiting drop allowance by more than
\(9.900088\cdot10^{-5}\). This grants zero cost for
all other terms and even for the first-ratio penalty.
It rules out clearing the whole \(q=12\) block by
shortening or deleting only the tail charges within
this ledger. It is an adverse control on the
certificate, with no inference on the actual
comparison at that scale.
