# A coefficient and height interface for the native D13 phase bounds

This result fixes receiver 1694572635 at original main
21ca85cc4eb2058ea165ceedabeb60425532a54d. It intersects, on
the literal physical bridge, the R8-02 depth bounds of #3456
with the E2/E4 signed 11305-phase hypotheses of #3429. It
uses the two original squares. The theorem concerns hypothetical
known-line divisions that also have actual original stock axes.

## Literal phase intersection

Write m0=22610, g=3^m0, F=f34, G=f36, H=F*G and S=g*H*N.
Each original candidate has

    d'=3^(m0-tau)*J*e,  t'=3^tau*(H/J)*k,
    J in {F,G},  e*k=N,  T'=t'-13*d', V'=t'+13*d'.

The R8-02 bounds are tau<=3572 for F and tau>=19040 for G.
Away from tau=m0/2 the valuations of T',V' are both
min(tau,m0-tau), since N, F, G and 13 are prime to 3.
The inherited signed division statement, with multiplier
m=ell^j congruent to sigma mod 11305, gives

    v3(T')=v3(V')=3124,
    v3(Delta)=6248+lambda_i+v3(m-sigma),    lambda_i>=1,
    Delta = T'^2-T_*² = V'^2-V_*² = L_*²-L'^2 = M_*²-M'^2.

The resulting literal phases are exactly F tau=3124 and
G tau=19486 as necessary possibilities. This does not import
conditions on a rational point whose integer axes have not
been reconstructed.

## Exact stock-coefficient identity and a complete depth cut

Let r=3124, H0=3^r*G, J0=3^(m0-r)*F, and K0=13*J0*N.
Write ks=t_*/H0 for the actual original F-anchor coefficient.
For the candidate put z=k in F or z=13*e in G. In both
branches the unordered pair {t',13*d'} is {H0*z,K0/z}.
The other side uses the literal quotient e*k=N. Thus

    Delta*z²*ks² = (z²-ks²)*(H0²*z²*ks²-K0²).

This is an exact integer identity obtained by
subtracting the two expressions for T² as
t²+(13d)²-26S. Since z and ks are 3-units,

    v3(Delta) = 6248+v3(z²-ks²).

The normalized reciprocal term is divisible by 3^32724.
There is no loss of valuation at a high-depth boundary.
In particular for a given multiplier, the low coefficient
must satisfy

    z = ±ks mod 3^(lambda_i+v3(m-sigma)).

This is a composable condition on k or e in the physical
stock box. The scaling by 13 in G is mandatory.

The original endpoint cut t0<=t'<=t1 gives the closed boxes

    F: ceil(t0/H0) <= k <= floor(t1/H0),
    G: ceil(J0*N/t1) <= e <= floor(J0*N/t0).

They put F's z strictly above ks and G's z strictly below ks.
For either box let u be the least exponent with 3^u greater
than its width. The two coefficient residues have at most
one representative each. This exact endpoint rule leaves:

| Stock | u | Coefficient class with an interval representative | Divides N | Excluded v3(Delta) |
|---|---:|---|---|---|
| F | 1605 | k=-ks mod 3^1605 | no | >=7853 |
| G | 1602 | e=13^(-1)ks mod 3^1602 | no | >=7850 |

The other sign has an empty interval in each row. The receipt
gives the exact candidate and remainder digests. The
reconstruction is a closed-interval CRT calculation, with
no enumeration of divisors and no new lattice reduction.
For a genuine three-loss packet Delta=C*D²*h with v3(C)=6249
and 3 not dividing D, this gives v3(h)<=1603 on F and
v3(h)<=1600 on G. All lower-depth cases remain subject to the
rest of the original tests.

## Composing the R8 coordinate with W retention

Choose the auxiliary signs lambda,mu of the two literal
square roots L',M' so both are 1 mod 3. R8 uses the q coordinate

    a0=alpha/g, q=(mu-lambda)/g, q*(mu+lambda)=a0.

Let qs be the coordinate on the literal anchor with this same
unit convention. In particular all q here satisfy q=2 mod 3.
The following exact identities make the composition possible:

    g*q²-a0 = -2*q*lambda,       g*q²+a0 = 2*q*mu,
    4*Delta*q²*qs² = (q²-qs²)*(a0²-g²*q²*qs²).

The second identity follows by
subtracting the two values of
g²*q²+a0²/q²=2*(L'^2+M'^2). Since 3 does not divide a0,
q and qs are 3-units, q+qs is a unit, and the second factor
on the right is a unit at 3. Thus v3(q-qs)=v3(Delta).

Any retained W cofactor d_W divides both the hidden and
anchor W. Use the minus sign in the first identity for E2
and the plus sign for E4. Since d_W is prime to g,
d_W divides q²-qs². If both curves retain their W cofactors
on the same native point, use their lcm. The replay verifies
that the actual W stocks are pairwise coprime and each is
coprime to qs. In particular the same inequalities apply to
the product of the two W cofactors.

Let Q be the union of the signed, inclusive integer boxes of

    |q| = (sqrt(L'^2+alpha)+L')/g
    or  (sqrt(L'^2+alpha)-L')/g

for L0<=L'<=L1<0. The first branch is increasing in L'
and the second decreasing. All endpoint floors and ceilings
are computed with integer square roots. As Delta>0 on this
bridge, q²-qs² cannot vanish. The exact necessary bound is

    lcm(retained W cofactors) <=
        floor(max_(q in Q)|q²-qs²| / 3^6249).

Also, odd retained prime powers must belong wholly to one of
q-qs or q+qs because they are coprime to qs. This yields the
factorization-free signed allocation test for a proposed q.
The minus-side cofactor has an extra divisor 3^6249 in
q-qs. Therefore any single retained prime power is bounded by

    max(max_(q in Q)|q+qs|,
        floor(max_(q in Q)|q-qs|/3^6249)).

The unrestricted one-line retained-W bound has 64845 bits
and the single retained prime-power bound 37376 bits. The
prior squared product bound from the same physical Delta
ceiling has 68244 bits, and after allowing the mandatory
T lock 1839109 it is still strictly above the new W bound.
These are exact inequalities for a proposed stock allocation.
They do not assert that either W stock has a divisor in the
newly vetoed size interval.

If both original signed projections divide the matching
anchors with the same multiplier and phase sign, R8-02's
oriented component formula also gives opposite 3-residues
for the two original roots. In fact their component exponents
are those of the original anchor times sigma, namely
sigma*(6248,-6248), modulo 45220. The formula is
-2*tau*(L' mod 3 or M' mod 3), with each unit represented by
+1 or -1. Because tau is ±3124 modulo m0, the two residues
must be opposite. Both auxiliary roots being 1 mod 3 then
forces the short box |q|=(M'+L')/g. On this common-point
scope the W lcm bound has 64843 bits. A single-line conclusion
does not require this synchronized sign hypothesis.

## Native replays and scope

The checker reconstructs both original seven-row receivers,
retains both Gaussian norms, heads, ordinary height, 49
exact valuations and 42 inert conditions, and checks the
original W,T,V stock hashes and all four signed endpoints.
It uses the ten R8-02 rows via their immutable accepted
receipt. It does not independently re-run that archive.

The genuine F and G real-axis controls at tau=4717 and 17895
replay with exact k=N/e and both physical cuts. Both original
square pairs fail and both differences have valuation 6248.
A second adverse exchanges the literal anchor plus factors.
It has G tau=19486, exact e*k=N, and v3(Delta)=6249, but
T is negative and t is below the directed cut. This is a
native reason the coefficient transport does not transport
physical points.

See sources.json for the exact public commits, source paths
and byte pins. Place the five named inputs under an input
directory and run:

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py /path/to/inputs | cmp receipt.json -

The read-only replay verified the hash of the entire original
bridge file before using its two stored boundary integers.
This is a local, source-only increment with no new genus-two
coset claim or remote changes.
