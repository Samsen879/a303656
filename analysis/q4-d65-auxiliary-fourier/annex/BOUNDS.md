# Non-L frequencies: exact strip Fourier bound and moment control

## Scope and notation

This note uses the fixed d=65 same-q family and original angular selector in the parent PROOF.md and the variable slopes and full mod-7 involution in this annex. The two phases are separate. Both literal vertical endpoints, the original multiplier and h' band, the full gcd condition, and an arbitrary hard q upper cap remain in effect. Fix a physical row q and h' with L not dividing h'. Put A_+=-D_+, A_-=D_-, with the two slopes allowed to vary independently. Original masks are applied at h', not at any auxiliary frequency below.

Set V_i=C_i+A_i B_i modulo a_i L on the complete original determinant-four gate, with the exact quotient E=(4+BC)/a. Absorb the signed E_+ conjugate(E_-) phase and physical b shifts into the real constant Theta0, so that the near strip carries the factor
    F(theta)=1_{||theta||<=c/K} e(h' theta/L),
    theta=Theta0+V_+/a_+-V_-/a_-.
The remaining vertical factor is the exact positive square [sin(pi(h'/L) omega)/(pi h'/L)]^2 times |chi|^2, with omega=U_(Z+H)-U_Z. It is bounded by O(omega^2). The two half-open atoms remain separate.

## Better per-pair bound, with an exact hard strip

Put T=lcm(a_+,a_-), N=LT. The argument of F belongs to Theta0+j/T, j mod N. The exact discrete Fourier expansion on this grid is enough. Since
    F(Theta0+(j+T)/T)= e(h'/L) F(Theta0+j/T),
its coefficients c_n are supported on n=h' (mod L). Use centered n modulo N. On one period j mod T the hard strip is at most two intervals containing O(T/K+1) points. A geometric sum then gives
    |c_n| <= C min(K^(-1), 1/|n|)
for n nonzero, with fixed band-dependent C. For |n|=O(K) the length bound suffices; for |n|>=2 max|h'| use the centered distance of n-h' modulo N, which is comparable to |n|. T>=max(a_+,a_-) >> K. This proof permits either literal endpoint equality convention for the near strip.

For each n the expansion produces exactly the original complete arithmetic factors with characters e(n(C_i+A_i B_i)/(a_i L)), conjugated on the minus side. These are only auxiliary indices and do not change the original h' or its mask. The full shared part is bounded since (a_i,L)=g=2 or 4 in the two physical families. On the coprime m_i=a_i/g part, the inverse coefficient is -4n times a CRT unit. The ordinary complete Kloosterman bound, including the usual gcd factor, gives
    |S_+(n) S_-(n)| <<_eps X^(1/2+eps) sqrt((n,m_+)(n,m_-)).
For nonzero |n|<=Y, the sum of the square-root factors is O_eps(Y X^eps), by divisor expansion: sqrt(rs)/lcm(r,s)<=1, and the count of nonzero multiples has no additive 1. Dyadic summation with the above Fourier coefficients gives O_eps(X^(1/2+eps)) for the signed arithmetic near sum at each actual admitted h'. There is no n=0 term precisely because L does not divide h'. No h' averaging or endpoint substitution is used here. Weight by O(omega^2), divide by original a_+a_- L^2, and sum the O(K) actual h' to obtain O_eps(omega^2 X^(-3/10+eps)), per angle pair. The complementary strip has the same bound by subtracting from the unrestricted complete sum and averaging its gcd factors.

Uniformity in A_i allows arbitrary selection and weights of modulus at most 1, independent of B,C, with at most M_X pairs at each q,h'. The bound after any hard cap is
    O_eps(M_X X^(-3/10+eps) sum_{q_j in I(u)} omega_j^2).
It applies to the diagonal graph of size ~X^(1/40) with exponent -11/40, and to the full product of these two specified physical slope progressions, size ~X^(1/20), with exponent -1/4. The M_X cost in this statement is linear. Rewriting it with a weaker X exponent using a cardinality cap is not a moment improvement. It also is not a claim for all original angular modes.

At h'=Lk the n=0 mode occurs. Its coefficient is the average of e(k theta) over the hard near strip, positive in real part and ~1/K on the original band with c small. The full zero coefficients count the original legal fibers, so it yields the former positive near block. This supplies an additional exact control on the importance of the off-L restriction.

## What the complete slope moment gives

For (n,m)=1 and m=7m0, 7 not dividing m0, use A=A0+70j in the common reciprocal class. The factor at 7 is constant, and the CRT unit-adjusted linear index runs through all residues modulo m0. The complete moment is exactly
    sum_{j mod m0} |Kl_m(nA,-4n)|^2
    = |Kl_7(n A0/m0, -4n/m0)|^2 m0 phi(m0),
with inverses in the local moduli. The equality is Parseval in the linear coefficient at m0; the inverse-character vector on units has unit absolute value. In the fixed-d family 70 is a unit modulo m0. Thus the available complete moment spends a period ~X^(1/2) for an admitted physical progression of length ~X^(1/40). Substitution in Cauchy on that short block is weaker than the pointwise complete bound for this case. When n is not a unit the corresponding effective period may shrink, but the unit case already prevents a proof that uses only this complete moment to infer a saving uniformly in the auxiliary Fourier expansion.

## Exact coherent physical packet with the original masks

The failure of angular orthogonality can be tested on actual residues, including non-L frequencies. Take h'=gL/5 (mod gL), g=(a_i,L), selected in the original band and with the raw gcd mask. Use the d=65 two-phase certificate in README.md. For both rows, allowed lower lifts C=c+4ra have the same histogram of r mod 5, and that histogram is nonconstant. Therefore their primitive fifth-root amplitude is nonzero (the only rational relation among 1,z,z^2,z^3,z^4 is their sum). The character off 5 is constant in this lift. This holds for either choice of varying slopes, as the physical B=b cancels the angular phase on each side.

Now include, on each side, both B=b and its mod-7 partner and the 32-point orbit of each, with their entire legal lower fibers. These are disjoint: the partners are distinct modulo a, and the orbit has 32 distinct B mod aL. Their characters are identical at the tested h', by the exact dual and orbit. Their near-strip memberships are identical as well. Indeed C+AB changes by a multiple of aL under the dual, and by a*(A+4)*L/32 in the odd-C/4 orbit, so every shift of theta is integral. The h' support makes that shift in the character exactly 1. Thus the packet consists of 64 equal copies on each side. For every pair of admissible slopes in the common class the packet matrix entry is exactly the same nonzero complex value, with its original signed endpoint factor. Its phase after the cross product is e((h'/L)(S-Delta)); the real part is positive on the certified core. It is a rank-one constant matrix across the independent slopes, even after the literal cap and both original masks. Summing this particular packet with unit weights costs M_X exactly.

This is a countercontrol to orthogonality of all retained orbits across D. It neither supplies a lower bound for the entire projected sum nor rules out a sublinear estimate that uses cancellation against other residues. Relative to the indicated X^(-3/10) full-strip upper bound, the packet alone is smaller. A genuine uniform sublinear M_X estimate for the entire signed pair aggregate is still open here. The analysis uses no eight-Kloosterman short-interval estimate.

