# Joint marked rows for the signed class-8 prefix

Keep the frozen weights \(v_x\), mixed score \(S_{xy}=1-v_xv_y\),
and original labels \((c,d)\) of shifts \(s=3^c+5^d\).
The two physical cuts are
\((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\).
For each one, retain \(W=U-L\), the eligible original label
count \(N\), and \(B=\lfloor\log_2 U\rfloor\). The represented
class is \(8\bmod60\). Both original tags of numerical shift
28 and the genuine head marks remain distinct. This calculation
changes only signed prefix restriction costs on the earlier
block. It uses the pinned direct support, first ratio, unweighted
upper bound, tail splits, and all later comparison and support
floors.

## 1. The common normalization acts on the signed sum

Let \(\mu\) be the uniform raw rectangle law on
\(\mathcal R=[0,C]\times[0,D]\), where
\(C=\lfloor\log_3 U\rfloor,\ D=\lfloor\log_5 U\rfloor\).
Write \(M_0=(C+1)(D+1)\), \(\mathcal E=\{s\le U\}\) and
\(\kappa=N/M_0\). All prefix divisors share the same
\(\kappa\). For a prefix divisor \(r\) with type \(\tau\),
write \(F_r(a,b)\) for the signed kernel
\[
 S_{x(a),x(b)}K_\tau(s(a),s(b))\,
          \mathbf 1_{r\mid s(a)-s(b)},
\]
with its actual marks and compatibility. Let \(w_r>0\) be
its original divisor weight. The eligible signed contraction
with physical availability \(A\) is
\[
 \kappa^{-2}\left(
   R-\sum_r w_r\int(1-\mathbf 1_{\mathcal E^2} A)F_r\,d\mu^2\right),
 \qquad R=\sum_r w_r\int F_r\,d\mu^2.
\]
First take \(A\) for all eligible pairs, including numerical
equals. The existing directed removal and physical repeat
costs handle the numerical equals separately after this step.

The inherited signed linear and balanced higher prefix
already certify \(R\ge P_0-E_{\rm raw}(B)>0\) at \(B=4096\),
where \(P_0\) is the complete-cycle signed prefix.
The replay recovers \(P_0\) by adding the nonnegative
limiting common-order charge back to the adjusted limiting
drop. It verifies equality of the original order expressions
used in that reconstruction. Each term of \(E_{\rm raw}\)
is a nonnegative inverse power of \(B\), so the same
positivity holds throughout the earlier block.

Apply \(\kappa^{-2}\ge1\) to this entire signed sum.
The old negative-normalization allowance is then unnecessary.
This argument relies on a directed signed lower bound for the
sum. Individual signed rows and individual divisor contributions
can still be negative.

## 2. Pointwise marked joint conditioning

For each native axis \(b=3,5\) and divisor \(r\le4096\),
put \(M_r=\operatorname{lcm}(120,r)\) and let \(h,p\)
be the head and period at \(M_r\). The actual state at exponent
\(e\) keeps its exponent phase, mark modulo 120, and residue
modulo \(r\). Let \(n_b\) be the actual raw axis length,
and let \(n_b^*\) be a fixed lower bound for it.
Use the exact lengths at \(U=2^{4096}\), namely 2585 and 1765.
They bound both literal cuts whenever their own \(B\ge4096\).

On a stable state of index \(i=e-h\) in the ordered cycle,
the deviation from mass \(1/p\) is
\[
 \frac1{n_b}\left(\mathbf 1_{i<j}-\frac{h+j}{p}\right),
 \qquad j=(n_b-h)\bmod p .
\]
Its largest positive numerator over all \(j\)
is \(\max(0,p-h-i-1)/p\). A head has mass \(1/n_b\).
Therefore the empirical law is bounded pointwise by the
following nonnegative law, which is allowed to have mass
greater than one:
\[
 d_b(e)=
 \begin{cases}
 1/n_b^*,&e<h,\\
 \displaystyle\frac{n_b^*+(p-h-i-1)_+}{p\,n_b^*},&e=h+i,\ 0\le i<p .
 \end{cases}
\]
This simultaneously holds for every finite length above the
floor. Both exponent phases are carried by these cycles,
since \(\operatorname{ord}_5(3)=4\) and
\(\operatorname{ord}_3(5)=2\).

Group each axis by its exact phase and mark. The sum law of
the two independent dominating axes gives joint arrays
\(C_{y,t,z}\), with the target's tag \(y\), actual mark \(t\)
modulo 120, and residue \(z\) modulo \(r\). The code computes
them by integer polynomial multiplication reduced modulo
\(X^r-1\). For each pair of groups, it packs their \(r\)
coefficient slots in a base exceeding the product of the
two total masses. Thus no carries can change a coefficient.
A common rational denominator recovers the directed masses.

For each source tag and actual mark \(\xi=(x,s\bmod120)\),
the reachable source residues are exactly those with a
nonzero array entry for that mark. The arrays have full
head-and-cycle support and therefore contain every possible
native finite source residue. Define
\[
 P_r(\xi)=
 \max_{\substack{z\bmod r\\\text{reachable for }\xi}}
  \sum_{y,t} (S_{xy}K_\tau(s,t))_+\, C_{y,t,z}.
\]
Use the analogous negative-part expression \(N_r(\xi)\).
The kernel height for each sign is rounded upward to a
multiple of \(2^{-32}\) after computing its actual sign.
For a fixed finite source with record \(\xi\), these two
quantities upper bound its opposing positive and negative
row sums. This follows by pointwise domination on the
opposing axes, followed by the collision condition.
The sum over opposing marks is taken before maximizing the
one common residue \(z\). In particular a rare mark on a
target cannot be multiplied by an independently chosen
larger residue frequency.

Across moduli take \(P_\xi=\sum_r w_r P_r(\xi)\), and
similarly \(N_\xi\). The same record \(\xi\) is kept through
this sum. Residues may be relaxed separately by modulus,
which only enlarges the upper bound. The replay reports the
loss from also maximizing the mark separately by modulus.

The native negative control has shifts 6 and 8, at \(r=1\).
The label of 6 has original tag 86, but its actual residue
mark is 6. Its frozen mixed kernel against shift 8 is
strictly negative. Replacing its mark by 86 would make that
component zero. On each small physical cut its true
availability is positive, so the lost component is real
under both original denominators. The replay independently
enumerates small joint arrays, checks both directed row signs,
and retains both tags of numerical shift 28.

## 3. Charge deletion and integer availability at one terminal phase

Write \(g(c,d)=P_{\xi(c,d)}\ge0\). This is a genuine
marked 5-by-3 table, with one head and four or two
positive phase states along the two respective axes.
By symmetry the omitted positive part in the normalization
identity is at most
\[
 \frac{2}{M_0}\sum_{a:s(a)>U} g(a)
       +\frac{2}{M_0 U}\sum_{a\in\mathcal R}s(a) g(a).
\]
For the first sum use the union bound for deleted endpoints.
For the second, at \(z=\max(s,t)\) the exact integer
availability is
\[
 A=\frac{(U-z+1)_+-(L-z+1)_+}{W}.
\]
On the eligible square its deficiency is
\((z-1-L)_+/W\le z/U\le(s+t)/U\).
The nonnegative weighted terms can then be bounded on the
full raw rectangle. These inequalities retain the original
\(W\) before bounding the lost part, including the singleton
at the physical top endpoint.

Each deleted label lies on \(c=C\) or \(d=D\). Indeed
\(3^c+5^d\le U/3+U/5<U\) if both exponents
are below those terminal exponents. For each fixed \(c\)
let \(\rho_c\) be the positive-cycle \(d\)-mean of
\(g(c,d)\). Let \(e_3\) be the largest nonnegative upper
remainder numerator on that opposing axis, using its
actual ordered head and remainder. Thus the finite
\(d\)-mean at fixed \(c\) is at most \(\rho_c+e_3/(D+1)\).
Define \(\sigma_d,e_5\) in the other direction.

At a positive terminal base-3 phase \(i=C\bmod4\), the
deletion strip costs \(\rho_i/(C+1)\) before the
opposing remainder. The weighted-shift part for the same
coordinate costs \(T_3(i)/(C+1)\), where \(T_3(i)\) is
the full backwards geometric mean profile
\[
  \frac{\sum_{j=0}^{3}3^{-j}\rho_{i-j}}
       {1-3^{-4}}
\]
on positive cyclic phases. This uses \(3^C/U\le1\) and
nonnegativity of the extended series. The zero exponent
head costs at most \(1/U\) in this normalized expression,
since the replay bounds every row cap by 1.
Other-axis remainder contributes at most
\((3/2)e_3/[(C+1)(D+1)]\) by the geometric sum.
Together with the strip this gives coefficient
\((5/2)e_3\) on \(1/[(C+1)(D+1)]\).
Base 5 similarly gives
\(\sigma_i+T_5(i)\) and coefficient \((9/4)e_5\).

The two maxima are of the paired quantities
\(\rho_i+T_3(i)\) and \(\sigma_i+T_5(i)\) at a common
terminal phase per axis. The omitted sum is therefore
bounded by \(a/B+b/B^2+2^{-80}\) using
\((C+1)^{-1}\le5/(3B)\), \((D+1)^{-1}\le5/(2B)\),
and \(4/U<2^{-80}\). Finally multiply this nonnegative
cost by the pinned \((1+5/B)^2\) retention cap.
The old equal-shift removal cost is carried, along with
the physical ordered-repeat formula and all real equality
labels. No positive weighted support bound is used to
infer a signed lower bound.

## 4. Block scope

The earlier-block proof already prices every analytic term
for \(4096\le B\le8191\). Its typed near/far plans, direct
numerator and upper energy, unweighted terms and first-ratio
penalty remain the same here. The mixed prefix changes by
the exact difference of the two directed prefix charges.
The new charge is nonincreasing in \(B\), as are the other
costs on this fixed block. The direct lower first moment
increases and the signed ratio bound increases while positive.
The proofs therefore extend to every integer bit length
from the tested start through 8191. Each literal cut uses
its own \(B\), including at the bridge to the pinned later
blocks. None of this changes a stronger later floor.


## 5. Exact ablations and certified range

At \(B=4096\), the complete signed raw prefix is in
\([0.000078752892946943,0.000078752892946944]\).
Its finite directed lower bound is in
\([0.000074815974243988,0.000074815974243989]\).
The common normalization thus uses a positive signed
raw lower bound without a negative-normalization surcharge.

The largest old charge was the negative-normalization
allowance of approximately \(8.41446\cdot10^{-5}\).
The positive deletion and availability charges together
cost approximately \(6.48630\cdot10^{-5}\).
The replacement boundary cost is in
\([0.000002440578075666,0.000002440578075667]\).
The whole signed prefix falls from
\([0.000153070119437163,0.000153070119437164]\)
to
\([0.000006503110353358,0.000006503110353359]\).

Ablate the final terminal-phase pairing by using the single
marked row maximum and the old \(22/B\) positive boundary
factor. Its cost at \(B=4096\) is in
\([0.000005229099221450,0.000005229099221451]\).
Subtracting the increase from the new margin gives the
comparison interval
\([-0.000000969853034360,-0.000000969853034357]\).
Keeping the common terminal phase therefore matters even
after correcting the normalization and using joint row counts.

| \(B\) | Old directed comparison, approximately | New directed comparison | Carried direct support lower |
|---:|---:|---:|---:|
| 4096 | \(-1.4474834097238\cdot10^{-4}\) | \([0.000001818668111425,0.000001818668111426]\) | \(85.64742629\%\) rounded down |
| 6144 | \(-3.4353514687983\cdot10^{-5}\) | \([0.000032475679319144,0.000032475679319145]\) | \(87.04178480\%\) rounded down |

The signed quotient comparison holds for both original
cuts for every real \(X\ge2^{4096}\), using the earlier
bridge individually when their own bit length reaches 8192.
The unchanged direct support lower bound clears the joint
test from \(B=6144\), the start of the upper half of the
newly compared block. Consequently both original cuts
have strict finite weighted quotient improvement and
support exceeding **87.04178480%** within \(8\bmod60\)
for every real **\(X\ge2^{6144}\)**.
The direct-support target at the lower block floor
remains uncertified by its carried bound.
The stronger already certified support floor above
87.15493516% from \(X=2^{8192}\) and all later floors
retain their starts.
