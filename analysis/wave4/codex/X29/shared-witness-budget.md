# CORE-X29 — fixed-target budget from short shared displacements

Inputs: [#3856](https://github.com/Samsen879/a303656/pull/3856) at
42fe4a3af4f247cdc93bb879354ba7f6d6339b7a and
[#3857](https://github.com/Samsen879/a303656/pull/3857) at
585e220abaf54d41d069b7a1f6a92a792cc7eb54.

Fix one target n and a single step-M class inside the rectangle
3^c,5^d < n^beta, with 0 < beta < 1. Write L=log n and let W be any
subset of its labels with strictly positive original residuals r=n-3^c-5^d.
Use step indices on the class. Let F be any set of inert primes p>=P>5
with p not dividing n and with both stepped orders exceeding the corresponding
full side spans. Count a hit only if v_p(r) is odd. Let m_p be the number
of hits on W. Define F_close to consist of p in F for which there are two
hits on W with nonzero step displacement of sup norm at most H (H>=1
integer). All products of primes below count each prime only once.

## Projected products

Orient the pair so its first step difference u is positive. Neither u nor
the second step difference v can be zero: subtracting the hit equations
would then force equality of powers on the other axis. For each allowed
(u,v), write A=3^(Mu), B=5^(Mv), and set q=5^(M max(0,-v)).
Define the following integers at potential starting coordinates c,d:

    F_c = q(A-B) 3^c - q(1-B)n
    G_d = q(A-B) 5^d - q(A-1)n.

All quantities in these formulas are integers after clearing q. For a
starting label in W with its translate also in W, write r' for the residual
at the translate. Direct multiplication gives

    F_c = q(B r - r')
    G_d = q(r' - A r).

If p divides both residuals, A-B is a unit modulo p: equality would
force A=B=1 since n is a unit, contrary to the stepped orders. The matrix
in the last two formulas has determinant q^2(B-A), also a unit. Thus

    min(v_p(F_c),v_p(G_d)) = min(v_p(r),v_p(r')),

using v_p(0)=infinity. Both forms cannot vanish as integers at a physical
pair: A differs from B over the rationals and r>0. For each displacement
let J be the product of all nonzero F_c and G_d evaluated on the starting
coordinate projections of its physical pairs in W. Empty products are 1
and signs may be dropped. Every actual p in F_close divides the product
of these J over the allowed displacements. When all forms are nonzero
one can instead use the gcd of the two axis products for that displacement.
The valuation identity certifies simultaneous divisibility, and separate
valuation tests on the original two residuals certify oddness. In particular,
oddness of the minimum alone is insufficient.

This is a joint bound at the original fixed n. The unprojected product
would charge up to CD starting labels per displacement, where C,D are the
side lengths. The projected product charges at most C+D. More precisely,

    sum_(p in F_close) log p
      <= sum_(u,v) log |J(u,v)|
      = O_beta(H^2 (1+L/M) (L+MH)).

Indeed there are at most 2H^2 oriented displacements, each coordinate
projection has at most its side length, and every nonzero form has log
absolute value at most L+O(MH+1). For 1<=M<=L and MH<=L this gives
O_beta(H^2 L^2/M). Exact evaluation needs only starts with both endpoints
in W. The order hypothesis gives at most one true starting pair modulo
each prime per displacement, since the two linear equations determine
the two powers uniquely.

A cross-axis elimination with fixed c,d adds no constraint beyond the
shift difference and one original residual at generic primes. In fact
F_c+G_d=-q(A-B)r, and the matrix above is invertible at every eligible
pair. The saving comes from multiplying on coordinate projections before
summing over displacements.

## Consequence on the surviving menu

Take the single repaired class of #3856, with M=L^o(1),
P=exp(L^alpha) and 2/3<alpha<1. Start from its labels without any low
odd inert valuation and remove labels hit by the exceptional high primes
of #3857. Call the resulting set W. If the low-prime survivors have
positive relative density, then |W| is of order L^2/M^2. Use all remaining
eligible high primes in F and let J_1 be the count with m_p=1. Let F_far
contain those with m_p>=2 and no close pair. The short-box bound in #3856
gives m_p <= K_beta L^2/(log p)^2. Hence failure at all labels in W
requires

    |W| <= J_1 + K_beta L^2 sum_(p in F_far) (log p)^(-2)
              + O_beta(H^2 L^(4-3alpha)/M).

Here F_close contributes at most K_beta L^(2-3alpha) times its log mass,
including hits far from its selected short pair. Each singleton can cover
only one surviving label. A strict reverse inequality (with the
corresponding explicit short-box constant and exact product bound)
certifies representation at this n by the two-square criterion.

For 0<delta<3alpha/2-1, choose
H=floor(L^(3alpha/2-1-delta)/sqrt(M)). Then F_close has log mass
O_beta(L^(3alpha-2delta)/M^2) and covers O_beta(L^(2-2delta)/M^2)
labels. This saves a power against even the mandatory mass scale of
#3856 on the short-sharing part. For example, if J_1 falls short of
|W| by a fixed fraction, the remaining far-shared primes must supply log
mass of order at least L^(3alpha)/M^2. The estimate leaves that mass and
the singleton count uncontrolled for arbitrary n. A prime with only
distant partners need not divide any of the short-displacement products.

The classification is relative to W throughout. In particular a singleton
here has exactly one actual odd hit on W even if it has divisibility hits
of even valuation, or further odd hits on discarded labels. A zero
residual elsewhere already represents n. This result leaves A303656 open.
