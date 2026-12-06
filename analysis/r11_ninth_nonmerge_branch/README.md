# An exact ninth-layer carry curve on one complete nonmerged branch

In the native index76 parent (alpha,beta)=(1,4), take the entire designated eighth-order subbranch U≠0, A=U, B=Z1=0 of [#223](https://github.com/Samsen879/a303656/pull/223). The original-coordinate mod 11^9 count on this subbranch is exactly 11^36. This is not the whole chart, the other branch, or a statement about integral or Gram solutions.

Let p=11 and theta=(u,v,z0,z2,z3,z4) denote the six free field parameters with u≠0. The actual carry c=G9(t(theta))/p^4 in the fixed original graph of [#224](https://github.com/Samsen879/a303656/pull/224) is assessed modulo the image of its true next-digit map M. In the frozen coordinates write
```
D = 6+9u+v+8z0+10z2+7z3+5z4
E = 7+5u+3v+2z0+8z2+10z3+4z4.
```
The only nonzero possible rows of M are
```
(10u,2z0,5u,5u,u,9u,8u)
(  0, 2u, 0, 0,0, 0, 0)
(  D,  E, 0, 0,0, 0, 0).
```
Rows are zero-based. The third-index carry is c3=2(D²-u³-2), with c4,...,c7 zero. When D=0 the other left-null condition is
```
Xi = 2u*c2 - E*c1 = u-u³*z0+6u⁴.
```
The condition D²=u³+2 and, in the D=0 case, Xi=0 is necessary and sufficient: u≠0 gives rank at least two from the first two rows, and rank three precisely at D≠0. These are raw carry identities, not consequences of the normalized eighth-layer zero set.

The verification starts from the immutable original evaluator, solves its unit block, uses integer polynomial representatives of the inverse branch chart, and takes the actual integer quotient before reduction. From the G9 degree/precision bound and tangent substitution, the composite carry has degree at most five, determined by 462 Newton nodes in six variables; coefficients here turn out to have degree only three. It checks identities on whole coefficient spaces after substitution, plus raw digit differences and two independent original-row positive/negative controls. One negative control satisfies the curve but fails Xi and has an unchangeable nonzero row-14 carry, so the curve alone is insufficient.

For D≠0, the cube map is bijective on F_11 and 2 is nonsquare, so there is one nonzero u for each of ten nonzero D. Four other parameters are free and z4 is fixed by D. Hence 10*11^4 rank-three compatible fibres. For D=0 the curve gives u=4, Xi=2z0, leaving 11^3 rank-two compatible fibres. Each rank-r fibre has 11^(7-r) next chart digits with 11^27 original points per digit, as counted in #224. The total is 10*11^4*11^31+11^3*11^32=11^36.

## Replay

Use frozen input and the three base scripts at [#217](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero), plus the respective drivers at [#219](https://github.com/Samsen879/a303656/tree/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent), [#223](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template), and [#224](https://github.com/Samsen879/a303656/tree/8bfea5a8f580cc59b88cd8b3e3ced6740109f47f/analysis/r11_ninth_matched_fibre). Run `python3 -B ninth_nonmerge_branch.py frozen` with assertions on. Expected coefficient SHA-256 (carry, matrix) is `2e02ed9a18b0916338e5996694729c5a335d6d3eb03bebd3191eb166778be411`, `5d0dc4c078f7b2eb8316be837514f23e976cd972be1df172e940767641e9d5e9`.
