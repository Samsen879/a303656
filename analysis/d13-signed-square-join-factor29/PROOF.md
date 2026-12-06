# Height-constrained signed Gaussian product joins

## Hypotheses

Take positive integers A,S,a,b with ab=A. The plus stock consists of two finite indexed lists of positive products x_i and y_j. In each part of a search, d=s x_i y_j is required to divide S, with a fixed positive scale s. Keep separate indices even when their modular images coincide. Put t=S/d and B=A+S. For D=13 the head and height budget are fixed. The two hard row primes are distinct odd primes P,Q outside {13}. Require that 26 is a unit at P,Q and that S is a unit modulo 13 P Q. In this application v_13(A)=v_13(a)=1 and all original numerator expressions are even. The odd head is handled by the phase restriction described below.

## Signed equations and exact height

With X=(3(b-13a)+2(t-13d))/26 and Y=(3(t-13d)-2(b-13a))/26, the condition modulo 13 for integral Gaussian coordinates is d=-2S/(3b). Indeed the first numerator gives 3b+2t=0 modulo 13, which implies the second since 3t-2b=-13b/2. The factor 2 in the denominator is handled by the evenness hypothesis. The modulus 13 address must preserve the signed value of d.

Set U=B+2(X^2+Y^2). The trace identity and the budget are
\[
26U=169a^2+b^2+169d^2+t^2,\qquad
26(U-B)=(13a-b)^2+(13d-t)^2.
\]
Given an upper bound V on U, define J^2 to be 26(V-B)-(13a-b)^2. A negative residual kills the anchor. Otherwise set j=floor(sqrt(J^2)). The exact integer d interval is
\[
L=\left\lceil(\sqrt{j^2+52S}-j)/26\right\rceil,\qquad
R=\left\lfloor(\sqrt{j^2+52S}+j)/26\right\rfloor .
\]
This follows from strict monotonicity of 13d-S/d for d>0 and algebraic inversion, using that 13d-t is integral. A lower strict height test, when required, is checked on a reconstructed candidate.

For z=X+iY, alpha=3-2i and beta=2+3i the original products are
\[
G_-=2z(z+\alpha a+\beta d),\qquad
G_+=2(z+\alpha a)(z+\beta d).
\]
Their squared norms are U^2-B^2 and U^2-(S-A)^2 respectively. Direct expansion gives G_+-G_-=(24+10i)ad. The terminal check evaluates both signed products, both heads, ordinary height, all seven valuation columns and all 42 inert conditions on the reconstructed integer.

## Keep the Gaussian sign and quotient the hard primes

For p=P or Q put M=169a^2+b^2 and z_p=d^2 mod p. Given a hard-prime output sign epsilon=U mod p, the local trace equation is
\[
169z_p^2-(26\epsilon-M)z_p+S^2=0\pmod p .
\]
Keep the nonzero roots z_p that are squares, recording epsilon with each residue. Distinct output signs give distinct residues because 26 is invertible and epsilon is nonzero in the application. For each frozen marked cell write F_e(z)=((M+169z+S^2/z)/26)^2-3^e. Evaluation of F_e(z_p+ph) mod p^2 is its value at z_p plus ph F_e'(z_p). For a nonzero derivative, the valuation-one condition deletes exactly the unique digit for which the residual vanishes mod p^2. For a zero derivative the condition is constant on the entire digit. Cells prescribed valuation zero are checked modulo p. Each admissible higher z residue lifts to two raw d residues because d is a unit and the derivative of d^2 is 2d. The replay also computes the raw forbidden digits independently and verifies this affine pullback for every retained raw root.

The multiplicative map
\[
\kappa(d)=(d^2\bmod P,\ d^2\bmod Q,\ d\bmod 13)
\]
recovers both requested hard-prime signs from their trace roots and keeps exactly the original Gaussian orientation at 13. Its kernel on units modulo 13 P Q has size four, with independent choices of the signs at P and Q and the value +1 at 13. Every folded target in the application has four distinct raw targets. In particular replacing d by -d at every prime keeps the squared hard-prime coordinates but changes the Gaussian orientation, which is tested separately. For a fixed target tau and right index j, the exact required left address is tau divided by kappa(s) kappa(y_j) in the product group. Equality of this address is equivalent to the two hard base conditions and the signed 13 condition. The subsequent p^2 check uses the recorded digit sets and the original valuation reads.

## Certified height pruning and work

Write [l_i,u_i] and [r_j,v_j] for integer outward enclosures of lambda log2(x_i) and lambda log2(y_j). Write [L0,R0] for an outward enclosure of the log window for ceil(L/s) through floor(R/s). A true pair requires l_i+r_j <= R0 and u_i+v_j >= L0. Compute enclosures from integer leading chunks. If c=floor(f/2^h), use 2^h c <= f < 2^h(c+1), with the exact value when h=0. The log floor and ceiling of endpoints use bit lengths of the positive integer powers with exponent lambda. The operation thus uses bounded leading words and exact integer arithmetic. Summing bounds over stock exponents preserves inclusion.

Let Umax be the largest left upper bound and W_R the largest right width. Sorted right lower bounds restrict the scan to [L0-Umax-W_R,R0]. In that range drop each right record with v_j+Umax<L0. For each retained record and target, look up exactly one left residue bucket. In a bucket of maximal width W_L, sort by left lower bound and restrict to [L0-v_j-W_L,R0-r_j]. Check both inequalities on each remaining index. Every omitted pair fails one necessary bound, and the only additional checks are exact residue, valuation, and native replay.

Let N_L,N_R be half-list lengths. Let J_theta count the scanned right range in a phase and R_theta count the right records after the upper-bound cut. With T_theta folded targets and maximum left bucket size b_max, preprocessing uses O((N_L+N_R)log(N_L+N_R)) word operations and linear records. The indexed search uses O(sum_theta[J_theta + R_theta T_theta (1+log b_max)] + C) expected word operations with hashing, excluding the arithmetic on reconstructed survivors. C counts visited left bucket records after interval slices. A balanced residue dictionary instead adds an O(log N_L) lookup cost. These bounds explicitly depend on height occupancy and collision sizes. For given right sets, the folded query count R_theta T_theta is exactly one fourth of the raw count in this D=13 application. It does not require a bound on the number of full product pairs outside the selected height interval.

## Authenticated finite application

The 37-factor plus stock is read from SHA-pinned compact_stock.txt. Keep every factor capacity except the factor at zero-based index 29, of capacity one. It is exactly 1326817 times a coprime 1175-bit cofactor. The replay verifies the product, the exact divisibility, and primality of 1326817. The split family selects exactly one of those two factors in d. Thus each split part is genuine and cannot occur as a whole-factor word. The two halves have 786432 left and 131072 right indices after taking the split factor out and moving each proper component into the scale. All left folded addresses are distinct. The hexadecimal SHA-256 fingerprints of the split atom and its cofactor are respectively
\[
\texttt{52ccf2db4140d6dd446cbc32570c0ec547e99611f25cefff1115fb90e4e27a3e}
\]
and
\[
\texttt{7fb505f99d3bcce1867e71354f023ad13a625d0199fa542b433e3e4ad9b15746}.
\]

On the minus side start at 42623835, pin valuations at 2,13,73,P,Q to 1, change exactly one whole nonpivot minus factor by a capacity-compatible nonzero amount, and allow all interior minus phases. An interior minus phase makes both a and b divisible by 3. The 3-head then forces d or t to be a 3-adic unit, so the only eligible plus phases are 0 and 22610. The plus trace is 26 modulo 128 for every odd plus divisor, which permits an exact separate 64-head cut. Of 169 possible minus changes, 151 change-and-phase pairs pass the independent height interval, 43 pass the dyadic head, and 18 admit every local marked square-depth row including 5501. These yield 72 cells after taking both endpoint phases and both proper split components.

Before height pruning the raw join would take 276824064 product-to-residue probes. Signed-square merging alone bounds that by 69206016. With the right height screen, the raw replay actually makes 894176 probes and the folded replay makes 223544. Both return zero pairs in the height enclosures. The replay reconstructs the two known ordinary-height seven-row witnesses, the original three-row control 42623835 and the hard-pair control 3486667867. It evaluates all 49 integer valuations on each, the 42 inert tests, both heads, both signed norms and the actual height. The latter two controls fail height. The unit-sign mutation at 13 is also checked. The certificate covers the stated 72 cells and leaves other internal splits, other minus domains and the full D=13 problem open.
