# An exact eighth-layer split in the native index76 rank-zero chart

For the fixed parent (alpha,beta)=(0,1) of [#217](https://github.com/Samsen879/a303656/pull/217), each of the 121 previous rank-zero chart roots has an eighth-layer descendant. However, exactly 31/11^4 of its seventh-layer original-coordinate points (aggregated over the 121 roots) have such a descendant. The number of original-coordinate eighth-layer points from this subfamily is 31*11^32. This calculation does not cover the other ten q=1 parents, nonzero-rank branches, an infinite lift, or a Gram or integer solution.

## Compile the new digit on the shared plane

Fix an odd p, parent X mod p² and a maximal unit minor of A=DF(X). With f=F(X)/p² and H_j the degree-j Hasse polynomial at X, Taylor gives
```
p^(-2) F(X+p²Y) = f+AY+p²H2(Y)+p⁴H3(Y) mod p⁶.
```
Sufficient input precisions are F(X) mod p⁸, A mod p⁶, H2 mod p⁴ and H3 mod p². The fourth Hasse term does not enter. In the rank-rho=0 second chart, the projected divided gate G8 is quadratic plus p² times a cubic mod p⁴. The cubic feedback is the projection of H3(Y0)+DH2(Y0)h, with Y0 the first affine graph and h its p² regular correction. Terms from p⁴ corrections to the regular graph are either killed by linear projection or disappear at this precision.

For this chart let phi(w) be the old rank-zero affine plane of representatives, L the six old root tangent columns, and e an integral complementary normal. Here G8(phi(w)) is zero mod p³, and the old rank zero makes DG8(phi(w))L zero mod p² and DG8(phi(w))e zero mod p. The new condition after parameterizing the chart is
```
K(w,eta)=G8(phi(w)+p L eta_T+p² e eta_N)/p³ mod p
        = K0(w)+K1(w) eta+Q(eta).
```
The degrees of K0 and K1 in w are at most three and two; Q is a shared homogeneous quadratic independent of w. Indeed the cubic's contribution to the squared displacement is multiplied by p² and vanishes mod p⁴. The quadratic on tangent displacements is divisible by p³ because the old gate vanishes on the mod-p affine root component, and the projected quadratic restricted to its tangent directions is zero mod p. If two G8 coefficient packets agree mod p³ in this fixed old chart then their difference is p³D(t); their new K only differs by D(phi(w)) mod p. Thus omitted highest source digits can change the carry K0 but not K1 or Q. Verifier tests the same slopes using the p⁷ truncation, and original small-prime examples demonstrate that none of the four new source precisions can simply be discarded.

## Exact native branches and raw controls

Write w=(u,v), eta=(a,b,zeta) with five components of zeta. In the fixed coefficient frame, row 3 is 6(b-2a+1-6u-5v)^2; after this vanishes, row 1 is 9(a-2+3v)(a-2-4u+3v). The possible heads are (2-3v,3+6u-v) and (2+4u-3v,3+3u-v). At each head all rows other than zero vanish, and row zero is respectively
```
u (3+8v+9u+2uv+9u² + (5,9,4,1,6)·zeta)
u (5+10v+7u+10uv+u² + (2,6,4,8,8)·zeta).
```
These identities are checked in full coefficient scope by exact Newton interpolation with known degree bounds. For u=0 the two heads coincide and all 11^5 zeta work. For u nonzero the heads are distinct and each has 11^4 solutions. Across 121 roots this is 31*11^5 compatible eta. Each such eta leaves 11^20 outer graph digits and 11^7 inner highest digits, giving the asserted count. All seventh-layer points here total 121*11^27, and a compatible individual seventh-layer point has exactly 11^7 descendants by the original Jacobian of rank 25 in 32 variables. Thus the fraction of liftable seventh-layer points is exactly 31/11^4.

Raw evaluation checks a positive and a negative on the same old w=(0,0); the seventh-layer witness originally printed by #217 has no eighth-layer descendant: row 15 (zero-based) is 4*11^7 mod 11^8 and does not change under any standard highest-digit step. The general affine top-digit rule follows from ordinary Taylor at the original coordinates, since products of two top digits vanish at the target precision.

## Replay

Use the evaluator, frozen inputs, and three base scripts from #217 at
`8efc05583b5128af699a9a5e2e4b63e417edf0ac`. Copy this new
`eighth_one_parent.py` beside them, then run
`python3 -B eighth_one_parent.py frozen` with assertions enabled.
The checker hashes the frozen inputs. The canonical output record SHA-256 is
`9afaf184fa9ac72071ca7fcfbcf908b07598fd7208938292e26a429d8b223800`.
