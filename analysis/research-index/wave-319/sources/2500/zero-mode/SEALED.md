# Sealed exact Lk zero mode, fixed d=65

Use the original same-q rays, full aL arithmetic gate, literal heights Z and Z+H, and raw gcd and hard q masks. In this note h'=Lk is nonzero and k is an integer. This is a fixed-d paired contribution, not the full angular or Boolean estimate.

Let T=lcm(a_+,a_-), omega=U_(Z+H)-U_Z and delta=c*/K, with c* a sufficiently small fixed positive constant on the original band. Write Theta=theta0+j/T for the exact branch cross phase e(k Theta). The literal closed near strip has the unique consecutive block
    j_- = ceil(T(-delta-theta0)), j_+ = floor(T(delta-theta0)).
Both endpoints are included. Modulo T this block gives exactly the closed strip. Write N=j_+-j_-+1. The zero Fourier coefficient is the finite sum
    c0 = T^(-1) sum_{j_-<=j<=j_+} e(k(theta0+j/T))
       = T^(-1) e(k(theta0+(j_-+j_+)/(2T))) sin(pi*k*N/T)/sin(pi*k/T).
This is positive in real part, of size ~1/K. The full average of e(k Theta) on the grid is zero, since 0<|k|<<K<<T. Hence the complementary strip has zero coefficient -c0.

In the normalization of PROOF.md and annex/BOUNDS.md the exact zero term is
    Z0 = (N_+N_-)/(a_+ a_- L^2) c0 |chi(2k/K)|^2 [sin(pi*k*omega)/(pi*k)]^2,
with each actual original selector applied as before, and N_i the count of legal complete (B,C) residues modulo a_i L. The two endpoint signs have already produced the exact sine factor; literal half-open atoms are separate.

## Shared counts

Write a_i=g m_i, gcd(m_i,L)=1, g=2 or 4 according to phase 73 or 181. The original quotient E=(4+BC)/a is taken before reduction. The full count N_i equals phi(m_i) times the product of the local counts at 2,3,5,13. They are 64g,36,15,48 on the certified phase progression. At 2 take odd B mod 32g and solve C=(aE-4)/B modulo 32g. E=4e0 modulo 32 with e0 of the one required parity has four possibilities; C/4 is odd. Thus the count is 16g times 4. At the odd factors the count is a direct finite enumeration of the exact original phase or d gate. The certified a residues mod gL are (58,56102) at 73, and (182524,210596) at 181; only the odd residues and the indicated valuation at 2 are needed. Hence
    N_+N_-/(a_+ a_- L^2) = (384/13)^2 phi(m_+)/m_+ phi(m_-)/m_-.
If another fixed outer prefactor of the original vertical Poisson normalization is retained, it multiplies both Z0 and the remainder.

## Remainder

The nonzero centered coefficients on the T-grid are bounded by O(min(1/K,1/|r|)) by the same consecutive geometric sum. The two complete arithmetic factors at auxiliary r have inverse coefficients proportional to -4r by units on m_i, and have product bounded by
    O_eps(X^(1/2+eps) sqrt((r,m_+)(r,m_-))).
The shared factor stays bounded. The square-root factors sum to O_eps(Y X^eps) on 0<|r|<=Y by divisor expansion and sqrt(uv)/lcm(u,v)<=1. Thus the normalized near-strip error is O_eps(X^(-1/2+eps) omega^2) per original k. For the complementary strip, subtract -Z0 and add the unrestricted r=k coefficient, whose gcd factors obey the same average bound. Both summed errors are O_eps(X^(-3/10+eps) sum_{q in I(u)} omega(q)^2) per specified pair. The same hard cap u is used on both contributions, and the proof is uniform in real Z in the certified layer. The positive exact main is kept before that cancellation.

## Replay

Run python3 -IB zero-mode/check_short.py for the self-contained shared count table and exact equality edges. Run python3 -IB zero-mode/replay_zero.py for the two native phases, 60 zero-grid endpoint controls per phase, the original raw gcd and hard q masks and both literal endpoint signs. The native replay uses the existing annex just as input. No original file is modified.

