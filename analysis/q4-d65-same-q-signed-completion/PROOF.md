# A303656 Q4: same-q d=65 residues and signed angular completion

## Statement and scope

Use the determinant-four g=6 coordinates, d=65, L=864d, K=X^(1/5), R=X^(-1/40), H=C X^(2/3). Use a specified smooth nonzero compactly supported annular multiplier chi, evaluated at 2h'/(LK). Keep the two phases 73 and 181 modulo 216 separately. The hard norm conditions are X/32<q<=X/16 and q<=u, with u arbitrary. Keep the original angular completion on aL and the full gcd cutoff (a,ell)<X^(337/6000).

The results apply to the same-q paired progression below and its resonant core. They concern one pair of travelling angular modes per h', with the exact original selectors. They do not assert cancellation for all angular modes, all Brun divisors, or the Boolean problem.

## Rows and the actual window

Use (n,m) on the Pell recurrence (n,m)->(2n+3m,n+2m), starting at (1,0). The finite controls use index 107. For the asymptotic family take this index modulo the period of the recurrence on the finite modulus G=216*65. Use W0=(n,m), right neighbor (3m+2n,n+2m), and their mediant U=(3n+3m,n+3m). Thus det(W0,U)=1. Set N=|U|^2, p=JN, P=p^2+1, with J a multiple of G and J comparable to n. Finite replay takes the first such multiple at or above 10^60.

Choose the first lambda0 at or above floor(J^20/(10^8 p U_x)) with P dividing (W0+lambda0 U).U, and lambda0=57 or 3 mod G for phase 73 or 181. Both exist: (N,P)=1, P=1 mod G. Set lambda_j=lambda0+jPG, W=W0+lambda_j U and, in Gaussian notation,
    v_plus=(p+i)W, v_minus=(p-i)W,
    w_plus=4(U-pNW)/(p-i), w_minus=4(U+pNW)/(p+i).
The divisions are integral. For instance W/U=((W.U)-i)/N and i=p (mod p-i), which makes U-pNW zero modulo p-i. The other follows with i=-p. The pair has determinant 4 on each side and common q=P|W|^2. The two rows lie on opposite sides of the mediant. The original two Gaussian heights are m and m+24 with m=9q+|w|^2/4-12. If t=v.w then m=M(q)+t^2/(4q), M(q)=9q-12+4/q. The vertical shift is Delta=(t_minus-t_plus)/q=8pN/P. The two actual atoms have different heights, with m_minus-m_plus=16((W.U)/P)pN. These quantities are integer where claimed by the displayed construction.

At each phase, a_+ and a_- have gcd with L equal to the same g: g=2 at phase 73 and g=4 at phase 181. This is verified by the residues of n,m,lambda modulo G; it holds along the progression and the specified Pell residue family. At primes dividing G, p=0, P=1, so v_±=±iW and w_±/4=±iU modulo G. The entire original lower-lift gate on w+4r v, r modulo G, is identical on the two sides. In particular the physical seed is legal and c/4 is odd.

Write U_+=2 sqrt((Z+H-M(q))/q), U_-=2 sqrt((Z-M(q))/q), S=U_++U_-, omega=U_+-U_-, s=b/a, gamma=4s/q, zeta=h'/L. The two actual real endpoints are used in
    E_sigma = sigma [e(sigma*zeta*U_+)-e(sigma*zeta*U_-)]/(2 pi i zeta)
            = sin(pi*zeta*omega)/(pi*zeta) e(sigma*zeta*S/2),
with e(x)=exp(2 pi i x). Literal atoms retain +1/2 at Z+H and -1/2 at Z and are separate. The finite replay uses X=floor((24q0)^(1/3))^3, H=X^(2/3). The asymptotic scales are p~X^(3/40), lambda0~X^(2/5), q_{j+1}-q_j~X^(3/4). For Z within O(H) of m_{+,0}, the physical core |S-Delta|<=c/K lies in |q-q0|=O(XR/K); it has ~X^(1/40) progression levels. Both depths are ~XR^2 and omega=4H/(qS).

We use sigma_+=+1, sigma_-=-1 and ell_+=-h'D, ell_-=h'D, for a positive odd integer D~R^(-1). The original angular selector is that of the physical wide layer with the original hard q edge. It is not recomputed from a single q. For either a, choose two q values below the entire core by fixed small multiples of XR^2, inside the active depth layer. At fixed a, -U_s increases with q at scale 1/(XR^3). The bracket is width ~1/R in slopes for both Z and Z+H, and both points survive every hard upper cap which retains a core row. Variation of a across the two rows is relative O(1/p), and within the core O(R/K); variation of endpoint height by O(H) is also smaller than the bracket margin. Since gamma_s=O(1/X), an integer D near the middle is admitted on both sides and both endpoints with margin ~LK/R, exceeding the original guard L sqrt(K)/R^(3/2). One can pick D=5 mod 10 (the replay chooses between two such integers 30 apart). The excluded original gcd classes discard at most O_eps(K X^(-187/6000+eps)) original nonzero h': gcd(a,h'D) <= D gcd(a,h') and 337/6000-1/40=187/6000. Count nonzero multiples of divisors, so no extra +1 is needed. All analytic upper bounds below retain the complete original gcd condition.

## 32-point orbit and cross-B involution

For the arithmetic completion use B,C mod aL, with (B,a)=1, a|(4+BC), and E=(4+BC)/a taken before reduction modulo L. On the original odd height gate C,E are divisible by 4. Indeed integrality first gives both even; determinant and odd height then force both quarters integral when q is odd and (a,B)=1. In this family even a and odd B give odd q.

Put T=L/32=27d and epsilon=C/4 mod 2. The map
    (B,C) -> (B+aT, C+4 epsilon aT)
has order 32, including the entire shared prime powers. For B shift alone E goes to E+TC; modulo 8 the norm contribution from B changes by 4[(a/2)BT+(a/2)^2]=0 since B and T are odd, and the lower norm contributes 4 epsilon. Both changes vanish modulo 27d. The subsequent C shift, when epsilon=1, adds another 4 modulo 8, zero modulo 27d. E is always the new exact quotient. Thus separate phases and the d gate are invariant. The character multiplier is e((ell+4 epsilon h')/32), giving the stated period veto. In the odd-D rays it forces 32|h'. On the physical B=b fiber the lift index r in C=c+4ra is even, since m mod 8 fixes it. Thus h'=L/8 mod L is a negative control: the physical fiber is nonzero but the complete angular coefficient vanishes. The raw gcd and stationary selectors still admit example points there.

Put A=ell/h'. On the largest complete divisor r_* of a prime to 2DL, replace
    B*=-4(AB)^(-1), C*=-4(B*)^(-1) (mod r_*).
Fix the entire modulus aL/r_* and combine by CRT. This is an involution because the B-map has order two. It fixes B,C at all full shared prime powers, hence E mod L and all phase/Brun gates. It also fixes C+AB mod aL: on r_* the two summands are interchanged. It therefore preserves the actual character for every original h' on the chosen ray. Replay shows B* not congruent to B modulo a in all tested physical rows.

## Original near band and the h'=Lk quantitative balance

At fixed q, strip only the constant outer prefactors. The positive-q geometry is a single b per a, and angular Fourier normalization contributes 1/(a_+a_- L^2). For the cross product of the indicated branches let
    Theta0=S+gamma_+-gamma_-+D(s_++s_-),
    U_i=C_i+A_i B_i mod a_i L,   A_+=-D, A_-=D.
Use any representatives in this formula:
    Theta=Theta0+U_+/a_+-U_-/a_-.
Original characters give e(h' Theta/L), and the common multiplier weight is
    W(h')=|chi(2h'/(LK))|^2 [sin(pi (h'/L) omega)/(pi h'/L)]^2.
The near restriction is ||Theta||<=c_*/K with fixed small positive c_*; it is invariant under representatives. In the core the physical residue lies in the near band if the core constant is chosen accordingly. That physical term is just one member of the sum.

For h'=Lk the lifts by a_i do not change the phase. The base angular map on a is F(B)=AB-4 B^(-1) mod a. Its unit values in an arbitrary interval of length ~1/K on R/Z have count length*phi(a)+O_eps(a^(1/2+eps)); same with units restricted to a specified compatible class modulo gcd(a,L). To prove this use discrete Fourier expansion of the interval, the complete Kloosterman bound with inverse coefficient -4n, and sum sqrt((n,a))/n by divisors. A restriction modulo the bounded gcd adds only linear Fourier twists. The argument also works for arithmetic progressions of target values of any fixed step invertible modulo a. Their geometric Fourier bound is obtained by permuting frequencies by that step. For a lower bound use B in the physical local class, choose its lift with physical B mod L, and restore physical C,E mod L. At the shared 2-power B is a unit so solve BC=aE-4 on the full 2-power of aL; elsewhere CRT is immediate. Thus the choices really pass the native gate. For each B_- there are a_+/K times X^(o(1)) choices on the plus side since a_+/K~X^(3/10), larger than a_+^(1/2)~X^(1/4). This gives X^(4/5+o(1)) genuine near residue pairs. Each contributes positive real part on the h'=Lk support, with total weight ~K omega^2 after the raw gcd restriction. Consequently the normalized near real mass is omega^2 X^(o(1)).

For every h', the complete coefficients have bound O_eps(a_i^(1/2+eps) sqrt((a_{o,i},h'))), a_{o,i}=a_i/g. The fixed shared component is bounded; at the remaining modulus the inverse coefficient is -4h' times a unit. Over any subset of the original nonzero h' band, the product of the gcd factors sums to O_eps(K X^eps) by summing divisor pairs and using sqrt(rs)/lcm(r,s)<=1. Therefore total normalized cross contribution is O_eps(omega^2 X^(-3/10+eps)). The complementary real contribution for h'=Lk is the negative of the near mass up to this error. All these statements are per q; summation over q<=u is literal and can stop anywhere in the core. No averaging of starting heights or replacement by a complete q interval is used.

## New result: orbit-allowed frequencies off LZ

For any original admitted h' with L not dividing h', the same raw near band has normalized signed contribution, after summing those h', O_eps(omega^2 X^(-1/20+eps)). The complementary signed contribution obeys the same upper bound by the preceding complete estimate. This includes the residue classes surviving 32|h', and uses the original E gate and character.

Here is the exact shared-local separation. Write a_i=g m_i and M=gL, so (m_i,M)=1. Fix a legal shared pair B_i,C_i modulo M. It includes the condition g|(4+B_i C_i) and all phase and d restrictions, with
    E_i = ((4+B_i C_i)/g) inverse(m_i,L) (mod L).
Division by g is taken first; the full shared 2-power is retained. On m_i, B_i is a unit and C_i=-4/B_i. The shared pair and unshared unit are independent by CRT. Fix both shared pairs and one B_- mod m_-. Set u_i=(C_i+A_i B_i) mod M, y_i=(A_i B_i-4/B_i) mod m_i, with y_i canonical in [0,m_i). Then exactly
    U_i = y_i + m_i v_i,   v_i = inverse(m_i,M)(u_i-y_i) mod M,
using canonical v_i. Put theta=g Theta0+y_+/m_+-y_-/m_-.

The raw near condition is precisely the union over at most three integers n of
    |theta-n|<=g c_*/K,     v_+ = v_- - n (mod g).
For each such n, y_+ lies in one real interval. Its allowed v_+ classes are v0+g j, j mod L. At each actual h' the original character is exactly
    e(h' theta/M) e_M(h'(v_+-v_-)).
The first factor has bounded variation on this small interval, since |h'|=O(LK). For each of the allowed classes y_+ mod M, apply the fixed-step discrepancy above at the unshared modulus m_+. Partial summation gives the common density phi(m_+)/m_+ times the integral over the interval divided by M, with an additive O_eps(m_+^(1/2+eps)). The mesh M is a unit modulo m_+, so there is no coprimality or shifted-frequency loss. The main density cancels by
    sum_{j mod L} e(h' j/L)=0  when L does not divide h'.
It equals L for L|h', the exact control from the previous section. Shared factors involve only a fixed number of classes. Summing the error over B_- yields O_eps(m_- m_+^(1/2+eps))=O_eps(X^(3/4+eps)) at each admitted h'. The finite original band has O(K) terms and W(h')=O(omega^2); divide by a_+a_-~X to obtain the exponent -1/20. This proof applies to the same near strip, including its integer wraps, with no cutoff change or omission of E.

A nonvetoed control uses h'=M/5 mod M, and D=5 mod 10 as in replay. It has 32|h', L not dividing h'. Its shared additive factor is constant except at p=5. For the native samples the histogram of C+AB mod 5 is not constant, so the nontrivial primitive fifth-root sum is nonzero. The actual physical fiber also has a nonempty proper set of lower-lift roots at 5 and hence a nonzero fifth-root sum. This shows the new estimate is not just a local support veto. It does not assert that every remaining unshared complete coefficient is nonzero.

## Sources and scope boundary

The original lattice and complete Kloosterman input are the full-modulus proof archived as #2430 (frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d). The original stationary ranges and guard are those archived as #2461. This development uses no incomplete eight-Kloosterman interval estimate. Bounds are for the indicated fixed-d, mode-paired cross contribution only; the all-Brun and all-angular Boolean conclusion is open.

