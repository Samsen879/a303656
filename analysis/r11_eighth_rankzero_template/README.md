# A common eighth-layer zero-set template for all eleven native q=1 parents

On the 11 q=1 parents of the specific index76 chart, covering all 1,331 designated old rank-zero quotient roots from #217, the eighth-layer zero set admits a common triangular normal form over F_11:
```
B=0, A(A-U)=0, (A-U)Z0=0, AZ1=0.
```
This gives exactly 31*11^33 original-coordinate eighth-layer roots on this specified subfamily, extending the single parent of #219. All 1,331 old quotient roots have descendants; exactly 31/11^4 of the corresponding original seventh-layer points have descendants. This is not a statement about nonzero-rank branches, local scheme lengths, equivalence of ninth-layer carries, or integral solutions.

## Transport proof

For each parent use the original evaluator and the coefficient method of #219 to obtain K(w,eta), with w=(u,v) and eta=(a,b,zeta) of dimensions 2 and 7. The division by p³ is performed in the integer mod-p⁴ graph before coefficients are reduced. In frame alpha=7 only, first swap the two head coordinates. Exact coefficient identities then give:

1. Row 3 is kappa times (b+d*a+delta(w))², with nonzero kappa and affine delta.
2. After setting B=b+d*a+delta(w)=0, row 1 is nu*(a-a_-)*(a-a_+) with nonzero nu and affine a_-,a_+. Their difference is lambda*(u-gamma), lambda nonzero.
3. At either head root all eight rows together equal (u-gamma)*V_±*(C_±(u-gamma,v)+c_±.zeta); V_± are nonzero output vectors, C_± are at most quadratic, and the two constant row vectors c_-,c_+ are independent.

The verifier determines each of these identities in the entire supported coefficient degree: the total-degree-at-most-three Newton simplex works because 1!,2!,3! are units at 11. The affine collision coordinates gamma across the eleven parents are 0,1,9,2,2,9,1,0,6,8,6.

Set U=u-gamma, V=v, A=(a-a_-)/lambda and use the B above. Set Z0=C_-+c_-.zeta and Z1=C_++c_+.zeta; complete these with three constant independent rows on the tail coordinates. This is a reversible triangular polynomial coordinate change. With B=0 and A=0, the remaining equation is U Z0=0. With B=0 and A=U it is U Z1=0. At U=0 the two heads coincide and the remaining equations both vanish. These cases are equivalent to the displayed common system, with no change in the count of free coordinates.

The 121 old base points with U=0 have 11^5 choices for the next chart parameters; the 1,210 with U nonzero have two sets of 11^4. Each surviving parameter has the uniform original coordinate weight 11^27: the outer chart supplies 11^20 and the old rank-zero highest digit supplies 11^7. The eleven mod-121 parents are pairwise distinct. The exact total is (121*11^5+1210*2*11^4)*11^27=31*11^33. The raw controls translate the same normalized accepted and rejected parameter into three distinct parents alpha=0,1,7. The accepted representatives satisfy the original mod-11^8 equations; the rejected mod-11^7 points have nonzero original left-null carry.

## Reproduce

Take the three Python scripts and frozen evaluator/catalogue from [#217 at 8efc055](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero), and place [#219's eighth_one_parent.py at 1e540aa](https://github.com/Samsen879/a303656/blob/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent/eighth_one_parent.py) beside them along with this PR's script. Run `python3 -B q1_eighth_family.py frozen` with assertions enabled. Expected canonical records SHA-256 is `30f30d588f12059f8ea9ee63371260d47e775b915c520cf18201357ba15b6dc5`.
