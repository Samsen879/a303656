# A two-stage shared-fibre covariance bound and exact countercontrols

This note gives a reusable bound for a finite group of dependent survivor martingales and an exact native validation. It does not lower the global numerical bound in [#216](https://github.com/Samsen879/a303656/pull/216) or prove density one.

## Model and proof

Each phase i uses a fixed prior law of labels. At every prime p, the target N_p is one independent uniform on the p values, shared across all phases; a label survives if it differs from the target. Let F_y reveal targets up to y, and S_{i,y} be its phase's surviving prior mass divided by delta_y=prod_{p<=y}(1-1/p). The phases need not induce independent labels. Assume their unconditional label atoms at p are at most a_p and that c_p=delta_{p-}^{-1} p a_p/(p-1)^2 is summable, as in [#166](https://github.com/Samsen879/a303656/pull/166). Write C_z=sum_{p>z}c_p.

At p let w_{i,t} be the posterior label masses on a positive phase survivor set. Then Delta_i=S_i(1-p w_{i,N_p})/(p-1). The exact conditional covariance of Delta_i,Delta_j is
```
S_i S_j [p sum_t w_{i,t}w_{j,t} - 1]/(p-1)^2.
```
If either mass is zero, the covariance is zero. Otherwise sum_t w_{i,t}w_{j,t} is at most the smaller of the two maximum posterior atoms, and the latter are bounded by a_p/(delta_{p-} S_i) and a_p/(delta_{p-} S_j). The resulting covariance upper bound is c_p min(S_i,S_j). This covariance formula allows signs of either kind. With diagonal i=j the same bound yields L² convergence by summable martingale increments.

For fixed y<=z, let lambda be a nonnegative F_y-measurable weight vector (finite almost surely). Entrywise conditional orthogonality, then concavity of min and the martingale identity, give
```
Var(lambda.S_infinity | F_y) <= lambda^T [
   Cov(S_z | F_y) + C_z E[(min(S_{i,z},S_{j,z}))_ij | F_y]
] lambda .
```
Here the last step is the law of total variance. Nonnegative weights are essential for using the entrywise upper estimate. At a finite prefix the exact Cov term can be computed over the actual common fibres; later dependence has not been replaced by independence.

For two phases, terminal common zero implies zero of whichever phase has larger present mass. Conditional Cauchy–Schwarz therefore bounds its probability on an F_y-event A by E[1_A C_y/(C_y+max(S_1,S_2))], with the natural value 1 if both current masses vanish. The reduction relative to the one-phase upper bound equals the mean positive part of the difference of the corresponding two one-phase bounds. This estimates improvement in a bound, not the actual probability one phase rescues the other at the terminal limit.

## Exact native finite check and a genuine missing uniform gate

In slice b=2 mod 216, phases (1,5),(1,17), inert rows 7,11,19 have a common 45 by 5 label period. Among the 180 fibres with first mass <=3/4, 130 have second mass >3/4, while 50 remain jointly low. For that chosen set of fibres, the conditional upper bound falls from about 0.03424 to 0.03023. On the earlier shared fibre N_7=N_11=1, the p=19 covariance is negative and the two-stage bound is strictly lower than its one-phase analogue. The code checks exact fractions and the inherited tail budget.

The adaptive inverse moment E[1/max(S_1,S_2)] is neither nondecreasing nor nonincreasing over cutoffs 7,11,19, as the exact script shows. The phases are entirely indistinguishable on the first two cutoffs: in any finite window W and two phases sharing c, the second Haar exponent can be translated to identify labels simultaneously if gcd(18,lcm_{p in W} ord_p(5)) divides d'-d. This follows by solving 18h = d'-d modulo the common order. Do not extrapolate the finite inverse-moment improvement by Jensen.

A sufficient but unproved next gate uses a pair in each low slice and a deterministic t_y>=C_y tending to zero. Along any deterministic y sequence tending to infinity, a uniform bound on E[1_{S_1<=t_y}(t_y/S_2)^alpha] for some alpha>0 would rule out terminal common zero. On terminal common zero both S_i/t_y tend to zero from the posterior success bound and martingale convergence. Fatou contradicts the uniform bound; products with zero mass can be interpreted in the extended nonnegative sense on the indicator set. The real-integer transfer in #216 would then imply density one, still not the pointwise claim.

Run `python3 verify.py` with assertions enabled. Exact finite enumeration and directed rounding are separated from the inherited analytic tail beyond 35801.
