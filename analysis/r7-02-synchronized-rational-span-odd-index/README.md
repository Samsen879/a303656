# R7-02 odd saturation on the known rational spans

This proof uses the fixed receiver 1694572635 and the already verified
R7-02 simultaneous integral certificate. The frozen main is
21ca85cc4eb2058ea165ceedabeb60425532a54d. The Q6c-derived fixtures and
the archived R7-02 proof are pinned in that predecessor. This increment
uses only the predecessor's exact 2P height row, canonical height
inequalities and proved small-prime saturation. No odd division or
saturation prime above 31 is searched.

## Exact scope and resulting bounds

Write G_i=Z P_i+E_i(Q)_tors and S_i=Sat(G_i) in E_i(Q). Set
q_i=[S_i:G_i]. These finite indices refer only to the five specified
rational lines. Each is odd and has no prime divisor at most 31.

For the degree-two pushforwards Phi:J->E2 x E4, let Lambda be the
known rank-two Jacobian group, and S_J its saturation in its own
rational plane. The exact odd quotient structure is

    S_J/Lambda ≅ (S_2/G_2) x (S_4/G_4) ≅ Z/q_2 x Z/q_4.

Indeed the predecessor proves Phi^(-1)(G_2 x G_4)=Lambda. Hence the
map on these quotients is injective. The adjoint maps S_2 x S_4 into
S_J by clearing denominators. The composition is [2], so the
cokernel is killed by two. The target has odd order, proving
surjectivity. This does not require any rank upper bound.

The exact integer bounds certified by the replay have these bit lengths.

| Quotient | chosen good p | order of anchor mod p | bits of upper bound on q_i |
|---|---:|---:|---:|
| E1 | 11 | 6 | 73,220 |
| E2 | 19 | 2 | 73,218 |
| E3 | 31 | 10 | 73,220 |
| E4 | 19 | 2 | 73,218 |
| E5 | 31 | 14 | 146,430 |

In particular [S_J:Lambda]<2^146435. Every prime-power order of
an element in S_J/Lambda is <2^73218. For every prime ell>=37 the
valuation of the exponent of this quotient is at most 14,054,
and the valuation of its order is at most 28,108. These are separate
bounds. In particular an ell-power in the order can be larger than
the largest ell-power occurring as the order of one element.
The receipt identifies the full exact integer bounds by hexadecimal
SHA-256, and replay.py --wide prints them in hexadecimal.

The bounds are effective and coarse. Even on a known rank-one line
they do not compute the actual index or eliminate any specific
remaining odd prime. The residual arithmetic problem is rational
division of P_i, or a sufficiently strong canonical height lower bound
for those primitive points. A rank upper bound for the ambient
rational groups remains a separate requirement for a full
Mordell-Weil coverage or bridge claim.

## Proof of the effective bound

For the actual shifted model y²=x(x-a)(x+b), put c=max(a,b),
D=c^4(a+b)^2, and H_c=max(|u|,c|v|) for the primitive pair
x=u/v with v>0. The proved sharp weighted comparison is

    log H_c - log D/3 <= hhat_x <= log H_c + log(16)/3.

The normalization is the canonical x-height with no factor 1/2.
The inherited ordinary projective bit length b2 of x(2P_i) gives

    hhat_x(P_i) < U log(2)/12,  U=3*(b2+bit_length(c))+4.

This upper bound uses the ordinary numerator and denominator together.
The extra bit_length(c) covers the weight on the denominator.
The full predecessor already certifies P_i is non-torsion.

Modulo rational torsion choose a primitive generator R of S_i.
Since q_i is odd and the torsion is killed by two, translate R by
a rational torsion point to obtain q_i R=P_i exactly.
At a good odd prime p the finite group order in the certificate is
31-smooth. Consequently multiplication by q_i is invertible on
the finite reduction group and the reduction orders of P_i and R
are equal, say n. Then [n]R lies in the formal group at p.
With formal parameter z=-x/y its depth is at least one. If P_i
already reduces to infinity, n=1 and its primitive denominator
gives depth v_p(v_i)/2. The depth of R is then exactly the same:
the linear coefficient of [q_i] in the parameter is the p-unit q_i
and all higher terms have strictly greater valuation. This gives
the certified starting depth e0 in either case.

For any r>=0, [p^r n]R has formal depth at least e0+r.
The series for [p] has linear coefficient p and integral higher
coefficients, so each iteration raises positive depth by at least
one. A point of depth s at infinity has primitive x denominator
divisible by p^(2s), by the expansion x=z^(-2)+higher-order terms.
For m=n*p^(s-e0) we obtain

    H_c(x([m]R)) >= c*p^(2s).

Take integer delta=floor(log_2(c^3*p^(6s)/D))>0, computed by integer
division and bit length. The comparison then gives
hhat_x(R)>=delta log(2)/(3*m²). Quadraticity and q_i R=P_i yield

    4*delta*q_i² < U*m²,
    q_i <= floor_sqrt(floor((U*m²-1)/(4*delta))).

The exact bracket at both adjacent integers is verified. In each
of the five fixed places the program checks good reduction, the
whole smooth group order and the anchor reduction order. It takes
the smallest certified bound from three depths beginning with the
first positive delta. This selection is a bounded arithmetic
optimization, with no primality search and no multiplication of
an unknown rational point by the large m.

There is also an independent integrality constraint on any actual
hidden primitive generator. At every prime of an integral
Weierstrass model a negative x-valuation places a point in the
formal neighborhood of the smooth point at infinity. Integral
formal power series imply that multiplication by any integer
does not decrease that positive formal depth. Hence an x
denominator prime of R must also appear in x(P_i), with at least
the same multiplicity there. In E1 through E4 the original
x(P_i) is integral, so R has integral x and y. Since odd
multiplication preserves the elliptic Kummer class, R in any
of those four models has

    x(R)=-r², x(R)-a=-s², x(R)+b=t²

for actual integers r,s,t. In E2 or E4 this gives
(s-r)(s+r)=52S. This is a necessary search condition for a
hidden generator, with separate conditions for the missing
original square, signs, stock allocation and exact N/e.
There is no automatic original bridge lift.

## Real control retaining the original quotient and cuts

The replay recovers genuine f34 and f36 stock controls, respectively
with k=23229617 and e=5410369. It verifies the literal identities
e*k=N, k=N/e, d*t=S, stock ownership and actual ternary phase.
Both original L and t cuts are verified against the positive trace
T=t-13d. Take the exact real signed roots

    L=-sqrt(beta-T²),    M=+sqrt(beta-T²+alpha),
    T=t-13d,            V=t+13d.

They produce a point on the actual genus-two curve with
X=2L(M+L), Y=4(M+L)^3 T V in the specified real chamber.
Both original radicands fail square tests, with residues (11,29)
modulo 31 for f34 and (2,2) modulo 37 for f36. The latter prime
is a fixed inherited square countercheck, unrelated to any
saturation search. Both X-projections are nonintegral, as witnessed
by their distinct exact floor and ceiling. No integer axis follows.

For either of these actual algebraic real points, the
Abel–Jacobi class is divisible by every positive odd m in J(R),
while the target retains the exact signs, cuts and quotient above.
To see this, the continuous trace map on the connected J(C) shows
2J(R) lies in the identity component. Hence the component group
is killed by two. The real identity component is a torus with
surjective multiplication by m; odd m also induces the identity
on the component group. The preimages can be taken algebraic
because [m] is finite over the algebraic reals. This supplies a
real-chamber countercontrol to any bound deduced from the real
conditions alone. It makes no claim that those division points
are rational, or that they lift to real source axes themselves.

## Replay

Use the full predecessor directory [#3407, pinned here](https://github.com/Samsen879/a303656/tree/e8f36f9ef2ee2b217f0cf92c0d47e15aea6cd0e2/analysis/r7-02-synchronized-integral-chamber), including its fixed_inputs.

    sha256sum -c SHA256SUMS
    python3 -I -B replay.py ../r7-02-synchronized-integral-chamber | cmp receipt.json -

This replay performs no rank computation or new coset work.
