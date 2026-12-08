# CORE-X25 — odd-witness mass at bounded stepped order

Base: wave4/integration at 7ea0bae8525f603dd5c70a12a83c3bc7918376f8.
Input: #3856 at 42fe4a3af4f247cdc93bb879354ba7f6d6339b7a.
Use its short-box incidence bound and repaired residue classes.

Fix 2/3 < alpha < 1, 0 < beta < 1 and set L=log n, P=exp(L^alpha).
Let S be the labels in the repaired step-M class of #3856, with
|S| asymptotic to beta^2 L^2/(M^2 log 3 log 5), M=L^o(1). All
residuals r_s=n-3^c-5^d on S are positive for sufficiently large n.
The result also applies to the fixed tile union of #3856 with M=30,
using its constant lower bound on the size.

Let V be the subset of S with no actual odd inert valuation at p<P.
Define E as the set of primes p>=P that are inert, occur with odd
valuation in at least one r_s on V, and satisfy either p|n or
min(ord_p(3^M),ord_p(5^M))<=H. Here H is an integer >=1.
Let F have the same actual witness requirement on V and consist
of the remaining primes p>=P. All masses count distinct primes.

The product of E divides

    n * product_{k=1}^H (3^(Mk)-1)(5^(Mk)-1).

Indeed p|n is accounted for by n. Otherwise a base of stepped
order k contributes its factor at k. Consequently

    sum_{p in E} log p <= L + (M log 15) H(H+1)/2.

This bound is on the squarefree odd-witness divisor of the actual
residual lcm for V. The product identity applies to the same V for
both bases, including primes with small order in only one base.

By the short-box bound in #3856, the number of labels in V hit by
any set J of high primes is at most K_beta L^2 sum_{p in J}(log p)^(-2).
That bound holds for fitting primes too: its proof only uses the
short-box determinant and the characteristic-zero line bound. For
p|n the same proof gives at most one hit per box. Thus these labels
number at most K_beta L^(2-3 alpha) times the mass of J.

For any fixed 0<eta<(3 alpha-2)/2, take
H=floor(L^(3 alpha/2-eta)/M^(3/2)). Then H/(L/M) tends to infinity,
and the E mass is O(L+L^(3 alpha-2 eta)/M^2). In particular E hits
o(|S|) labels. If |V|>=epsilon |S| for fixed epsilon>0 and all the
residuals on V fail to be two squares, then

    sum_{p in F} log p >= c_{beta,epsilon} L^(3 alpha)/M^2

for all sufficiently large n. Indeed every failure has an odd inert
valuation, and E accounts for at most epsilon |S|/2 labels. This
reduces the mandatory mass to primes of simultaneously superlinear
stepped order. It uses no aggregate estimate on fitting primes and
no independence between witnesses. The estimate for E alone saves
a power compared with |S| L.

There is also a restriction on the incidences of each prime in F.
In step indices i,j on any single class, its hit set has no repeated
nonzero ordered displacement. To prove this, put X=3^c, Y=5^d in
F_p, and for a displacement (u,v) let A=3^(Mu), B=5^(Mv), allowing
negative powers. A hit and its translate satisfy X+Y=n, AX+BY=n.
If A=B, then n is nonzero modulo p and forces A=B=1. Because each
stepped order exceeds the full side length in step indices, this
would force u=v=0. If A differs from B, the two equations uniquely
determine X,Y. The same order condition makes (i,j) -> (X,Y)
injective on the class, so the starting hit is unique. This
argument applies to all divisibility hits and hence to actual odd
witnesses. In a fixed tile union it applies within each class.

The bound leaves the mass of F and the size of V open in general.
It does not prove the conjecture or produce a counterexample.
