# CORE-X31 · Adaptive Gaussian congruences and a smooth-modulus obstruction

Comparison: [CORE-X30, PR #3861](https://github.com/Samsen879/a303656/pull/3861). All exponent pairs below are actual pairs of nonnegative integers, and the residual is R = n − 3^c − 5^d.

## Obstruction for target-dependent moduli

Fix A ≥ 1 and 0 < θ ≤ 1. On X ≤ n ≤ 2X, consider any selection rule whose positive-residual certificates require two coprime positive integers D1,D2 with D = D1 D2 dividing R, D ≥ R^θ, and every prime factor of D at most Y = (log(2X))^A. Allow any further tests, any target-dependent choice of exponents, lattice, coordinate residues or orientation, and accept zero residuals separately. This models two Gaussian norm congruences in which exactness is to be obtained by removing a large smooth norm divisor. The rule can accept at most
\[
X^{1-\theta/(2A)+o(1)}
\]
distinct targets, even if all legal shifts are available. In particular it cannot cover the large terms of any fixed full progression.

To prove this, put δ = 1/(2A). For a fixed shift and T ≤ R < 2T, the number of admissible residuals is at most
\[
2T\sum_{\substack{D\ge T^\theta\\D\ \mathrm{Y\text{-}smooth}}}\frac1D
\le 2T^{1-\theta\delta}\prod_{p\le Y}(1-p^{-1+\delta})^{-1}.
\]
The first bound counts multiples of every eligible D. The logarithm of the Euler product is O_A(∑_{2≤j≤Y} j^{-1+δ}) = O_A(Y^δ) = O_A(√log(2X)). Sum over powers of two T up to 2X. There are O(log² X) physical exponent pairs since both powers are ≤ 2X, and each pair gives at most one zero-residual target. This proves the bound without assuming any independence between the moduli or their choices.

## Exact lifting with arbitrary coprime divisors

Let R>0, D=D1D2 | R, gcd(D1,D2)=1. Suppose t_j²≡−1 mod D_j for j=1,2, and let t be their CRT lift mod D. Impose the two linear conditions x≡t_j y mod D_j on the Gaussian coordinates. Their common lattice is the Gaussian ideal (D,t+i): membership is equivalent to x−ty≡0 mod D, since sending i to −t defines a surjective ring map onto Z/DZ. Thus the ideal has index D. The Gaussian Euclidean algorithm gives a generator g of norm exactly D: division by a nonzero Gaussian integer followed by rounding each coordinate has remainder norm at most half the divisor norm, and the index of (g) is the determinant |g|² of multiplication by g.

Consequently, for any explicitly represented quotient R/D=u²+v², write x+iy=g(u+iv). Then x²+y²=R exactly and each coordinate has magnitude at most √R. Taking absolute values supplies the required nonnegative coordinates with the original c,d. Conversely every witness satisfying both linear conditions comes from such a quotient. In square-difference coordinates U=x−y, V=x+y, the exact equation is U²+V²=2R with U≡V mod 2, and the two congruences are (1+t_j)U+(1−t_j)V≡0 mod 2D_j. Indeed their left sides equal 2(x−t_j y). There is no separate short-lift assumption. When D=R, the quotient witness is (1,0).

## The extension recovers genuine targets missed by the smooth rule

There are ≫ X/log X distinct targets n≡2 mod 65 in [X,2X] accepted with two nontrivial moduli in the unrestricted construction, and all but X^{1−θ/(2A)+o(1)} of these escape the smooth rule across their entire legal menus.

Use c=d=0 and integer a,b in [3√X/4,7√X/8] with a≡57, b≡1 mod 65 and gcd(a,b)=1. Then R=a²+b² lies between 9X/8 and 49X/32, and 65 divides R because 57²+1=3250. Hence n=R+2 lies in the claimed interval for sufficiently large X. Since gcd(b,R)=1, t≡a b^{-1} mod R is a root of −1. Take D1=5^{v_5(R)}, D2=R/D1. Both are nontrivial, because 5 | D1 and 13 | D2. Their roots are reductions of t, so the unrestricted lift succeeds with quotient 1.

For completeness, let L=√X/8 be the coordinate interval length. The box has (L/65)²+O(L+1) pairs in the specified residues. A common divisor d≥2 is coprime to 65 and at most √X. Each coordinate then occupies one residue class mod 65d. The number of pairs removed by the union bound is at most
\[
(L/65)^2\sum_{d\ge2}d^{-2}+O(\sqrt X\log X).
\]
Here the series is at most 1/4+∫_2^∞t^{-2}dt=3/4, so ≫X primitive pairs remain.

The collision bound used in #3861 can be seen directly. For two vectors z,z' of equal norm in the radius-√(2X) disk, either z=z', giving O(X) pairs, or z−z'=j h where h is a signed primitive integer vector and j≥1. Orthogonality gives z+z'=k(−h_2,h_1) for integral k. For each h the bounded j,k give O(X/|h|²) choices. There are at most 8m vectors with max(|h_1|,|h_2|)=m and m=O(√X). Summing gives O(X log X) ordered collisions. Cauchy–Schwarz on the primitive box gives ≫X/log X distinct targets. The first theorem removes o(X/log X) targets, including any that the smooth rule could certify using a different shift.

The obstruction is to large smooth norm divisors, regardless of how the rule finds them. It does not bound short inhomogeneous lifts lacking such a divisor. The split-ideal construction still requires finding the roots and a represented quotient at a supplied target. The progression argument constructs many exact targets, without proving that every term of that progression is represented. No global resolution or counterexample is asserted.
