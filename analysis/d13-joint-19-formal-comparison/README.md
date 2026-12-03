# A coupled 3, 17 and 19 gate on the native D13 E2/E4 lines

## Exact scope

Use the original main 21ca85cc4eb2058ea165ceedabeb60425532a54d and
receiver 1694572635. Put B=3^92378, g=3^22610, A=(B-g)/2,
S=(B+g)/2, a=52S, alpha=52A, b2=26(U-B), b4=b2+alpha and Ci=a+bi.
The starred variables are the original signed anchor in the pinned
sources. A common original point must have positive minus factors
u,w with uw=A and L'=w-13u<0<M'=w+13u. Its plus factors have
d't'=S, T'=t'-13d'>0 and V'=t'+13d'>0. It keeps the original
closed L and t cuts, both directed square equations, the literal
stock e*k=N and the original phase coefficient formula. Thus

    Delta = V'^2-V_*^2 = T'^2-T_*^2 = L_*^2-L'^2 = M_*^2-M'^2 > 0.

For i=2,4 write Wi=L,M and use the actual signed point
Ri=(-T'^2,Wi'*T'*V') on y²=x(x-a)(x+bi). Assume both relations
[m_i]Ri=Pi to their respective starred points, where
m_i=ell_i^j_i, ell_i>=37 prime, j_i>0, and
m_i=sigma_i mod 11305, sigma_i in {+1,-1}. Saturation, signs
and cuts refer to that same original point throughout. With the
inherited phase restrictions the only phase choices are
F at tau=3124 and G at tau=19486.

## Same factor must carry both prime powers

Write chi=+1 if 19 divides M'+L', and chi=-1 otherwise.
Then the following hold simultaneously:

    sigma2*sigma4 = chi
    chi=+1 => v19(M'+L')=2, v19(M'-L')=0
    chi=-1 => v19(M'-L')=2, v19(M'+L')=0.

The entire factors 3^22610 and 19² of A lie in the same factor
of uw=A. They both lie in w for chi=+1 and in u for chi=-1. This
rules out either a 1+1 allocation of 19 or opposite owners for the
full powers of 3 and 19, in both original phases and even where the
two saturation primes differ.

Here is the sign proof. At 19 both curves reduce well with
28 points. Both starred points reduce to (a,0). Its order is
two, and multiplication by each m_i is invertible on the
reduction group. Hence both Ri reduce to (a,0). Translation by
that point puts all four points into the formal group. The chart
V has unit proportionality to the formal parameter, so
v19(V')=v19(V_*)=1. The native anchor has

    L_*=1, M_*=-1, T_*=11 mod 19.

In the first formal log digit,
m_i equals (V_*/19)/(V'/19) times the relative sign of T and Wi
at the two points. The T sign and V quotient cancel in the
ratio. Therefore sigma2*sigma4 is the ratio
(L'/L_*)/(M'/M_*) modulo 19. Both ratios in this expression
are ±1. As v19(alpha)=2 and M'^2-L'^2=alpha, the entire
19² goes to the indicated one of M'+L' and M'-L'.

Use the R8-02 oriented component formula
kappa_i(Ri)=-2*tau*eta_i modulo 45220, where eta_i is the
signed unit residue of Wi' modulo 3. The anchor components
are (6248,-6248). Multiplication by m_i acts on the target
component by sigma_i, since each candidate component is a
multiple of four. The two phases give
(eta2,eta4)=(-sigma2,sigma4) on F and (sigma2,-sigma4) on G.
Thus eta2*eta4=-chi. The entire 3-power consequently lies in
the same one of M'+L'=2w and M'-L'=26u as the entire 19-power.

In the R8 normalized coordinate q=(mu-lambda)/g, with
lambda,mu the roots congruent to 1 modulo 3, this says v19(q)=2
and 19 is prime to a0/q for a0=alpha/g. The pinned qs=(M_*+L_*)/g
also has depth two. The exact native relation

    4*Delta*q²*qs² = (q²-qs²)*(a0²-g²*q²*qs²)

then gives v19(Delta)=v19((q/19²)²-(qs/19²)²).
Indeed the second factor on the right has valuation four.

## Joint 19-adic depth

For each i, put w0=V_*² and w1=V'², and define

    f_i(w) = sum(e_i,n*w^n/(2*n+1), n>=0),
    sum(e_i,n*w^n, n>=0) = ((1-w/a)*(1-w/Ci))^(-1/2).

The coefficients of the latter series are integral at 19.
In x=a-V² the invariant differential is -dV/(T*Wi).
Choosing square roots near V=0 writes this differential as a
signed unit constant times the derivative of V*f_i(V²).
The integral vanishes at the two-torsion point and thus gives
the formal logarithm after torsion translation. Root signs at
the two original points disappear on squaring, so that

    m_i² = w0*f_i(w0)²/(w1*f_i(w1)²).

Set R(w)=(f_2(w)/f_4(w))². Its divided difference satisfies

    (R(w1)-R(w0))/(alpha*(w1-w0)) = 1/(3*C2*C4) mod 19².

To see this, the binomial coefficient difference
e_2,n-e_4,n is divisible by alpha in Z_19 because
1/C2-1/C4=alpha/(C2*C4). The linear coefficient of
(f_2-f_4)/alpha is 1/(6*C2*C4). At either w in 19² Z_19 the
tail of its divided difference vanishes modulo 19². Its nth term
for n>=2 has valuation at least 2(n-1)-v19(2n+1)>=2.
The inequality follows from 19^(n-1)>2n+1, and also proves
convergence. Each f_i is 1 modulo 19² and each of its divided
differences is integral. Consequently dividing (f_2-f_4)/alpha
by f_4 preserves the linear coefficient in the secant modulo
19². Squaring then gives the stated digit. The same estimates
give a secant of 1 modulo 19² for w*f_i(w)². In particular

    v19(m_i²-1) = v19(Delta)-2,
    v19(m_2²-m_4²) = v19(Delta)+2.

The two exponents cannot use the same prime ell. If j2=j4
the second difference vanishes, contradicting the unit secant.
Otherwise let D=ord_19(ell²), a divisor of 9. Both j_i are
multiples of D. By the elementary odd-prime lifting formula,
with lambda=v19(ell^(2D)-1), the two displayed depths give

    lambda+v19(j_i) = v19(Delta)-2,
    lambda+v19(j2-j4) = v19(Delta)+2.

It follows that |j2-j4|>=19^4=130321, beyond the exact bounds
j2,j4<=14054 on these two known lines in #3412. Equal powers
and unequal powers are both excluded. The hypothesis remains
membership in the two specified rational lines, independently
of ambient rank or index questions.

## The depth-three parity at 17

In the f36 branch the scaled E4 calculation of #3494 gives
v17(Delta)=3+v17(m4-epsilon4), with epsilon4=m4 mod 6 in {±1}.
At depth three this forces sigma4=-epsilon4. The shared
physical allocation at 19 now gives

    (ell2 / 19)^j2 = -epsilon4*chi,

where the parenthesis is the Legendre symbol. Thus E2 needs
an odd exponent and a nonsquare base whenever epsilon4=chi.
An E2 square multiplier is incompatible with that pair of
native sign labels. This is a same-point restriction and also
applies to distinct saturation primes. The remaining cases
still require the original common integer point.

The joint 19-adic depth can also be read with the actual
17-adic sign before squaring. With s=-sigma2*epsilon4 on
that f36 depth-three branch,

    v19(m2-s*m4) = v19(Delta)+2,
    (m2/(s*m4)-1)/(alpha*Delta) = -1/(6*C2*C4) = 212 mod 361.

Indeed m2/(s*m4) is 1 modulo 19. Its square is R(w0)/R(w1).
The secant and division by the sum with 1 give the unit digit.

## Replay

Download the immutable files in sources.json at their listed
paths, check their hashes, and put the five inputs under their
listed aliases in INPUTS. Run

    python3 -I -B replay.py INPUTS PHASE.py RECTANGLE.py OUTSIDE17.py ODD_BOUND.json

Compare the output bytes to receipt.json. The program checks
the original axis anchors, cuts, two Gaussian norms, heads, 49
valuations and 42 inert conditions through the original phase
checker. It validates the signed equations and group counts
at 19 directly, evaluates the secant on actual local fibres
over the pinned curves, and checks the independent 17 replay.

There are two genuine directed f36 plus-axis controls with
literal e*k=N and v17(Delta)=3. Both have v19(V')=0, so are
outside the retained 19 ball. Two genuine integer minus-axis
controls have both physical real cuts. One has both full powers
on the same factor and the other has the full powers on
opposite factors. Their complementary plus radicands fail as
integer squares. Neither control supplies a new native common
point. The formal fibres exercise all root signs separately,
and the integer exponent control (229,1,130322) shows the
arithmetic gap condition is feasible outside the known bound.
