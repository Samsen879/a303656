# Index-1 seventh-layer counts on the eleven u+v=-1 parents

In the literal rank-zero plane certified by [#346](https://github.com/Samsen879/a303656/pull/346), the eleven parents u+v=-1 all have exactly 31*11^19 = 1,895,931,803,900,850,935,021 roots modulo 11^7 in the original 32 coordinates. Their prior count is 31*11^16. Every old reduced rank-one branch dies at layer seven. A fraction exactly 1/121 of the actual sixth-layer roots extends. The scope is native catalog index 1, twist 1, original gauge x_2=1, and constants (1740,1722,1688,1362). This does not count other parents or any later lifts.

## Weighted coefficient contract and carry

Put p=11. A unit block of size 27 determines an integral implicit graph over coordinates 27 through 31. The remaining original row indices are 14,15,28,29,30,31. Along the literal parent line, the free coordinates are y_free+p*A(u)+p^2*h. To get all residuals modulo p^7 it suffices to keep monomials of weighted degree at most six, with weights (1,2,2,2,2,2) on u and h. The 112 lower-set Newton nodes have unit factorials. Divisibility by p^4 at every node and Newton inversion gives coefficient divisibility and a single packet H=F_out/p^4 modulo p^3 for the whole line.

Fix u, write P(h)=H(u,h) and Q=P mod p, and take an old low root h0. Set J=DQ(h0). For a sixth-layer compatible h0 choose t0 solving J*t0=-P(h0)/p mod p and let K be a basis of its kernel. The seventh-layer gate on a free second digit w is the projection to coker J of

    P(a)/p^2 + (DP(a)*K/p)*w + Q^(2)(K*w) mod p,   a=h0+p*t0.

Taylor expansion at a after substituting h=a+p*K*w+p^2*eta gives precisely this gate and the subsequent J*eta. Actual coefficients modulo p^3 are used before dividing. Each successful w has p^(15-rank J) lifts in the original counting convention: the third free digit contributes p^(5-rank J), two unconstrained top digits contribute p^10.

For each parent, the sixth-layer packet gives twenty rank-one affine two-planes and 121 low points with rank zero. In original row 29, the whole packet is zero coefficientwise modulo p^2. Thus its p^2 quotient mod p depends only on u,h0. It is a nonzero constant on each rank-one plane, certified at all ten unisolvent cubic nodes, and takes opposite values on the two planes of each rank-one quotient root. For rank zero, 110 low points give an exact three-coordinate quotient with 22 roots and eleven give a two-coordinate quotient with eleven roots. Restoring translation dimensions gives (110*22*p^2+11*11*p^3)*p^15=31*p^19.

In these parents the original rank is always 27, so each sixth-layer root with any lift has p^5 children. The root ratio is therefore N7/(p^5*N6)=p^-2. The verifier prints the full literal parent and direction, a genuine seventh-layer positive and the [#346](https://github.com/Samsen879/a303656/pull/346) prior positive which is now a true sixth-layer nonlift. The original 33-by-32 lift equations, not just reduced labels, are directly checked.

Set BASE to the [pinned evaluator and arithmetic helper directory](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero). Run `PYTHONPATH="$BASE" python3 -B index1_seventh.py "$BASE/frozen"`. Expected canonical ledger digest: 54bd7023e66f3777dac54f9ee6f7ec95caf6471542669e972babb575fcbf0d30.
