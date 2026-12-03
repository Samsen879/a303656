# Common-point E2/E4 depth-three exclusion at 17

## Scope

Fix receiver 1694572635 on original main
21ca85cc4eb2058ea165ceedabeb60425532a54d. All assertions below
concern a single original directed point with the actual positive
factors, the two exact square conditions, both closed physical cuts
and literal e*k=N. Use a=52S, alpha=52A, b2=26(U-B), b4=b2+alpha.
The signed points on E_i:y²=x(x-a)(x+b_i) are

    P_i=(-T_*²,W_{i,*} T_* V_*),  R_i=(-T'²,W_i' T' V'),

with W2=L<0 and W4=M>0 and the notation W_{i,*} for the anchor
root. Assume both [m_i]R_i=P_i with m_i=ell_i^j_i>1,
ell_i>=37 prime, j_i>0, m_i=sigma_i mod 11305, sigma_i=±1.
The original common Delta is positive and equals each of

    V'²-V_*², T'²-T_*², L_*²-L'², M_*²-M'².

Both original phases F tau=3124 and G tau=19486 are included.
The actual stock and cuts are inherited throughout the theorem.

## The two exact 17-adic charts

Use the unscaled model for E2 and the integral scale
x=17² X, y=17³ Y for E4. Put z=-x/y in the selected model
in each case, or -X/Y for the scaled model. For each anchor
let n_i be the order modulo the formal subgroup at 17.
The finite affine calculations below are all modulo 289:

    E2 [2]P=(237,233), [4]P=(229,170)
    scaled E4 [3]P=(0,272)

E2 [2]P is smooth and integral. E2 [4]P is integral with
a unit numerator in the doubling slope and ordinate valuation
one, so [8]P is formal with parameter of exact valuation one.
Thus n2=8. The E4 reduction is good with 24 points and anchor
order six, so n4=6. The same final doubling at [3]P proves
the depth one of [6]P. The actual first digits are

    z([8]P2)/17 = 12, z([6]P4)/17 = 4 mod 17.
    y(P2)/17²   =  8, Y(P4)      = 16 mod 17.

The replay computes the parameter directly without an inverted
nonunit. For a point (x,y), put N=3x²+2(b-a)x-ab, D=2y,
A=N²-(b-a+2x)D², and B=N(xD²-A)-yD³. Then the exact
doubling parameter is -AD/B. At either final doubling B is
a unit, and the first digit is (D/17)/N. This fixes its sign.

## The leading digits disagree at depth three

The E4 reduction fixes the hidden abscissa modulo 17 on the
scaled model, because m4 is invertible on its group of order
24. Thus u=v17(Delta)>=3. This implies that T',V',M' have
17-depth one and L' is a unit, by the respective original
square differences. In particular the two models give relative
square-root signs epsilon_i such that the normalized ordinates
of R_i are epsilon_i times the corresponding anchor values
modulo 17.

Write Q_i=R_i-[epsilon_i]P_i and s_i=epsilon_i*m_i.
The ordinary secant through R_i and -epsilon_i P_i has slope
of valuation 2-u in the selected models. On E2 the numerator
of the secant has valuation two and the abscissa displacement
is -Delta. On scaled E4 the numerator is a unit and the
abscissa displacement is -Delta/17². In either case Q_i is
formal and its parameter has first term

    z(Q_i) ~ -Delta/(17²*2*epsilon_i*Y_i),

where Y2=y(P2)/17² and Y4=Y(P4). Here '~' means their quotient
is 1 modulo 17. In fact x(Q_i) is led by the squared slope
and y(Q_i) by minus its cube, proving this sign directly.

Since [m_i]Q_i=[1-s_i]P_i, n_i divides 1-s_i.
The formal logarithm preserves depth and its first unit digit.
The known depth of [n_i]P_i now gives

    v17(s_i-1) = u-3
    (s_i-1)/(s_i*17^(u-3)) = c_i*(Delta/17^u) mod 17
    c2=8/(2*8*12)=5, c4=6/(2*16*4)=12 mod 17.

If u=3, the phase m_i=sigma_i mod17 and nonzero first
difference force s_i=-1 mod17 on both curves. The two demands
on the common unit Delta/17³ are therefore 2/5=14 on E2
and 2/12=3 on E4. This excludes the entire common depth-three
branch, including distinct saturation primes.

## Deeper packets and the original integer height gate

When u>=4, epsilon_i=sigma_i. Let v=v19(Delta)>=3 and
Z=sigma2*m2-sigma4*m4. The two 17 digits give directly

    v17(Z)=u-3,    Z/17^(u-3)=10*(Delta/17^u) mod 17.

At 19 the shared signed log secant gives
v19(Z)=v+2. In more detail, in the coordinate w=V² the
log divided by V is the primitive series whose nth
coefficient is the central binomial convolution of
(1-w/a)^(-1/2)(1-w/C_i)^(-1/2), divided by 2n+1,
where C_i=a+b_i. The coefficient difference of the two
series before dividing by 2n+1 is divisible by alpha.
The linear term of the difference divided by alpha is
1/(6*C2*C4). At w in 19² Z_19 the secant tail is zero
modulo 361, since 2(n-1)-v19(2n+1)>=2 for n>=2. Thus

    Z/(alpha*Delta)=212*sigma4*m4 mod 361.

The same log series is 1 modulo 361 on either anchor or
candidate chart. Taking the phase-selected square root of
V_*²/V'² gives sigma4*m4=1-Delta/(2*V_*²) mod 361, so this
unit digit is determined by the literal Delta. The division
by V_*² is done 19-adically after cancelling 19².

Because both signed multipliers are odd and equal to 1
modulo 5 and 7, put

    K=70*17^(u-3)*19^(v+2),     h=Z/K.

This is an actual integer. Its residues modulo 17 and 361
are given by the two displayed unit digits divided by their
respective unit parts of K. For example its 19 residue is

    212*(alpha/19²)*(Delta/19^v)*(1-Delta/(2*V_*²))
       / (70*17^(u-3)) mod 361.

They combine into one class modulo 6137. The 73,218-bit
known-line bounds give |K*h|<2^73218 when sigma2=sigma4,
or |K*h|<2^73219 with sign sigma2 when the signs differ.
Also h is nonzero for distinct primes. The actual Delta in
this test is computed from the literal e*k=N and must remain
in the two original cuts. For example a necessary direct
enclosure is L_*²-L0² <= Delta <= L_*²-L1², intersected with
the two inequalities obtained from t0<=t'<=t1 and
T'=t'-13S/t'. No independent real or local Delta may be
substituted for it. Thus each proposed stock packet has a
factorization-free signed short interval test for h. The
test does not assert that a surviving h is a difference of
allowed rational division multipliers.

## Exact controls and limits

The two genuine f36 controls from #3494 are rebuilt with
integer e*k=N, d't'=S, original cuts and depth-three
Delta unit 8. The local model also checks the single-side
units 14 and 3 independently. The corresponding normalized
mod-17 multiplier pairs are (16,6) and (6,16), respectively.
The original stock controls instead give (10,5).

A separate bounded arithmetic control uses one integer
Delta in the exact original real cut intersection with
v17(Delta)=4 and v19(Delta)=3. The two primes
198473718629761 and 447611074580881 are proved by trial
division and pass the actual 17² and 19^7 multiplier digits
at that same Delta as well as the phase sign +1 on both.
These are finite congruence and real-height controls. This
Delta is chosen by CRT, so it carries no assertion of
integer e,k divisibility, either square or actual rational
division. In particular the deeper 17/19 congruences and
real enclosure by themselves do not yield a general
distinct-prime contradiction.

## Offline replay

Read the immutable source locations and hashes in sources.json.
Use the five listed data aliases under INPUTS. Then run

    python3 -I -B replay.py INPUTS PHASE.py RECTANGLE.py OUTSIDE17.py ODD_BOUND.json

and compare the exact stdout bytes to receipt.json. The
predecessors verify the two authentic receiver anchors and
original physical cuts. The new calculation checks the signed
parameters using independent affine quotients. No factor-stock
or exponent range is swept.
