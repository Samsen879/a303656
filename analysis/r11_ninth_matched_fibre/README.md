# A ninth-layer obstruction invisible to the eighth-layer zero template

At index76 take the q=1 parents alpha=0 and alpha=1 of #223. For the same normalized coordinates (U,V,A,B,Z)=(1,2,1,0,0), both original eighth-layer gates vanish, and both ninth-layer digit maps have rank 3. The actual ninth-layer original-coordinate fibre is empty at alpha=0 and contains exactly 11^31 roots at alpha=1. An explicit 32-coordinate witness in the latter fibre passes the original mod-11^9 evaluator. The zero template transports solutions at the old precision, not their higher integer carries.

## Carry class in the true Jacobian cokernel

Work on the same fixed mod-p² parent, chosen first unit block and second rank-zero chart. Write f=F(X)/p² and Y=(x-X)/p². The normalized Taylor polynomial mod p⁷ is
```
f + A*Y + p² H2(Y) + p⁴ H3(Y) + p⁶ H4(Y).
```
Solving the unit block then dividing the residual by p⁴ gives the exact projected G9 mod p⁵. In this rho=0 chart the degrees are at most two plus p² times a cubic plus p⁴ times a quartic: one obtains this by substituting the affine graph and its p² and p⁴ corrections into the corresponding Hasse terms. Unit residuals are zero.

At an old root t=phi(w)+H eta, H=[p L, p² e]. Keep the original eight rows of the eighth gate K, not an equivalent reduced zero-set system. On the given old affine component, the quadratic in the tangent directions is zero mod p. In the Taylor expansion at t by p H tau, terms of degree at least two consequently vanish mod p⁵: pure tangent squares acquire p⁴ from the displacement and one further p from the Hessian, mixed and pure normal squares already have p⁵ or more, and all higher powers are beyond the precision. Thus the actual next condition is
```
(D_eta K) * tau = -G9(t)/p⁴ mod p.
```
The coefficient columns can also be obtained as exact raw finite differences (G9(t+p H_j)-G9(t))/p⁴ mod p. A change of representative by p H tau adds a vector in that linear image to the inhomogeneous carry. Its class in the cokernel is therefore the invariant to transport at this stage. Equal zero sets, or equal matrix rank by itself, do not identify this class. In particular a row that is a square at the previous layer can have zero derivative at a root but a nonzero new carry.

For U=1,V=2,B=0,Z=0 the two values A=0,1 on alpha=0 have left carry entries 10,7 and on alpha=1 have 2,0. The single compatible instance has 11^(7-3) next chart digits. Each such digit leaves 11^27 original choices: six free tangent parameters mod p⁷ and one free normal parameter mod p⁶, with their first three digits fixed, and unit coordinates uniquely solved. This yields 11^31. Applying a common candidate digit to the two A=1 branches gives a direct obstruction in row 27 at alpha=0 (zero-based); the nonzero p^8 carry cannot be changed by any of the 32 highest original-coordinate steps. The compatible branch has zero residual in all original rows.

## Reproduce

Take the three base Python scripts and frozen evaluator/catalogue from [#217 at 8efc055](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero), `eighth_one_parent.py` from [#219 at 1e540aa](https://github.com/Samsen879/a303656/blob/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent/eighth_one_parent.py), and `q1_eighth_family.py` from [#223 at d6d73bc](https://github.com/Samsen879/a303656/blob/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template/q1_eighth_family.py). Put this new driver beside them and run `python3 -B ninth_matched_fibers.py frozen` with assertions enabled. The successful witness's canonical SHA-256 is `23e72a0300e1d5ad49f0a55b0db9e78f9d7c479414a52053203841bdf29944ac`. Exact scope is four fixed fibres, not a whole ninth-layer count, equivalent local rings, a Gram presentation, or an integral solution.
