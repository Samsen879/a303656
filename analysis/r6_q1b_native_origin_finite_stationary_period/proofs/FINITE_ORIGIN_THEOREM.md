# Exact finite-prefix zero criterion and an origin-preserving lower bound

Independent review supplement, 2026-12-01. All moduli and lengths below are finite positive integers. The two native bases are `b=3,5`; exponents start at zero throughout.

Write

\[
A_b(d,h;L)=L^{-1}\sum_{j=0}^{L-1}\zeta_d^{-h b^j},\qquad (h,d)=1.
\]

Let `P_b(d,h)` be the eventual complete-orbit coefficient, `k_b(d)=ord_(d/b^{v_b(d)}) b`, and let `Z_b(d)>0` mean that the eventual primitive coefficient is nonzero. This does not depend on the primitive numerator `h`, by Galois conjugacy.

## Theorem 1: finite zeros, with exact quantifiers

For every `b in {3,5}`, every positive `d,L`, and every primitive `h mod d`,

\[
\boxed{A_b(d,h;L)=0\iff b\nmid d,\quad k_b(d)\mid L,\quad Z_b(d)=0.}
\]

If `b` divides `d`, put `K=Q(zeta_(d/b))`. The terms with `j>=1` all lie in K, while the term with `j=0` is a primitive d-th root and is not in K. Indeed

\[
[\mathbb Q(\zeta_d):K]=
\begin{cases}b-1,&v_b(d)=1,\\b,&v_b(d)\ge2,\end{cases}
\]

which is greater than one. Thus the retained exponent-zero term cannot cancel the remaining terms. This covers `L=1` and `L<v_b(d)` without exception.

If `b` does not divide `d`, multiplication by b defines a Galois automorphism `sigma_b`. If the unnormalized prefix sum is zero, applying `sigma_b` and subtracting gives

\[
\zeta_d^{-h b^L}-\zeta_d^{-h}=0.
\]

Hence `b^L=1 mod d`, so `k_b(d)|L`. The prefix is then exactly `L/k_b(d)` complete unit orbits, proving both directions. For `d=1`, the sum is L and the right-hand side is false because `Z_b(1)>0`.

## Corollary 2: complete finite Gaussian support

For all positive lengths `ell,m` and every `d|V`, the native profile `J_V=mu_3*mu_5*nu_V` has zero primitive d coefficients precisely when

\[
w(d)=0
\]

or at least one native axis satisfies

\[
b\nmid d,\qquad k_b(d)\mid L_b,\qquad Z_b(d)=0.
\]

In particular, the stationary support is contained in the finite support for every positive pair of lengths:

\[
\operatorname{supp}\widehat H_V\subseteq\operatorname{supp}\widehat J_V.
\]

The finite support can strictly exceed the stationary support; an eventual blocked nonunit axis is never a finite zero.

If `15|V`, then for every positive `ell,m` the minimum additive period of `J_V` is

\[
\begin{cases}V,&v_2(V)\ne1,\\V/2,&v_2(V)=1.\end{cases}
\]

For the first case, both finite native axes are nonzero at the primitive V sector, as is the Gaussian coefficient. The second case follows because every frequency with 2-adic conductor depth one has zero Gaussian coefficient, while the primitive `V/2` sector is nonzero. In the actual complete Q, `15|Q` and `v2(Q)>=2`, so the finite minimum period is Q for every positive native rectangle. In actual Q_I, the independently proved primitive `Q_I` stationary sector is nonzero, so the support inclusion gives finite minimum period `Q_I` for every positive native rectangle as well.

This is a statement about J. It does not assert the same minimum period for `D=J-H` or for a weighted product.

The stationary canonical-coset theorem must not be silently reused for finite J. For example take `V=7^2*13^2=8281`, `M0=13^2`, `L=49`, and the frequency coset `omega=1 mod49`. Its stationary canonical conductor is `7^2*13=637`. At native lengths `ell=42,m=1`, the canonical finite J sector is zero: `ord_637(3)=42`, and the eventual 3-axis is blocked at `7^2`. But conductor 8281 occurs in this same coset, has `ord_8281(3)=lcm(42,39)=546`, and hence has a nonzero finite 3-axis; the length-one 5-axis is also nonzero. Thus the whole finite block is live. Lowering a free odd prime power can change the divisibility condition `k|ell` even though it preserves the stationary support implication.

### Native onset: every complete low-history block is finite-live

For every `6|M0|V`, every positive `ell`, every positive odd `m`, and every frequency coset `omega mod(V/M0)`, at least one frequency in the coset has nonzero J coefficient.

Choose the reachable stationary canonical conductor merely as a witness, without applying a stationary iff to finite J. Its 3-adic depth is positive: a free 3 has depth one, while a forced 3 has even greater depth. Its 2-adic depth is zero when free and at least two when forced, since `2|M0`; therefore its Gaussian coefficient is nonzero. The finite 3-axis is nonzero by its retained origin. If 5 divides this conductor, the finite 5-axis is also nonzero by its origin. Otherwise its multiplicative order for 5 is even, because the conductor is divisible by 3 and `ord_3(5)=2`; that order cannot divide odd m, so Theorem 1 again makes the finite axis nonzero.

The actual low-history modulus contains 24, and the certified actual onset length `m=62921075542981847169` is odd. Thus in the full Q at that actual onset, no complete low-history Fourier block is identically zero for J, even though the stationary H has exact zero blocks. In Q_I the same finite conclusion holds for all positive lengths, since every block already contains an H-live frequency and stationary support is contained in finite support.

This does not prove strictly positive energy for every possible nonnegative low-history weight: a weight may vanish where a nonzero block is supported. It proves that a block cannot be discarded by a Fourier-zero argument. Any further vanishing under the original weight requires certification of that original conditional law.

## Theorem 3: quantitative, same-quantifier omission control

Suppose the primitive d sector of J is nonzero. Let

\[
T=\left(\sum_{u<\ell}\zeta_d^{-3^u}\right)
  \left(\sum_{v<m}\zeta_d^{-5^v}\right).
\]

This is a nonzero algebraic integer in `Q(zeta_d)`. Its field norm is a nonzero rational integer. Writing `T_h` for its primitive Galois conjugates gives

\[
\prod_{(h,d)=1}|T_h|^2
=|N_{\mathbb Q(\zeta_d)/\mathbb Q}T|^2\ge1.
\]

Arithmetic-geometric mean therefore gives

\[
\sum_{(h,d)=1}|T_h|^2\ge\varphi(d),
\qquad
\boxed{E_d(J)\ge\frac{w(d)\varphi(d)}{d^2\ell^2m^2}.}
\]

The constant is sharp under the stated all-positive-length quantifier: `ell=m=1` makes T a root of unity and gives equality.

Consequently fix any modulus V and any divisor d of V. At every actual window `(X,2X]` for which the primitive d sector of `J_(X,V)` is nonzero, `N=floor(2X)-floor(X)>=2V`, and the native lengths are positive, every V-periodic approximation K whose complete primitive d sector is zero satisfies

\[
\boxed{\mathcal A_X|J_V-K|^2
\ge\frac{w(d)\varphi(d)}{2d^2L_3(X)^2L_5(X)^2}.}
\]

Proof: the omitted primitive sector contributes its full energy to the Haar error. The nonnegative window bridge has factor `V floor(N/V)/N>=1/2`. No endpoint is replaced by an average phase, and N is not replaced by X.

For actual Q or Q_I the choice `d=V` is active at every positive native rectangle. Thus the displayed obstruction applies even when an approximation retains all smaller primitive sectors. For a fixed V its right side is of order at least `(log X)^(-4)` and eventually exceeds every fixed `C/N(X)`. The constant can be extremely small; this does not certify failure of any particular finite numerical budget.

## Reproduction and scope

Run `python verify_finite_origin.py`. It directly constructs cyclotomic polynomials and divides native finite-prefix polynomials, rather than testing only the order criterion. The deliberately short controls include an eventual blocked unit axis, a blocked nonunit axis, finite lengths below the preperiod, and a mixed Gaussian sector. The proof above, rather than finite enumeration, supplies all quantifiers.

The new algebraic-integer lower bound uses the exact integer numerator of the original finite prefix. It neither shifts the exponent origin nor uses a statistical independence hypothesis.
