# Common-order parity blocks for the class-8 finite comparison

Use the same frozen weights, true labels \((c,d)\) of
shifts \(3^c+5^d\), and class \(8\bmod60\) as in the
[pinned signed-prefix proof](sources/SYMMETRIC_LINEAR_PROOF.md).
The two cuts are the literal intervals
\((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\).
Each has its own \(W=U-L\), original eligible-label count \(N\),
and bit length \(B=\lfloor\log_2 U\rfloor\).
Only the mixed and unweighted order terms of the finite
quotient comparison are refined. The direct weighted
support calculation is held apart. The exact signed
\(r=1\) prefix replacement is carried.

## 1. Two directional capacities at the same order

Fix one tail modulus \(r\) of type \(\tau\). Use the
common order \(\ell=\operatorname{ord}_{r/3^{v_3(r)}}(3)\).
For good labels \(c,d>0\), the actual mark modulo 120
equals the original phase tag. Each source \(d\)-row
has the exact eligible initial interval of positive
\(c\)'s. With the opposite label fixed, its collision
count along \(c\) is at most the row width divided
by \(\ell\), plus one. The exceptional nonunit head
can give at most one root and obeys the same bound.
This holds in both directions with the same \(\ell\).

Split the good labels into their two original
\(d\)-parities. For a parity \(p\) let \(N_p\)
be its total eligible good label count and \(D_p\)
its number of nonempty positive \(d\)-rows.
For each ordered block \((p,q)\) define a \(4\)-by-\(4\)
nonnegative matrix \(C_{xy}\) of eligible collision
counts between source tag \(x\) of parity \(p\) and
target tag \(y\) of parity \(q\), divided by \(N^2\).
One may include the exact integer availability
multiplier in \(C\). This multiplier, on unequal
shifts \(s,t\), is
\[
 ((U-\max(s,t)+1)_+-(L-\max(s,t)+1)_+)/W
 \ \in[0,1].
\]
Equal numerical shifts can be omitted in this
matrix and retain their original physical repeat
charge. This includes the distinct tags 28 and 52
of numeric shift 28.

If \(f_x,f_y\) denote the corresponding normalized
good tag masses, the two directional counts give
\[
 \sum_y C_{xy}\le f_x\left(\frac{N_q}{N\ell}+\frac{D_q}N\right),
 \qquad
 \sum_x C_{xy}\le f_y\left(\frac{N_p}{N\ell}+\frac{D_p}N\right).
\]
The first holds the source fixed and sums target rows.
The second holds the target fixed and sums source rows.
Both constrain the *same* collision matrix.

With \(a=1/8+11/B\), every good tag has mass at most
\(a\), so \(N_p/N,N_q/N\le4a\).
Also \(D_p,D_q\le(D+1)/2\), where
\(D=\lfloor\log_5 U\rfloor\).
Using \(N\ge CD,\ C\ge3B/5,\ D\ge2B/5\)
gives \(D_p/N,D_q/N\le1/B\) at the present scales.
Thus every row sum and column sum is at most
\(4a^2/\ell+a/B\).
This applies to the physical integer counts without
independence of source and target phase.

## 2. Exact signed kernels and a finite transportation bound

For each direction use its own exact signed matrix
\[
 F_\tau^{p,q}(x,y)=S(x,y)K_\tau(x,y),
\]
with exact compatibility and local kernel at the actual
marks. Here \(S=S_D=1-v_xv_y\) for the mixed drop,
or \(S=S_Z=-1\) for the negative unweighted second
moment. The reverse ordered block evaluates
\(F_\tau^{q,p}\) separately. No symmetry assumption is
needed. To bound the signed tail from below, put
\(L_{xy}=(-F_{xy})_+\). Nonnegative \(C_{xy}\) then gives
\(\sum C_{xy}F_{xy}\ge-\sum C_{xy}L_{xy}\).
The packed prefix keeps its whole signed contraction.

For any square nonnegative matrix \(L\) and a nonnegative
matrix \(C\) with row and column sums at most \(c_*\), there
is an exact bound
\[
 \sum_{x,y}L_{xy}C_{xy}
  \le c_*\max_\pi\sum_i L_{i,\pi(i)} .
\]
Here is a constructive proof. Choose a maximizing
permutation \(\pi\), and put \(m_i=L_{i,\pi(i)}\).
An edge \(j\to i\) has weight
\(L_{i,\pi(j)}-m_j\). A positive circuit would increase
the matching by rotating its assigned columns, so
there is none. Take \(u_i\) to be the maximum path
weight ending at \(i\), including an empty path with
weight zero. Paths of length at most \(n-1\) suffice
after eliminating circuits. Following a path by the
edge back to its start shows \(u_i\le m_i\), since
that last edge has weight at least \(-m_i\).
Set \(v_{\pi(i)}=m_i-u_i\). Both potentials are
nonnegative, their sum is \(\sum_i m_i\), and
\(u_i+v_{\pi(j)}\ge L_{i,\pi(j)}\) by the path
maxima. Multiplying by \(C_{ij}\) and using the
row and column capacities proves the bound.
The replay gives the exact dual feasibility checks for
all ordered parity blocks and for the small native rows.

The sum of the four block matching maxima is
\(Q_\tau\). It is at most the pinned sum of column
maxima over the same parity blocks. This recovers or
improves the old parity order payment. An exact
compulsory-residue ablation sets a loss entry to zero
if the source and target good-phase shift sets are
disjoint modulo the compulsory type factor \(f\mid r\).
The sets include both true positive heads followed by
a whole joint cycle at \(\operatorname{lcm}(120,f)\).
They are calculated on both source and target tags.
No new optional divisor factors are used.

The leading good-good coefficient at order \(1/\ell\)
is \(Q_\tau/16\), and the finite correction is
\((11/B+484/B^2)Q_\tau\).
The inherited transient contribution
\(5T_\tau/B\) in the order term uses the actual
preperiod marks. Thus the same grouped order
envelopes apply with the new \(Q_\tau\).
The good-good harmonic remainder is at most
\(aQ_\tau/B\), which is bounded by the previously
charged coarse harmonic term using the sum of the
two largest losses in each target row.
The transient harmonic term is carried exactly.
The comparison can keep its previous harmonic
and far allowances. The direct weighted order,
first moments and census are unaffected.

## 3. Direction and endpoint controls

In a signed synthetic example the forward \(2\)-by-\(2\)
kernel has adverse losses 8 and 8 in one row.
Column maxima alone cost 16. Both capacities
bound the row by 8 at unit capacity.
Use a distinct reverse kernel with one adverse
entry 17. A unit collision on each adverse
\((0,0)\) entry has total signed value \(-25\).
Doubling the forward charge would only pay 16.
The checker evaluates both ordered kernels
and supports their separate costs.

The native replay at \(X=723/4\) uses literal
\((0,180]\) and \((180,361]\).
For five small moduli it forms the exact signed
collision count with physical availability
in each ordered parity block. It checks row
and column capacities with the actual observed
number of positive exponent rows. It sees both
signs of the frozen mixed score, preserves
the two shift-28 tags and preperiod shift 6
with tag 86, and verifies the endpoint singleton.
These finite controls do not replace the
uniform row-count proof.

## 4. Adjacent comparison and old support tradeoffs

Use the inherited \(q=15\) analytic and integer
legality checks. Only the two comparison order
terms change. Their limiting savings minus the
entire new finite charges at \(B=2^{15}\) are
positive. Hence the new \(D_{\rm lo}\) is higher
and \(Z_{\rm hi}\) is lower, uniformly at larger
\(B\) relative to the pinned parity comparator.
The actual quotient test keeps
\[
 D_{\rm lo}-Z_{\rm hi}\max(0,1-r_*^2)>0
\]
with its original lower first ratio \(r_*\).
Its penalty is nonnegative and the ratio is
unchanged. The previously proved higher
half-lines remain valid.

Inside the newly certified interval of \(q=15\)
the two moment bounds and first ratio have
the same monotonicity as in the pinned proof.
The common-order correction is a nonnegative
inverse-power term with a fixed coefficient.
The checker bisects the comparison sign and
recovers the exact old adjacent \(55668/55669\)
test when the new order terms are removed.
It independently computes mixed-only and
unmasked ablations.

Direct support is calculated with its unchanged
weighted charges, including the coarse harmonic
bound used in the early range. The replay checks
that its numerator and cap agree exactly between
old and new comparison calculations at each
evaluated integer. The floor from the new
adjacent start is bridged at \(B=55669\) to the
pinned earlier support half-line. The stronger
later guarantees at \(B=116355\) and \(B=182299\)
are retained at their original literal thresholds.
Immediately below a real threshold \(2^{B_*}\)
the initial cut still has \(B=B_*-1\).
Thus the adjacent failure is the boundary
of the stated joint envelope.

## 5. Exact ablation and support separation

The common-order capacity bound reduces the
limiting mixed order cap by a value in
\([0.000004978027660343,0.000004978027660344]\),
and the limiting unweighted second cap by
\([0.000018250229176562,0.000018250229176563]\).
After charging even the entire new finite
order amount at \(B=32768\), the corresponding
uniform gains exceed \(4.7589227202\cdot10^{-6}\)
and \(1.7218910573\cdot10^{-5}\).
Both compulsory marked ablations give zero
extra leading saving. The exact typed maxima
also agree with and without that mask in both
comparison scores.

| Comparison variant | Margin at \(B=50772\) | Margin at \(B=55669\) |
|---|---:|---:|
| Pinned parity comparator | \([-4.999239474354,-4.999239474353]\,10^{-6}\) | \([1.44469166,1.44469167]\,10^{-10}\) |
| New mixed drop only | \([-3.940638126,-3.940638125]\,10^{-9}\) | \([4.993922822919,4.993922822920]\,10^{-6}\) |
| Both new order caps | \([3.35957302,3.35957303]\,10^{-10}\) | \([4.997821898355,4.997821898356]\,10^{-6}\) |

The new comparison margin at \(B=50771\) is in
\([-7.90162380,-7.90162379]\,10^{-10}\).
Thus the first joint threshold of this ledger is
\(X\ge2^{50772}\), a reduction of 4897 bits from
the pinned start. The direct support room at
\(B=50772\) is at least \(5.60702776161\cdot10^{-5}\)
at the original 86.8% target.
The largest remaining comparison charge is the
mixed raw linear prefix, bounded by
\(4.7629592815080\cdot10^{-5}\) there.
Its \(r>1\) portion alone costs at most
\(4.7569050920625\cdot10^{-5}\) and accounts
for almost all of that charge.

The exact early support floor lies in
\([0.890019178056779141,0.890019178056779142]\).
The following are simultaneous support and strict
finite weighted improvement guarantees for both
original integer cuts, restricted to \(8\bmod60\).

| Start for real \(X\) | Certified support within the class |
|---:|---:|
| \(2^{50772}\) | more than **89.00191780%** |
| \(2^{55669}\) | more than **89.08913625%** |
| \(2^{116355}\) | more than **89.51562092%** |
| \(2^{182299}\) | more than **89.74272762%** |

The later starts keep their stronger pinned
support floors. No global sequence or earlier
actual-onset statement follows from this
directed calculation.

