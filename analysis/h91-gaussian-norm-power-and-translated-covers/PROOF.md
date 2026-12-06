# Frozen H91: Gaussian-norm parametrization obstructions

Baseline: 21ca85cc4eb2058ea165ceedabeb60425532a54d. The literal E,S and
gate data are in verify_h91.py. The source h91_crossphase.py in PR #2137
has SHA-256 5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70.
Scope: https://github.com/Samsen879/a303656/pull/2136 and
https://github.com/Samsen879/a303656/pull/2137.
Run python3 -I -B verify_h91.py using Python 3.8+. It checks the nine
integer identities, 47 negative gates, unchanged exact e=73 residue,
square-class data, rank-zero descent and torsion. No extra package is
needed. These are parametrization exclusions, with no new pointwise
H91 norm exclusion or tenth witness claimed.

## Statements

Set K=Q(sqrt(10)), G=K(i), gamma=39480499+12484830 sqrt(10),
T_t=gamma^(E+St), Z(T)=(T-T^(-1))/(10 sqrt(10)), and
N(T)=500 Z(T)^4+180 Z(T)^2. Thus W=(N+25)/5.
The twenty unresolved offsets in [0,44] are
2,3,4,6,7,8,9,10,11,12,14,15,19,20,21,22,23,25,33,35.

For every such j, N(xi U^m)+j is not a Gaussian norm over K(U)
for m>=1 and xi a nonzero square in K. Xi may be arbitrary for odd m,
and for every m if j != 20. The obstruction persists through any
additional odd-degree algebraic base change. In the literal progression
t=a+mv, take xi=gamma^(E+Sa) and U=gamma^(Sv). E and S are even,
so xi is a square. Success of a fixed function pair at infinitely many
distinct U would force a rational-function identity.

For j=25 there is a second, nonmonomial exclusion: W at T=a+b U^m
is not a Gaussian norm over K(U) for every a in Q minus {0}, every b
in K minus {0}, and every m>=1.

## The irreducible places

Expansion gives
F_j(T)=2000 T^4(N(T)+j)=T^8+356 T^6+(2000j-714)T^4+356 T^2+1.
A real irreducible factor over G with odd multiplicity obstructs the
norm g*conj(g): the factor is fixed by conjugation, so its valuation
in that norm is even. The factor never lies in T when F_j(0)=1.

For d=81-5j put v=-178+20 sqrt(d); a root beta satisfies
beta+1/beta=v, then theta^2=beta. When d is nonsquare in G, the norms
of v-2 and v+2 from G(sqrt(d)) are 2000j and 2000j-1424.
A nonzero rational number is square in G exactly in square class
1,10,-1,-10, by its three quadratic subfields. Thus if
d, 5j, 125j-89, and 5j(125j-89) are nonsquares in G, all three
of v-2, v+2, v^2-4 are nonsquares in G(v). The last test makes
beta quadratic over G(v) with conjugate beta^(-1). If beta=s^2,
then sigma(s)=+/-1/s, and (s+sigma(s))^2=v+2 or v-2 in G(v).
Hence beta is nonsquare and theta has degree 8 over G.

In particular for F=F_25, v=-178+40 sqrt(-11) has degree 2 over G.
The norms of v-2 and v+2 are 50000=100^2*5 and 48576=8^2*759,
where 759=3*11*23. The product has class 3795. None of 5,759,3795
lies in the four rational square classes of G. Thus the degrees
over G in the tower v,beta,theta are 2,4,8 and F is irreducible.

The replay verifies the generic tests at the other eligible j.
The four exceptions are:
* At j=2,8, only the test for the norm of v-2 fails. If v-2 is
  square, the constant coefficient of its root in the basis
  1,sqrt(d) has square -90 +/- m sqrt(10), with m=10,20. An element
  of K is square in G only when it or its negative is square in K.
  The norms of both candidates and their negatives to Q are 100d,
  nonsquare. This restores the required test.
* At j=9, use v=-58. The three nonsquares in G are -56,-60,3360,
  and the selected quartic T^4+58T^2+1 is distinct from the other.
* At j=20, select P(T)=T^4-2 sqrt(10) T^3+198 T^2+2 sqrt(10) T+1.
  Take tau=sqrt(10)+sqrt(-190), then theta^2-tau*theta-1=0.
  The G(tau)-to-G norm of tau^2+4 is 38576, nonsquare. The conjugate
  of theta is -1/theta. If theta=s^2 then (s+sigma(s))^2=tau +/- 2i
  is square in G(tau). Its norm is 196 +/- 4 sqrt(-10). Neither
  that element nor its negative has square norm to Q in Q(sqrt(-10)):
  the norm is 38576. Since G=Q(sqrt(-10))(i), neither is square in G.
  Hence theta is nonsquare in G(theta), P has degree 4 over G, and
  the two real quartic factors are distinct.

## Exact Capelli/dyadic and odd-degree descent steps

Over a field L containing i, start with a nonsquare b0 and choose
b_(k+1)^2=b_k. Each step is quadratic: the norm of b_(k+1) down
one step is -b_k, which is nonsquare because -1 is square. A square
upstairs would have square norm. Induction gives degrees 2^k and
irreducibility of X^(2^k)-b0.

For T=xi U^(2^k), the beta cases use U^(2^(k+1))=beta/xi^2 over
G(beta), with beta/xi^2 nonsquare. The j=20 case uses U^(2^k)=theta/xi
over G(theta), with xi square. In each case the root field contains
beta or theta via the defining equation and its total degree equals
the degree of the substituted polynomial factor. This is the exact
degree argument for the Capelli composition. Distinct factors stay
coprime after substitution, and T^4 in the clearing identity does
not vanish at these factors.

For an odd-degree extension of degree d, take the field norm in a
prospective Gaussian identity g*conj(g)=f. The extension is linearly
disjoint from the quadratic constant extension, so taking norms
commutes with conjugation and gives f^d as a Gaussian norm downstairs.
Divide by f^(d-1), itself a square. This handles the odd part of m.
For odd m it applies directly to T=xi U^m with arbitrary xi.

## All nonzero rational translated centers

For a in Q minus {0}, F(a)>0 by the reciprocal identity below. Its
2-adic valuation is even: the constant dominates when v_2(a)>0;
the leading term dominates when v_2(a)<0; and any 2-adic unit has
F(a)=16 mod 32. The last check requires only the odd residues modulo
32, including for rational 2-adic units. Thus among the rational
square classes 1,10,-1,-10 of G, the only remaining possibility is 1.

If F(a)=w^2 over Q, set z=a-1/a and w0=w/a^2. Then
w0^2=z^4+360z^2+50000, so (z^2,z*w0) lies on E:
y^2=x(x^2+360x+50000). The 2-isogenous E' has A=-720, B=-70400.
For y^2=x(x^2+A*x+B), the descent x-class of a nonzero x is a
squarefree divisor d of B and requires a primitive solution of
W^2=d*u^4+A*u^2*v^2+(B/d)*v^4. Outside B, any odd valuation in x is
impossible by the equation; write x=d*(u/v)^2 to obtain the quartic.
The class map is a homomorphism by the line-intersection product of
the three x coordinates; (0,0) has class B and infinity has class 1.
The isogeny to E' has x-coordinate (y/x)^2 and kernel the origin and
(0,0). A nonzero square x'=s^2 on E' lifts by solving
x^2+(A-x')x+B=0 with discriminant y'^2/x'; choosing sign matches
the y-coordinate. The dual is obtained by the same formula and
scaling x by 4, so the two class images are the respective quotients
by the opposite isogenies. Both zero points have nonsquare B class.

On E, x cannot be negative. Classes 2,10 fail mod 16, leaving 1,5.
On E' divide the candidate classes by the known class -11.
Representatives -1,+/-2,+/-5,+/-10 fail mod 2048,125,25,256
respectively, leaving 1,-11. The tests exhaust primitive pairs by
scaling to (u,1) or (1,v) with p dividing v in the latter.
The composition of the isogenies is [2]. The dual kernel has size 2
modulo the first image since -11 is nonsquare, so [E(Q):2E(Q)] is
2*2/2=2. As E has one nontrivial rational 2-torsion point, its rank
is zero. Good reductions at 3,7,13 have orders 4,6,14; prime-to-p
torsion injection gives only infinity and (0,0). Then z=0 forces
a=+/-1 and F(a)=50000 is nonsquare. Hence F(a) is nonsquare in G
for every nonzero rational a.

Now N_(G(theta)/G)((theta-a)/b)=F(a)/b^8 is nonsquare in G.
The dyadic degree argument, with U^(2^k)=(theta-a)/b, makes
F(a+b U^(2^k)) irreducible over G. Odd-degree descent finishes m.
Here again the clearing factor cannot cancel the selected place.
This proves the translated-chart exclusion, not a conclusion about
W at any individual frozen index.

For another quadratic T-map with discriminant D(T), a necessary
test at the degree-eight theta-place is -D(theta) square in K(theta).
Indeed D has a representative of degree at most two and cannot vanish
at theta. The only nonsplit quadratic fiber that removes this selected
obstruction has residue field K(theta)(i). A surviving cover still
needs an actual frozen lift and integer norm coordinates.
