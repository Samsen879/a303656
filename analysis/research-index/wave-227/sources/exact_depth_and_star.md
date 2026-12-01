# Exact reader-depth infinitude, an infinite native star, and a critical comb

The exact-depth infinitude argument was proposed by the root agent and was
independently adversarially audited here. It is elementary and unconditional.
The star estimate was independently derived by the bucket agent and this
audit; no target independence or independently resampled source phases is used.

## 1. Infinitely many inert readers at every fixed depth

Let A be either9 or25. Let q>=7 be any prime with q=3mod4, and let k>=1.
Then infinitely many primes p=3mod4 satisfy

    v_q(ord_p(A))=k.                                           (1)

More generally the proof works for A=1mod4 with q not dividing A(A-1).

### A finite-set escape construction

Let S be ANY finite set of primes satisfying (1). Every p in S exceeds q.
Write

    ord_p(A)=q^k d_p,
    w_p=v_p(A^ord_p(A)-1).

Thus q does not divide d_p and d_p<p. Process p in S in increasing order.
Starting with M=1, choose an exponent epsilon_p in {0,1} as follows:

    if d_p divides the current M, set epsilon_p=w_p mod2;
    otherwise set epsilon_p=0;
    replace M by M*p^epsilon_p.

Whether d_p divides the final M is already decided when p is processed:
all prime factors of d_p are below p, so no later chosen factor can change it.
Also p itself does not divide d_p.

Now define the positive integer

    N = Phi_(q^k)(A^M)
      = (A^(M q^k)-1)/(A^(M q^(k-1))-1).

Because A=1mod4, N=q=3mod4. We show every inert prime of S has even valuation
in N, while q does not divide N.

Let r0=ord_q(A). For A=9 or25 and q>=7, r0>1. Choose a prime ell0 dividing
r0. Then ell0<q, whereas M uses only primes p>q. Thus r0 does not divide M,
so A^M is not1 modulo q. The geometric sum defining N is therefore1 moduloq.

For any prime p!=q dividing N, A^M has order exactly q^k modulo p. Indeed its
q^k-th power is1. If its q^(k-1)-st power were1, the geometric sum would be
q modulo p, which is nonzero. Because q does not divide M, exact order q^k
is equivalent to v_q(ord_p(A))=k together with d_p|M.

For p in S with d_p not dividing M, N has valuation0 at p. For p in S with
d_p|M, the denominator in the displayed quotient is nonzero modulo p, and
odd-prime LTE gives

    v_p(N) = w_p + v_p(M/d_p)
           = w_p + epsilon_p,

which is even by construction. Primes dividing A cannot divide N either.
Thus if all inert prime divisors of N belonged to S, every inert valuation
would be even, forcing N=1mod4. This contradicts N=3mod4. An inert prime
outside S therefore divides N with odd valuation, and by the order argument
it satisfies (1). This proves (1), without Chebotarev, a Wieferich assumption,
or a density hypothesis.

### Effective meaning and a finite check

The construction of M uses only finite primality/order/lifting computations.
It supplies an explicit integer whose factorization must contain a new reader.
It is not a practical height bound: N may have enormous digit length. One
can instead define each new reader as the least eligible prime outside a
given finite set; (1) proves that finite search eventually terminates, without
giving a useful time bound.

`exact_depth_infinitude.py` does not materialize or factor N. For A=9,q=7,k=2,
S=[491,1471,1667], it obtains M=491 and checks the cyclotomic sum modulo just
the necessary prime powers:

    p       ord_p9   d_p   w_p   epsilon_p   v_p(N)
    491       49      1     1       1          2
    1471     147      3     1       0          0
    1667     833     17     1       0          0

It also verifies N=3mod4, N=1mod7, and a supplied outside prime4019 has
ord_4019(9)=49 and v_4019(N)=1. This exercises both branches of the M rule
and uses no expanded prime search.

## 2. A genuine infinite native star with uniform positive mass

Let q be an inert prime ordinary on axis A=9 or25, meaning
v_q(A^ord_q(A)-1)=1. Retain the original two-axis Haar exponent space.
Choose distinct inert physical reader primes r, grouped by

    k_r=v_q(ord_r(A))>=2.

Fix arbitrary full target coordinates at q and all readers. Condition on all
source exponent coordinates except the chosen axis's q-adic coordinate u.

The self q gate has conditional passing probability either1 (outside its
root phase) or exactly1/(q+1). In the latter phase the passing set is

    A_tau={u:v_q(u-tau) is odd} union {tau}.

For any reader r at depth k_r, its first-digit root condition either has no
solution in u or is exactly one cylinder modulo q^k_r. Its conditional Haar
mass is therefore at most q^(-k_r). This remains true for arbitrary other
source coordinates and arbitrary targets; the reader roots need not be
independent.

By a countable union bound, the self gate together with ALL reader avoid-root
conditions has conditional passing mass at least

    1/(q+1) - sum_r q^(-k_r).                                 (2)

Passing each avoid-root condition implies passing that reader's full true
parity gate at valuation0. Formula (2) is thus also a lower bound for all true
gates. It holds pointwise in every fixed external source history and then
holds unconditionally by Fubini.

In particular, at most q-2 readers at EACH depth k>=2 gives the positive
uniform floor

    1/(q+1) - (q-2)/(q(q-1)) = 2/[q(q^2-1)].                  (3)

For q=7 this is1/168 with up to5 rows at every depth. The exact-depth theorem
in Section1 guarantees enough actual distinct inert reader primes at every
depth, so this is a genuine unbounded native prime panel. With one reader
per depth, the lower bound is17/168. Neither assertion requires a numerical
factorization of the relevant cyclotomic numbers.

This controls a subpanel, not all inert primes. In fact Section1 shows that
the complete native panel has infinitely many readers at each fixed depth;
a fixed count-only budget cannot cover that full panel.

### Pointwise local normalized limit for this restricted panel

Each selected reader has r>=2q^k+1 because A is a square. Thus a bounded
number per depth has sum_r1/r<infinity. The active local normalizers
C_r=(r^2-1)/(r^2-r-1) consequently have a finite product. The raw survivor
mass is decreasing with the panel and remains above (3), so its limit exists
and is positive. Therefore the corresponding V limit is finite and positive
for EVERY target assignment, not merely almost surely.

The separate zero-bit prefactor A(z) need not be finite when all other inert
primes are declared inactive. No full actual-integer profile or density is
asserted. If retained constraints do not read u, (2) also gives a support-
preserving conditional elimination rule; every reader that does read u must
be included in the charged block.

## 3. Sharp mixed-depth count threshold

For a finite family of arbitrary root cylinders with depths k_r>=2,
the condition

    (q+1) sum_r q^(-k_r) < 1                                 (4)

guarantees positive conditional support under A_tau. This is sharp as a
criterion depending only on the depth multiset: if (4) fails, placements of
the cylinders exist that cover A_tau completely.

One constructive proof uses K=max k_r. The number of depth-K prefixes meeting
A_tau is

    c_K=ceil(q^K/(q+1)).

Its finite rooted prefix tree is isomorphic to an initial lexicographic block
of c_K leaves: along the central ray, alternate between q-1 full children
plus one partial child, and one partial child only. Permuting children preserves
all cylinder depths. Sort the supplied depths increasingly and place aligned
blocks of lengths q^(K-k_r) consecutively from the start. Alignment holds because
these lengths form a divisibility chain. They cover the first c_K leaves exactly
when their total length reaches c_K; unused readers may be ignored. Since the
total length is an integer, this condition is equivalent to failure of (4).

For a finite family equality in (4) is impossible, since its left side has
denominator a power of q and gcd(q,q+1)=1. Equality can occur for an infinite
family, and the boundary then needs a separate statement.

## 4. A critical infinite comb, realized by actual full native gates on a fibre

For q=7, the six words

    u=tau+a*7^(2m-1) mod7^(2m),  a=1,...,6,

at every m>=1 partition A_tau minus its central point tau. Their total root
mass is1/8, so the conditional loss under the self gate is exactly1. Every
finite initial segment still has positive conditional mass; after m<=M,
the remaining conditional mass is7^(-2M), and raw self-gate mass is
1/[8*7^(2M)]. The infinite survivor is only tau.

The exact-depth theorem makes this an actual native full-gate construction
on a declared common external fibre. Use original labels9^i+25^j and fix

    j=0 in Zhat,
    i_l=0 in Z_l for every l!=7,
    i_7=u.

Set the self target x_7=730=9^3+1. On this fibre the self gate is exactly A_3,
since v_7(730-9^i-1)=1+v_7(u-3), with the equality point allowed.

For each needed word a mod7^k choose a distinct inert reader r with
v_7(ord_r9)=k. Write ord_{r^2}(9)=7^k d'_r, gcd(d'_r,7)=1. Let I_r(a) be
the unique exponent class satisfying

    I_r(a)=a mod7^k,    I_r(a)=0 mod d'_r.

Assign

    x_r = 9^I_r(a)+1+r mod r^2,

and fix any full unit lift. On the declared fibre, the true reader gate has
valuation1 exactly on the specified word and valuation0 outside it. This is
a full parity-gate realization, not merely an avoid-root model.

Choose the critical comb words centered at tau=3. The infinite survivor in
the fibre is the single profinite exponent i with i_7=3 and every other
component0, together with j=0. That i is not an ordinary integer: an ordinary
integer with even one other complete prime-adic component0 would be0, whose
7-adic component is not3.

For a finite comb prefix M, take an ordinary exponent i by CRT with
i=3+7^(2M+1) mod7^(2M+2), and all required finitely many non-7 order components
zero; take j=0. Its self valuation is exactly2M+2, all included reader
valuations are0, and a positive finite congruence neighborhood survives.

Crucial scope: the common infinite external fibre fixes infinitely many
source coordinates and has Haar measure0 in the full two-axis exponent space.
This is NOT unconstrained full-panel finite extinction or an actual integer
counterexample. It is an exact native structural countercontrol against
promoting finite shared-bucket positivity to a uniform positive infinite
fibre mass or an ordinary common address.

## 5. Independent pinned finite control

`pinned_panel_verifier.py` verifies the bucket agent's eight-row pinned
certificate directly from literal L,J,n values. It does not share the CRT
constructor or order generator. Modular powers prove the required periods
and all49 cells fail at an odd valuation1.

For the SAME target n and the SAME eight primes, releasing pins admits the
ordinary pair(i,j)=(0,1), with every panel valuation0. The bucket agent's
stronger N*=10+a^2+b^2 certificate was also independently checked: N* has
354bits, has the same target residue modulo the whole certificate modulus,
and has a literal ordinary-height representation outside the extinct pinned
block. Thus the pinned obstruction cannot be mistaken for an A303656
counterexample.

