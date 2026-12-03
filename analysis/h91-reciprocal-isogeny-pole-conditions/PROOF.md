# H91 relative-norm fiber: four cosets and independent pole conditions

Keep the exact cofactor and orientation of all six allocations in
[#3208](https://github.com/Samsen879/a303656/pull/3208).
Use the reciprocal-fiber criterion of
[#3258](https://github.com/Samsen879/a303656/pull/3258) and its
elliptic model in [#3262](https://github.com/Samsen879/a303656/pull/3262).
For nonzero rational c=4B let s=sqrt(-11), H=Q(s),
u=z^2, and alpha=u+u^(-1)=-178+40s.
The actual condition is that u-c be square in the original root field.
The following subgroup and denominator conditions are necessary, not
sufficient, and do not decide arbitrary integer cofactors.

## Four squareclass cosets

The first necessary condition is D(c)=c^2-alpha*c+1=(R+Ss)^2 in H.
On E: y^2=x(x^2-6160x+9487500), put D_x=x^2-6160x+9487500. The
maps of the earlier elliptic model simplify to

    R=(x^2-9487500-89y)/(D_x-x), S=20y/D_x, c=-RS/20.

The inverse can be read from V=((400-S^2)R+1780S)/20,
x=3080+10(V+20)/S^2, y=S D_x/20. The omitted cases are S=0,
which gives c=0, and S^2=400, which forces c=-4401/178 and is
excluded by the odd denominator valuation at the good prime 89.

Let A_±=alpha-2c±2(R+Ss) and B_±=2-alpha*c±2(R+Ss). Actual
splitting requires one of these four divided by delta in
{1,10,11,110} to be square in H. Their rational norms, in order,
are

    48576*(y+x)^2/[x*(x-3036)^2],
    50000*(y-x)^2/[x*(x-3125)^2],
    16*x^2*R^2/D_x,
    151800000*R^2/D_x.

To verify the first two, divide A_+ by 1+y/D_x and A_- by
1-y/D_x. The imaginary coefficient is 40 in each, and the real
parts are (-176x+180*3036)/(x-3036) and
(-180x+176*3125)/(x-3125); expanding the two rational norms gives
the formulas. For B_+ use t=y/D_x and
(1-t^2)R^2+178tR=1+4400t^2, then expand under conjugation.
The last follows from B_+B_-=c^2(alpha^2-4).
These read as the four squareclasses 759[x], 5[x], [x], 3795[x],
so at most one trace can pass even this necessary test.

The 2-isogenous curve E' is Y^2=X(X^2+12320X-4400). The standard
x-squareclass map takes O to 1, the rational 2-torsion point to
the squareclass of the constant coefficient, and all other points
to their x class. Multiplicativity follows by intersecting with a
line and taking the product of the three x coordinates; its kernel
is the image of the opposite isogeny, as follows from the quadratic
x^2+(a-X)x+b=0 when X is square. The same formulas cover O and the
two-torsion cases.

On E' the possible squarefree classes divide -4400. Multiplying
by the known torsion class -11 reduces the possible test classes
to 1,2,5,10,11,22,55,110. The seven nontrivial cases are excluded
by the primitive quartic d u^4+12320 u^2 v^2+(-4400/d)v^4
modulo 16,9, or 64; verify.py enumerates both normalized primitive
residue charts at each modulus. Thus E'(Q) is the union of the
isogeny image and its translate by T'=(0,0). The dual kills T',
so its image is exactly 2E(Q). With P=(3125,3125), T=(0,0),
the four trace possibilities require Q in P+T, P, O, T modulo
2E(Q), respectively. This uses no rank or saturation assertion.
Passing the selected rational norm class is not passing the
actual H-square test.

## Two disjoint pole factors and a quartic condition

Let Q'=(X,Y) be the isogeny image, and P'=(1,89), T'=(0,0) on E'.
Substitution into the exact rational map and the addition formula gives

    c=(89X-Y)/[X(X-1)],
    x(Q'+P')=c^2 X,
    x(Q'+T')=-4400/X.

The first translation uses Y^2-7921X=X(X-1)(X+12321).
Write b(W) for the positive square root of the reduced denominator
of the x coordinate of an elliptic point W. At primes away from
2,3,5,11,23 the denominator exponent of c is the sum of those
in b(Q'+P') and b(Q'+T'), and these supports are disjoint.
Indeed, at X with positive valuation, Y has half that valuation,
so the pole comes from Q'+T' only. At unit X the first translation
accounts exactly for any pole, and at negative v(X) the defining
fraction has positive valuation. Since X is square, the torsion
pole can occur only at a good prime that splits -11. The
unramified square-root condition from #3258 forces even
denominator exponents in each of the two polar factors separately.

The isogeny and dual both preserve good-prime formal depth
(their linear terms are units). Their two kernel points give
for the good-prime parts

    b(Q'+P') = b(Q+P) b(Q+P+T),
    b(Q'+T') = b(2Q)/(b(Q)b(Q+T)).

In the first expression the supports again do not meet, since
T is nonzero in good reduction. Write x(Q)=a/b^2 with gcd(a,b)=1.
The exponent in the second expression is half the valuation of
(a-3080b^2)^2+1100 b^4. If the latter vanishes modulo a good
prime, b and x(Q) are units and Q reduces to a nonzero
2-torsion point other than T. The duplication numerator
(x^2-9487500)^2 there is a unit by the distinct roots of the
quadratic; the denominator gives precisely the stated exponent.
Conversely any prime in the second pole arises this way.
Hence the good-prime part of that quartic value is a fourth power.

In H, beta=a-3080b^2+10b^2*s and its conjugate have no common
prime ideal at a good prime, by their difference and gcd(a,b).
Therefore every good-prime ideal exponent of beta is divisible
by four. The ring of integers has class number one: the
Minkowski bound is 2*sqrt(11)/pi<3 and 2 is inert, so no
nontrivial ideal class can have a required norm representative.
Consequently beta=±gamma*eta^4 with gamma chosen from the
products of 2,(1±s)/2,(3±s)/2,s,(9±s)/2 to exponents
0,1,2,3. These generate the prime ideals above the five
excluded rational primes. Taking imaginary parts gives explicit
binary quartic square conditions, still subject to the first
pole and actual fiber conditions.

For Q=±2P one obtains beta=-4399+40s of norm 4401^2, with
valuation exactly two at one place above 163. At -2P the first
pole contributes no denominator at all, so checking only it
would falsely keep this case. For +2P the two pole denominators
are 19337117 and 4401. The first is odd in valuation at 19,
the second at 163. The reductions of P' at these primes have
orders 3 and 4. Consequently nP with n=2 mod 57 or n=2 mod
652 preserves the corresponding depth-one obstruction: the
added multiple enters formal depth at least two.

Finally any fixed finite set of local tests plus the subgroup
filter cannot settle the issue. On the rational cyclic group
generated by P one can take nonzero even multiples that enter
arbitrarily deep formal subgroups at every one of finitely many
chosen primes, including bad ones (the replay verifies
the formal depths of [440]P at 2,5,11). The c map has a zero at
O, so c becomes arbitrarily small in these completions, and
u-c=z^2(1-c/z^2) is locally square there. This gives infinitely
many nonzero passing parameters, not a global square. Control
at untested primes and the intersection of the three separate
pole conditions remain open.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -
    python3 -I -B verify_quartic.py | cmp ROOT_QUARTIC.txt -
