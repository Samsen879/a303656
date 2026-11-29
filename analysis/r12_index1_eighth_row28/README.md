# Index-1 eighth-layer count on the eleven specified parents

The eleven literal u+v=-1 parents of [#350](https://github.com/Samsen879/a303656/pull/350) each have exactly 31*11^22 genuine roots modulo 11^8. Their prior count is 31*11^19; precisely 1/121 of those seventh-layer roots extend. Original row 28 blocks every seventh-layer branch with reduced rank two. Scope: native index 1, twist 1, gauge x_2=1 and constants (1740,1722,1688,1362). Later lifts and all other parents are outside this result.

A 27-unit-row graph leaves five free coordinates and original rows 14,15,28,29,30,31. Along the physical parent line, displacements in u are of order p and in h of order p^2. The 168 weighted Newton nodes (weights 1,2,2,2,2,2, cutoff 7, all factorials units) recover the residual packet H=F_out/p^4 mod p^4, with coefficient divisibility certified by the nodes. In a fixed parent, P(h)=H(u,h). For a surviving rank-zero low point h0 with P(h0)=0 mod p^2 and DP(h0)=0 mod p, the next two layers use

    B(t)=P(h0+p*t)/p^2
        = P(h0)/p^2 + DP(h0)*t/p + P^(2)_(h0)(t) mod p^2.

The constant, linear and quadratic input precisions are p^4,p^3,p^2. Cubic coefficients in h vanish modulo p^2, so the translated quadratic term modulo p^2 is shared across h0. On an affine root class t=b+Dv of B mod p, the eighth gate is B(b+Dv)/p projected to the cokernel of its reduced Jacobian L. Every compatible v supplies p^(20-rank L) original roots, counting the free correction digit and all three remaining unconstrained free-coordinate digits.

In each parent, 2,420 rank-two cosets are uniformly excluded by the coefficientwise nonzero original row-28 carry. The row annihilates L, so a correction digit cannot remove it; each of the ten nonzero values occurs 242 times. The other cosets give 110 rank-one with 2*p^2 compatible v and eleven rank-zero with 11*p, producing 31*p^22. The original Jacobian rank stays 27 so each extending actual seventh-layer root has p^5 children. Full coordinate replay matches a previously positive seventh-layer control to the row-28 failure, and separately produces a genuine eighth-layer root and a same-parent negative control.

Set BASE to [the pinned original evaluator and helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero). Run `PYTHONPATH="$BASE" python3 -B index1_eighth.py "$BASE/frozen"`. Expected ledger digest: 4a3d32f4494ae0cae6c135c379f9979a9a1aab3c77fb589166d86da20eed9918.
