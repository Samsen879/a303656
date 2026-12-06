# Independent scope audit: the new rank-one certificate back to original B+

This audit assumes the separately verified new rank-one theorem for

    H=Q(s), s^2=-11,
    E0/H: y^2=x^3+(11+37s)x,

and the exact finite-reduction / formal-tangent theorem in
[prym_rank_one_gate.md](prym_rank_one_gate.md). It independently checks the
algebraic implications, all map denominators, the two original norm
signs at the final endpoints, and the frozen function-field scope.

## 1. Exact quantifier being closed

Put alpha=-178+40s, A=alpha+2, B=alpha-2. The new theorem is

    There are no c in Q and theta in 11 H^{x2} such that
    c=alpha/2-(A theta+B/theta)/4.                  (1)

Here theta is nonzero by the notation H^{x2}. This statement is
stronger than the original ordinary B+ test: it does not require
c to be nonzero or to have a nontrivial squareclass. Consequently
it cannot accidentally lose the user's original nontrivial-c domain.

The inherited delta=110 dyadic obstruction is separate. Statement
(1) must not be relabelled as exclusion of the delta=1 or10 B tests.

The exact signed link to the original nonzero scalar B+ test is

    B+=2-alpha*c+2V,
    B+*theta=(V+1-c)^2,

using V^2=c^2-alpha*c+1 and theta=(alpha-2c+2V)/(alpha+2).
Since alpha^2!=4, theta never vanishes. For c!=0 the factor B+
never vanishes either, and the identity proves [B+]=[theta] in
H^*/H^{*2}. The only zero degeneration is c=0,V=-1,B+=0;
it is outside the multiplicative-square test 11H^{*2}. In particular
the Laurent theorem does not assert that zero fails to be a square
in the non-multiplicative set 11H^2. Every originally required
nontrivial c is safely in the nonzero case.

## 2. From (1) to the genuine new number-field Prym

If theta=11t^2 with t in H^x, then

    m=sqrt(N_H/Q(theta))=11 N_H/Q(t)>0

is rational. The two-original-pole ideal theorem proves
[m] in {1,11}; hence m=q^2 or11q^2 for some nonzero rational q.
No numerator or denominator height cutoff occurs here.

The original rationality line and circle give

    w^2=3036m^4-6160m^2+3125.

The independent forced-square ideal theorem proved in this directory
then gives Gamma in H with

    Gamma^2=45-44m^2+10(1-m^2)s.

Let a=-44-10s and b=45+10s. Define z=q in the first m-branch and
z=sq in the second. Since s^4=121, in both cases

    Gamma^2=a z^4+b.

The exact map

    x_raw=a z^2, y_raw=a z Gamma

satisfies y_raw^2=x_raw^3+ab x_raw. Put beta=(3-s)/2. Since

    ab=beta^4(11+37s),
    a0=a/beta^2=(187-61s)/25,

the coordinates x=x_raw/beta^2,y=y_raw/beta^3 lie on E0, and

    x/a0=z^2 = q^2  or  -11q^2.                  (2)

In particular the value tested by the 7-adic theorem is rational.

All denominators here are nonzero. beta has norm5; a is nonzero;
q is nonzero because m>0. Also Gamma is nonzero: the quartic in m
is strictly positive on the reals, for example by its negative
quadratic discriminant in m^2. Thus the image is a finite point
with nonzero x and y, and cannot be O or T=(0,0).

The separately proved rank-one tangent theorem says the only nonzero
rational value of x/a0 on E0(H) is 1, attained at the two signed
points +/-P. Consequently (2) leaves q=+/-1,m=1 in the first
branch. The second branch cannot give 1 because -11q^2<0 over Q.
This explains exactly why the second branch uses z=sq and why it
must not be replaced by a different genus-three polynomial.

## 3. Both original signed endpoints fail

At m=1 the original line and circle are

    20X+Y=20, X^2+11Y^2=1.

Their entire rational solution set is

    (X,Y)=(1,0), (4399/4401,40/4401).

These give w=+1 and w=-1 respectively in the exact identity
w=X-220Y. Reconstructing from the original plus definition

    theta=(alpha-2c+2V)/A,
    V^2=c^2-alpha c+1,

gives precisely

| theta | c | signed V |
|---|---|---|
| 1 | 0 | 1 |
| (4399+40s)/4401 | -178/4401 | -1-(3560/4401)s |

The exact remaining theta/11 square criterion is
(X+m)/22 in Q^{x2}. Its two values are

    1/11, 400/4401.

The first has odd 11-adic valuation -1. The second has odd
3-adic valuation -3, because 4401=3^3*163. Both fail. Neither
endpoint has X=-m, so the nonzero-rational-square test loses no
special case. This proves (1), retaining both actual original
norm signs rather than replacing them by an unsigned norm.

## 4. The rank-one line theorem has the required scope

The independent line theorem retains the O and T disks as well as
the two +/-P disks. Its index argument only needs gcd(index,6)=1.
Even index is excluded because neither R nor R+T has square
abscissa; index divisible by3 is excluded because the reduction
of R has order6 while the multiplication-by3 image of the full
exponent6 group consists of 2-torsion. Therefore the order12
known subgroup controls all global reduction disks inside the
order36 group without assuming full saturation.

For a global formal point, clearing the finite global index puts
its logarithm on the Q_7-line through log([6]R). A possible factor
of7 in the index changes valuation, not leading direction. The
nonreal leading coefficients exclude every noncentral point in
each surviving disk. At +/-P the rational function has value1,
so the comparison is made with f-1. At O and T, the respective
pole and zero leading terms are retained. No affine or infinity
branch is silently dropped.

## 5. Back to the frozen cofactor

The inherited PR #3321 bridge is essential here. It closes both
original A signs, including the separately handled exceptional
norm data. On the remaining B branch, only delta=11 or110 can
make the two degree-eight reciprocal factors conjugate under the
actual L/K involution. For delta=1 or10, that involution fixes the
factors, so their odd valuations retain the norm obstruction even
if an underlying field-square test were to pass.

Statement (1) eliminates delta=11; PR #3330 eliminates delta=110.
Thus the precise new consequence is as follows. Let

    K=Q(sqrt(10)), L=K(sqrt(11)),
    C=10079*1439*90227,
    G(T)=T^8+356T^6+49286T^4+356T^2+1.

For every a,b in K^x with 4ab in Q^x, put T=aU+b/U. Then

    G(T)/(10000*1621*C^2*T^4)

is not a relative norm from L(U) to K(U). This is the literal
frozen W/(1621 C^2) from PR #3208, since 10000T^4 W=G(T).
The fixed denominator does not alter norm parity:
1621=N_L/K(64+15sqrt(11)); 10000, C^2 and T^4 are norms of
base-field elements. The six original split allocations and
their orientation are those already retained in the inherited
bridge, not newly chosen cofactors.

For every odd-degree nonconstant rational map U=h(V) over K,
the pulled-back expression is likewise a nonnorm. Otherwise
taking the norm down to K(U) would make its odd-degree power a
relative norm. Its even power is already a norm of a base-field
element, forcing the original expression to be a norm, a
contradiction. This is the inherited restriction/corestriction
argument and applies unchanged to the new global reciprocal
exclusion.

## 6. Statements not licensed by this proof

The theorem is about rational-function relative norms on a fixed
reciprocal family and its odd-degree precompositions. It does not
exclude an arbitrary pointwise integral cofactor, construct or
exclude a tenth original H91 integer, change the nine positive or
47 negative native conditions, alter e=73, or prove A303656.
Nor does it exclude every possible rational-function substitution
outside the stated family.

Audit status: the algebra and scope above are accepted. A complete
unconditional delivery must include the independently verified
initial Selmer bound, the actual ELS certificate for Ceta, the new
nonzero second-pairing certificate, and the 7-adic tangent theorem.
