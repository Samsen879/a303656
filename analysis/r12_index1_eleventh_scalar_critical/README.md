# Close the original index-1 rank-zero line at the eleventh layer

All eleven literal u+v=-1 parents of [#362](https://github.com/Samsen879/a303656/pull/362) have 10*11^28 genuine original-coordinate roots at 11^10 and zero at 11^11. Combined with #346, this closes the specified 121-parent rank-zero fourth-layer plane: 99 fail at the fifth layer, eleven at the sixth, and eleven at the eleventh. This is only that rank-zero stratum of index 1 (twist 1, gauge x_2=1), not all catalog index-1 parents or an integer conjecture result.

## Precision and reusable scalar criterion

The original unit rank-27 graph leaves five free coordinates and residual rows 14,15,28,29,30,31. With physical shifts p in the parent coordinate u and p^2 in h, use weighted cutoff ten to recover the residual mod p^11 from 672 Newton nodes. Factorials are units; dividing by p^4 is coefficientwise. The resulting P_u(h) mod p^7 gives B(t)=P_u(h0+p*t)/p^2 mod p^5 from constant, Jacobian, quadratic and cubic Hasse terms at sufficient input precisions p^7,p^6,p^5,p^4. The cubic coefficient is retained with factor p. Higher t terms vanish at that precision.

Suppose one coordinate B_i equals p^s R coefficientwise mod p^(s+2). If the reduced R and its full ambient gradient are zero coefficientwise on affine leading family a(g), then every higher correction has exactly the same next scalar carry:

    B_i(a(g)+p*w) = p^(s+1)*(R(a(g))/p) mod p^(s+2).

Taylor expansion proves this; a tangent-only derivative vanishing would not suffice. Here i is original row 28, s=3, and the leading family on each surviving coset has dimension two. The checker verifies the five ambient gradient components with six unisolvent quadratic nodes, and the constant nonzero carry at ten unisolvent cubic nodes. Each of the 88 simple cosets has one of carries 2,5,6,9, each occurring 22 times. Each of the 22 double cosets has carry 3 or 8, each occurring 11 times. All higher corrections fail, and restoring the original normalization gives F_28=p^10*c mod p^11 with c nonzero.

The two genuine tenth-layer controls in #362 each have a zero original Jacobian row 28, but their eleventh carries are respectively 3 and 6. A new full 32-coordinate control satisfies the other 32 equations modulo p^11 and has only row 28 nonzero (carry 6). Its digest is 2dc2febe8b768f37a6877cf1f36ccbb7ecb7b2cf93a334e00e490144f912ab86. The verifier checks the original 33-by-32 lifting problem directly, not just reductions.

Set BASE to the [pinned evaluator and arithmetic helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero), and run `PYTHONPATH="$BASE" python3 -B index1_eleventh.py "$BASE/frozen"`. Expected canonical ledger digest e0ac98a1e09ab5e68cdfac30eb49c9b57e95804188d951bc845d6eda8bdaf198.

The standalone positive-node and separately rerun negative-node Newton variants give the same ledger digest, full original control vectors, and counts. The digest here is for this published tuple serialization.
