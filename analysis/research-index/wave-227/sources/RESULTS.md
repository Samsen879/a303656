# Native even panels: CRT packets and true-parity bucket elimination

All statements concern the original labels `s=9^i+25^j`, inert primes `p>=7`,
and local conditions that `v_p(x_p-s)` is even (including infinity).  An
explicit avoid-root requirement means `s != x_p (mod p)`; it is a sufficient,
strictly stronger condition than the true local gate.  These must not be
confused when an avoid-root subproblem is empty.

## 1. An unbounded panel class with no finite extinction

Fix a finite live seed cylinder

    i = a (mod M), j = b (mod N).

The ENTIRE cylinder must be contained in every original seed passing set,
not merely have positive intersection with the seed. Such a cylinder is
obtained by fixing finite digits at actual finite even valuations. Any finite
seed with positive Haar passing mass has one: its exact-zero equality loci
have measure zero, and a point with all valuations finite and even has an
open passing neighborhood. Fix `j=b` during the tail construction. This is only a construction
line: every finite tail witness subsequently has a positive two-dimensional
Haar neighborhood obtained by fixing finitely many periods of `j`.

For each prime `ell` not dividing `M`, choose a finite depth `K_ell`. Include
any subset of the inert rows satisfying

    ord_r(9) / gcd(ord_r(9), M) = ell^k,  1 <= k <= K_ell.

Let `d_(ell,k)` be the number of these rows, and set

    B_ell = sum_k d_(ell,k)/ell^k.

**CRT packet theorem.** If `B_ell<1` for every bucket, then for every assignment
of target addresses, every finite extension of the seed by these tail rows has
strictly positive full local support. Arbitrarily many buckets are permitted.
There is no assumption that the sum of `B_ell` over different buckets converges.

Proof: write `i=a+M t`. For each row `r`, the element `9^M mod r` has exact
order `ell^k`. Holding `j=b`, its root condition either has no solution or
forbids exactly one congruence `t=t_r (mod ell^k)`. Hence the union of forbidden
classes in `t mod ell^K` has density at most `B_ell<1`. Choose one surviving
class in each bucket and use CRT between distinct prime powers. All target
conditions were imposed simultaneously. For a finite panel this gives finite
ordinary exponent representatives and a positive Haar cylinder. An infinite
compatible profinite exponent exists by compactness. This last conclusion is
not an ordinary integer exponent or height assertion.

### A factorization-free certificate for whole unknown sets of primes

Every row counted by `d_(ell,k)` satisfies

    ord_r(9^M)=ell^k,
    r | Phi_(ell^k)(9^M),
    r >= 2 ell^k + 1.

The last inequality uses that `9^M` is a square and `r` is odd. Since the
product of the distinct relevant prime factors divides the cyclotomic value,

    d_(ell,k)/ell^k
      < M log(9)/log(2 ell^k+1)
      < M log(9)/(k log(ell)).

Here `Phi_(ell^k)(9^M)=(9^(M ell^k)-1)/(9^(M ell^(k-1))-1)<9^(M ell^k)`.
Consequently, the exact sufficient condition

    M log(9) H_(K_ell) <= log(ell)

controls ALL inert primes of these order types, even if their factorization
has not been computed. If `H_K=U/V` in lowest terms, the condition is checked by
the integer inequality `ell^V >= 9^(M U)`.

Examples with `M=1`: `(ell,K)=(31,2),(59,3),(101,4),(151,5)` pass this test.
Unbounded `ell` allows unbounded depths `K_ell`; for example choose increasing
prime `ell` after fixing each finite desired depth. Multiple fresh prime factors
in the same residual order are outside this packet theorem.

**A complete infinite native example.** Take every inert prime `r>=7` for
which `ord_r(9)` is prime. With `M=1`, all buckets `ell>=5` satisfy
`d_ell/ell < log(9)/log(2ell+1)<1`. The remaining bucket `ell=3` consists only
of `r=7`, since `Phi_3(9)=7*13`. This whole unbounded native panel therefore has
no finite extinction for any target addresses.

It is infinite: for every prime `ell>=7`, `ell=3 (mod4)`, the integer
`Phi_ell(9)=1+9+...+9^(ell-1)` is `3 mod4`, so it has an inert prime divisor.
That divisor is not `ell` (`Phi_ell(9)=1 mod ell`) and has order exactly `ell`.
Different `ell` give different row primes. Infinitely many such `ell` exist
by the elementary Euclid argument for primes 3mod4: if their list were finite,
`4 product(ell)-1` would have a new prime divisor 3mod4. Combining this
deterministic finite-support result with the audited #1684 theorem gives the
NORMALIZED martingale limit `V_infinity>0` almost surely for fixed zero patterns
whose active panel is contained in this class. This does not assert that a
separate zero-pattern-dependent prefactor is finite for every atypical z. It
does not handle arbitrary additional ordinary rows or all inert primes.

## 2. Integrating an ordinary gate exactly: the parity-tree law

Let `q` be ordinary on axis 9, meaning `v_q(9^ord_q(9)-1)=1`. Hold the other
exponent and every non-q coordinate fixed. In the q-root phase choose an affine
q-adic coordinate `u` on axis 9; its step is a unit times `ord_q(9)`, so there
is a unique `tau in Z_q` with

    v_q(x_q-s(u)) = 1 + v_q(u-tau),  u != tau.

This is the odd-prime lifting-the-exponent identity, extended by continuity;
the map `(9^L)^u` is a bijection from `Z_q` to `1+q Z_q` whenever
`v_q(9^L-1)=1`. The true passing set is

    A_tau = {u : v_q(u-tau) is odd} union {tau},
    Haar(A_tau)=1/(q+1).

Outside the q-root phase the q gate imposes no condition.

Suppose a downstream reader, after fixing all its other phases, forbids
`u=a mod q^k`. Its exact conditional mass under the true q gate is as follows.
Put `d=min(v_q(a-tau),k)`:

* `d<k`, `d` even: mass `0`.
* `d<k`, `d` odd: mass `(q+1)/q^k`.
* `d=k`, `k` odd: mass `q^(1-k)`.
* `d=k`, `k` even: mass `q^(-k)`.

The central formulas sum the remaining geometric parity tail; they do not
discard it. Thus a first-digit reader can have conditional mass 1, while for
every `k>=2` the largest possible mass is exactly `(q+1)/q^k`.

**Support-preserving elimination criterion.** Assume the retained constraints
do not read this q-adic coordinate, and include ALL readers that do read it in
the block being removed. If every reader has depth `k_r>=2` and

    (q+1) sum_r q^(-k_r) < 1,

then the true q gate and all reader avoid-root obligations can be jointly
removed while preserving positive extension support at every external history.
No independence of their roots is required. In a q-root phase, retained
conditional mass is at least `1-(q+1) sum q^-k`; the unconditioned passing
mass is at least this divided by `q+1`. Outside the root phase the simpler
union bound `sum q^-k<1` suffices.

In particular, up to `q-1` readers of depth at least 2 always have positive
extension, since `(q-1)(q+1)/q^2=1-1/q^2<1`. This improves the forced-exactly-2
repair argument that separately pays one extra `1/q` and admitted only `q-2`.
The improvement can require valuation 4 or higher at the ordinary gate.

### Exact shared-digit aggregation

q-adic root cylinders are laminar: any two are disjoint or one contains the
other. Remove every forbidden word contained in a shorter forbidden word.
The remaining prefix-minimal words are disjoint. Sum their exact masses from
the four-case formula above. If the sum is `L`, the surviving conditional mass
is exactly `1-L`, and positive support is equivalent to `L<1`.

This remains exact when the cylinder collection contains the central ray.
For a finite reader family, a point in `A_tau` outside the forbidden clopen
union always has a positive passing neighborhood. If that point is `tau`,
every sufficiently small surviving cylinder around it contains allowed odd
shells of positive measure. Thus no lone measure-zero survivor invalidates
the positive-support test.

Only `tau mod q^K` is needed, where `K` is the maximum forbidden depth, and
this is determined by the target modulo `q^(K+1)`. A trie can aggregate the
words without building a `q^K` table. More general reader orders or another
uneliminated reader of the same coordinate must be included explicitly; this
criterion does not permit overwriting protected shared digits.

**Finite backfill precision contract.** If a finite trie of maximum depth K
has positive support, a surviving u can be specified modulo `q^(K+2)`, with
self-gate even valuation at most `K+2`, using target precision at most
`q^(K+3)`. For an off-center surviving passing prefix, its even valuation is
already fixed. If only a central prefix `u=tau modq^K` remains, let d be the
least odd integer at least K and take `u=tau+q^d modq^(d+1)`. Its self valuation
is exactly `d+1`, and `d+1<=K+2`. At most two digits beyond the last reader
are written, so all included reader root masks are preserved. The precise
central bound is `d+1=2*floor(K/2)+2`; tau through this depth requires one more
target digit because the ordinary map raises valuations by1. A protected
deeper read must be included before applying the contract.

### Sharp count and mixed-depth forms

The exact number of residue balls modulo `q^k` meeting `A_tau` is

    N_k = ceil(q^k/(q+1))
        = (q^k+q)/(q+1),  k even,
        = (q^k+1)/(q+1),  k odd.

There are `N_k-1` off-center passing balls, each of conditional mass
`(q+1)/q^k`, and one central ball with the remaining parity-tail mass.
Therefore any `N_k-1` readers whose depths are all at least `k>=2` preserve
positive support, for every set of roots. The threshold is sharp: use all
`N_k` positive-support balls at depth k. At q=7, the safe counts at depths
2,3,4 are respectively 6,42,300.

There is also an exact **all-target** mixed-depth criterion for the one-root
per reader abstraction. If `d_k` rows have read depth k, then

    every assignment of their root words has positive extension
    iff (q+1) sum_k d_k/q^k < 1.

Equality cannot occur for a finite family, because `q+1` is coprime to q.
The forward sufficient direction is the unconditional union bound on a set
of Haar measure `1/(q+1)`; at depth1 it already excludes any reader, as it
must. For necessity, reorder the q children along the central ray so its
digit is first at odd depths and last at even depths. The passing set is then
the lexicographic initial segment with boundary word
`0,(q-1),0,(q-1),...`, of Haar measure `1/(q+1)`. Sort the available root-ball
depths from shallow to deep. Place the balls consecutively from the left;
each starting position is aligned to its grid because all previously used
balls were at least as large. If the total available Kraft mass exceeds
`1/(q+1)`, some finite initial subcollection covers the entire passing set.
Undoing the tree permutation gives actual q-adic root words.

An equivalent integer proof keeps F full passing nodes and one central ray.
At each depth k, replace F by `q*F+(q-1)*1_(k even)`. If `d_k>=F+1`, use F
rows on the full nodes and one on the central node and the cover is complete.
Otherwise put `F=F-d_k` and continue. If this never succeeds through depth K,
then `F=N_K-1-sum_k d_k*q^(K-k)>=0`, contradicting the strict Kraft excess.

The statement concerns freely assignable reader targets after external
phases are fixed. For a native row whose q-adic orbit has exact order `q^k`,
every word is realizable by a nonzero target root. Distinct reader primes
make the finite target choices CRT-compatible. Necessity for the FULL
unrestricted original norm gates would not follow, because their own deep
exponent digits may repair a root. The pinned full-gate control below
demonstrates one precise scope in which the sharp obstruction is literal.

I independently enumerated the Pareto-minimal prefix covers and compared
all small count vectors: q=3,K=3 (64 checks), q=3,K=4 (576), q=5,K=3 (108).
All agree with the mixed-depth criterion. These are control checks; the
argument above proves arbitrary finite depths.

## 3. Native tight six-reader control and seven-reader obstruction

Run `python native_parity_tree_check.py` (standard library only).

Set `q=7`, `j=0`, `i=5967 u`. The seven actual inert reader primes are

    r:       491, 1471, 1667, 2647, 3823, 4019, 4999
    ord_r9:   49,  147,  833, 1323, 1911,   49, 2499.

Since `5967=3^3*13*17`, every reader has `ord_r(9^5967)=49`.
One literal, compatible positive integer target is

    n = 47439238324030914061535510959111609214267308934738015,
    n = 71 mod216, n = 2 mod7^5.

The first six reader roots are respectively `u=7,14,21,28,35,42 mod49`.
They remove all valuation-2 repairs of the self gate. Their true conditional
lost mass is exactly `48/49`, leaving conditional mass `1/49` and unconditional
mass `1/392`. The ordinary exponent witness

    (i,j)=(2046681,0), u=343

has self valuation exactly 4 and valuation 0 at each of the six reader primes.
The seventh reader at `4999` forbids the central word `u=0 mod49`. Adding that
explicit avoid-root obligation covers the entire true q-gate passing set;
the corresponding pinned block is genuinely empty.

This seventh-row obstruction concerns the true 7 gate PLUS SEVEN EXPLICIT
AVOID-ROOT OBLIGATIONS on the indicated frozen external phase. It is not an
extinction certificate for the seven readers' weaker full norm gates, for
unfrozen exponent phases, or for the entire local model. The witness also has
no ordinary-height control: modular powers verify finite local statements,
not a representation of n by the huge literal positive term 9^i.

Exact script output:

    conditional losses 48/49 1
    true-gate mass 1/8 six-reader survivor mass 1/392
    ordinary exponent (2046681,0) self valuation 4
    reader valuations [0,0,0,0,0,0,1]

## Scope for a next Codex gate

1. Implement prefix-minimal cylinder union with exact rational masses and
   independently replay the seven-row native control.
2. Before eliminating a coordinate, certify that every protected or retained
   row reading it has either been included in the bucket or shown constant.
3. Allow valuation 4 and higher in backfill. For a surviving central prefix,
   take the first later odd shell not blocked by the finite trie; do not force
   valuation exactly 2.
4. Implement the order-packet certificate as a separate sufficient class.
   Report unresolved multi-prime residual orders and resource limits as such.

No result here supplies a fixed-integer global representation or the true
exceptional rate in an ordinary interval.

## 4. A genuinely extinct pinned finite address for the full original gates

The previous seventh-row test can be strengthened by explicitly freezing
the readers' own repair digits. Run `python native_pinned_full_gate_check.py`.
Keep the same seven reader primes and put

    R=491*1471*1667*2647*3823*4019*4999,
    L=5967*R=1460646709876060441197753069,
    J=lcm(7*ord_7(25), {r*ord_r(25)})
     =14672196200705027131831429578105.

The two declared external pins are `i=0 mod L` and `j=0 mod J`. Write i=Lu.
For every reader r, `ord_(r^2)(9)` divides `49L`, while `25^j=1 modr²` for
all pinned j. Thus the reader's exact residue modulo r² depends only on
`u mod49`. Use the same words `a_r=(7,14,21,28,35,42,0)` and choose

    n=71 mod216,
    n=2 mod7^5,
    n=9^(L*a_r)+1+r modr² for each reader r.

One exact target is

    n=158787292571493650750313576337723892085150173706641495.

For every pinned exponent pair, if `u!=0 mod7` then the original 7 gate has
valuation exactly1. If `u=0 mod7`, exactly one listed root word applies and
that reader has valuation exactly1. Therefore this entire pinned finite
address is empty for the full original gates at 7 and all seven readers.
The proof uses only 49 cases and finite target moduli; it does not substitute
avoid-root obligations for true gates.

After removing only reader4999, the ordinary exponent address

    (i,j)=(501001821487488731330829302667,0)= (343L,0)

has valuation4 at7 and valuation0 at the remaining six readers. At4999 it
has valuation1. This supplies a native positive/negative pair at the sharp
depth2 threshold, with a common target and fully declared shared pins.

The six-reader raw mass1/392 is CONDITIONAL on the declared external pins,
measured in the free u-coordinate. It is uniform over all pinned j because
`25^J=1 mod343`, hence the self center remains tau=0mod49 even though higher
center digits can change. The whole two-axis exponent-Haar mass, before
local normalizing constants, is `1/(392*L*J)`. The full verifier explicitly
checks the mod343 condition; a mod49 check alone would be insufficient for
this exact mass claim.

The pins are essential. Releasing the reader self digits restores possibilities
not represented by this 49-cell table. Hence this is an exact structural
countercontrol for frozen-address or unsafe-overwrite arguments, not an
unconstrained finite extinction example and not a counterexample to A303656.
Indeed the SAME target and SAME eight-prime panel have the unpinned ordinary
address `(i,j)=(1,0)`, with `n-9-1=n-10>0` and valuation0 at all eight listed
primes. This last check is explicitly included in the script.

There is a stronger **actual globally represented integer** in the very same
finite target class. Put

    a=41296969999860592246117206380113022422603660233859541,
    b=161197624359221287086599880571578323601494486387153262,
    N_star=10+a²+b².

The script checks exactly that N_star is congruent to n modulo

    217531545355764851882592553660253816324150003348200488,

the complete target CRT modulus. Consequently every one of the pinned
obstructions persists for N_star, but

    N_star = a²+b²+3²+5^0

is an explicit, height-valid A303656 representation outside the pins. The
coordinates were constructed by finding two-square residues for n-10 at
the finite moduli and applying CRT to the two coordinates separately.
This is an actual positive arithmetic countercontrol, not a claim that the
least CRT representative n itself has already been fully decided.

## 5. Unbounded ordinary-parent composition theorem

Let an active native panel be partitioned into repair rows C and hard rows S.
Every repair row q must be ordinary on a chosen axis `A_q in {9,25}`:

    v_q(A_q^ord_q(A_q)-1)=1.

Replace each hard row's true gate by its sufficient avoid-root obligation.
Hard rows may be simultaneous-Wieferich rows or ordinary rows intentionally
handled by avoidance. For q in C and r in S put

    k(q,r)=v_q(ord_r(A_q)).

Require BOTH of the following conditions on the entire unbounded panel:

1. For every q in C,

       sum_(r in S, k(q,r)>0) q^(-k(q,r)) <= 1/(q+1).

   ALL hard readers of the chosen coordinate must be counted; an arbitrary
   ownership subset is not sufficient. The inequality automatically excludes
   depth1 readers.

2. Every hard row r has at least one parent q in C with `k(q,r)>0`.

**Conclusion.** Every finite prime prefix has positive native local Haar
support for every compatible set of targets. There is no bound on the number
of repair rows, hard rows, or total number of read coordinates.

Proof: in a finite prefix, process repair primes in descending order. At q,
all remaining repair rows are smaller than q, so even their complete deep
gates do not read the selected q-adic exponent coordinate. Gather every
remaining hard reader of it. Their finite Kraft sum is STRICTLY less than
`1/(q+1)`: it is at most the global bound, and a rational with denominator a
power of q cannot equal `1/(q+1)`. Conditional on every other coordinate,
the true q gate has passing mass at least `1/(q+1)`; the reader root union
has mass at most this finite Kraft sum. Thus the block has an outside-history
uniform positive extension factor

    epsilon_q = 1/(q+1) - sum_(remaining readers r) q^(-k(q,r)) > 0.

Delete q and these hard rows. Other retained constraints do not read the
integrated coordinate. Descending induction preserves positive support.
Every hard row eventually disappears at one of its ordinary parents, all
of which are smaller than the row and therefore present in the same prefix.
The empty terminal system has mass1, and the original finite stronger
system has mass at least the finite product of the epsilon_q.

An arbitrary finite subpanel can first be augmented by the finitely many
needed ordinary parents below its largest prime; positivity of the augmented
system implies positivity of the original subpanel. The theorem is unaffected
by arbitrary target deep digits. It does not permit additional pins on an
integrated coordinate without rechecking the conditional extension law.

Taking C to be all ordinary active rows and S all active simultaneous-
Wieferich rows gives a transferable sufficient no-finite-extinction condition.
Together with #1684 it gives `V_infinity>0` almost surely under the corresponding
fixed-zero-pattern target law. It has NOT been shown that the full native
prime set satisfies these infinite load inequalities or the parent condition.
Finite-prefix estimates cannot certify an unbounded load without a tail proof.

The nonstrict infinite load threshold is valid for finite extinction only.
At equality a whole infinite bucket can have zero unnormalized surviving mass:
the q-1 allowed off-center sibling words at each depth 2,4,6,... cover
`A_tau` except tau, with total Kraft mass exactly `1/(q+1)`. Every finite
subfamily still has strictly positive mass. No uniform infinite mass bound
is claimed by the composition theorem.

## 6. A literal infinite shared-7 panel, including its own true gate

For every k>=2 define

    F_k = Phi_(7^k)(9)
        = 1 + 9^(7^(k-1)) + ... + 9^(6*7^(k-1)).

It satisfies `F_k=3 mod4` and `F_k=1 mod7`. Therefore it has an inert prime
divisor r_k different from7. Any such divisor has `ord_(r_k)(9)=7^k`:
its order divides7^k; if it divided7^(k-1), the displayed sum would equal7
mod r_k, forcing r_k=7. Thus r_k are distinct and at least `2*7^k+1`.
This proves existence of actual native readers at every unbounded depth,
without factoring these large integers. One may specify r_k as their least
inert prime factor. For k=2, r_2=491 is available and independently checked.

At each depth k>=2 choose between one and five distinct inert divisors of
F_k (if there are fewer than five, choose all or just one). Include the
ordinary self gate q=7. Conditional on every exponent coordinate except
the 7-adic coordinate of i, the self gate has mass at least1/8, and each
depth-k reader root is one ball of mass7^-k. Hence, for EVERY collection
of target addresses, the true7 gate together with ALL the infinitely many
reader avoid-root conditions has exponent-Haar mass at least

    1/8 - 5 sum_(k>=2) 7^-k = 1/168.

With exactly one reader per depth the stronger bound is

    1/8 - sum_(k>=2) 7^-k = 17/168.

This is a simultaneous infinite-panel bound, not a limit of observed finite
success rates. It uses a countable union bound inside one genuinely shared
7-adic coordinate and then Fubini. No reader independence is assumed. The
true norm gates at the reader primes are weaker, so they inherit the same
positive support bound. The theorem controls this structured infinite panel,
not every inert prime.

### The same panel separates positive local mass from ordinary addresses

Choose exactly one r_k per k>=2. Enumerate ALL ordinary nonnegative exponent
pairs as `(i_k,j_k)`. Set the compatible profinite target by

    x_7=2,
    x_(r_k)=9^(i_k)+25^(j_k)+r_k mod r_k²,
    x_p=0 for every other inert model prime p>=7,
    x=71 mod216.

Use arbitrary p-adic lifts of these residue prescriptions. Finite CRT ensures
compatibility of every finite target projection; the product of p-adic rings
supplies the complete profinite target. Every ordinary pair is rejected by
its assigned reader at valuation exactly1. Nevertheless the preceding theorem
gives an infinite exponent-Haar surviving set of measure at least17/168.
That set has empty interior, because ordinary pairs are dense; positive Haar
mass alone cannot supply one ordinary address.

The target is deliberately NOT any ordinary integer. Infinitely many inactive
inert primes exist: for each prime ell=3mod4, ell notin{3,7}, an inert divisor
of Phi_ell(9) has order ell and so is neither7 nor any r_k. An ordinary integer
having all these target coordinates would be divisible by infinitely many
distinct primes and hence be0, contradicting its residue71mod216.

Under the normalization used in #1674, the active local factor is

    C_p * 1_(even valuation),
    C_p=(1+1/p)/(1-1/(p*(p-1))).

Here `sum_k 1/r_k < infinity`, so the product of all active C_p converges
to a finite positive constant. Thus this restricted zero-pattern's normalized
`V_infinity` is strictly positive POINTWISE for this profinite target, not
merely by the almost-everywhere #1684 theorem. The raw separate prefactor
attached to a highly atypical zero pattern is a different object and is not
being asserted finite. No statement about an actual integer n, ordinary
height, or the global exceptional rate follows from this construction.

In particular, every fixed nonzero ordinary integer n has only finitely many
inactive inert rows, since they must divide n. Its active panel is cofinite.
The explicit sparse-active profinite construction above has a very different
zero pattern and cannot be substituted for such an n. The unbounded ordinary-
parent load theorem is a possible tool for a cofinite active panel; verifying
its complete reader loads and parent coverage is still an open obligation.

## General realization of a finite parity trie by pinned native full gates

This is a portability statement behind the explicit7+7-reader certificate.
It is a theorem about DECLARED external pins, not unconstrained extinction.

Let q>=7 be inert and ordinary on one native axis A in {9,25}; write B
for the other axis. Let r_1,...,r_m be distinct inert readers different
from q, with k_r=v_q(ord_r A)>=1 and K=max k_r. Choose any forbidden words
a_r mod q^k_r. Let M be the least common multiple of ord_q A and all

    r * ord_r(A)/q^k_r.

Then q does not divide M, and

    ord_(r²)(A^M)=q^k_r,
    v_q(A^M-1)=1.

Indeed ord_(r²)A is either ord_r A or r ord_r A. M absorbs every part of
that order coprime to q while remaining coprime to q. The second assertion
uses ordinary lifting at q and q not dividing M/ord_q A.

Let J be the least common multiple of ord_(q^(K+2))B and all ord_(r²)B.
Impose the exponent pins

    selected exponent i=M u, other exponent j=0 modJ.

(If A=25, interchange the original i,j names.) Prescribe a common target n
by the pairwise compatible CRT conditions

    n=2 modq^(K+2),
    n=A^(M a_r)+1+r modr²  for every reader r,
    n=rho mod216,  rho in {71,179}.

The root words are arbitrary: every displayed target residue at an inert
reader is a unit, since it is congruent to a sum of two nonzero squares.
All physical moduli are coprime, and n can be taken positive and arbitrarily
large by adding their common product.

For every allowed external phase, the r-th full gate has valuation exactly1
on its entire forbidden word u=a_r modq^k_r and valuation0 on the complement.
There is no hidden reader repair: the pins freeze its label already modulo
r². The q gate has an ordinary analytic center tau, with

    v_q(n-A^(M u)-B^j)=1+v_q(u-tau),
    tau=0 modq^(K+1).

Consequently the exact finite-trie mass computed for center0 is precisely
the raw conditional passing mass of these full native gates after the pins.
The corresponding full two-axis exponent-Haar intersection mass is that
number divided by M J. For a finite word arrangement this proves:

    trie covers A_0  iff  these full gates are extinct inside the pins.

This target precision suffices for exact mass and extinction decisions. A
specific central-tail ordinary witness can require one further target digit,
up to q^(K+3), as in the general backfill rule above; the realization theorem
does not silently supply that higher-precision witness certificate.

Since infinitely many actual readers exist at each fixed q-depth (proved
independently in the main report), any prescribed finite depth multiset can
be populated with distinct actual readers. Thus the sharp mixed-depth count
criterion is also realizable by full native gates under explicitly declared
pins, without relying on a finite prime scan. Nothing here asserts extinction
after those pins are released, or nonrepresentation of the ordinary target n.
