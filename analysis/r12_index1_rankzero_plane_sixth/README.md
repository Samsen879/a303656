# Exact fifth- and sixth-layer counts on the native index-1 rank-zero plane

Fix p=11, catalog index 1, twist 1, constants (1740,1722,1688,1362), and original gauge x_2=1. The replay derives all 121 distinct literal mod-121 parents in the rank-zero fourth-layer stratum. They are X_*+p*(uD+vE) modulo p^2, with all 32 coordinates of X_*,D,E printed and checked. The counts below are for the original 33 equations in those specific parents.

| u+v modulo 11 | Parents | N4 per parent | N5 per parent | N6 per parent |
|---|---:|---:|---:|---:|
| neither 1 nor -1 | 99 | p^10 | 0 | 0 |
| 1 | 11 | p^10 | p^13 | 0 |
| -1 | 11 | p^10 | p^14 | 31*p^16 |

The eleven positive sixth-layer parents have 1,424,441,625,770,736,991 roots each. This does not settle their seventh-layer lifts, other index-1 strata, or the original representation conjecture.

## Reusable coefficient and counting contracts

A unit minor eliminates 27 original equations and leaves free coordinates 27 to 31 and original rows 14,15,28,29,30,31. Integral implicit Taylor coefficients justify the first residual packet, on an affine mod-p displacement a: F_out/p^2 mod p^2 is total degree at most three. Its mod-p Jacobian has an explicitly reconstructed three-dimensional rank-zero locus. The original row-15 next carry on that locus is 9*(w2-3*w0-6)^2, and all fourth-layer carries vanish coefficientwise along its zero plane. This derives the full plane, rather than selecting examples.

Using u and v along that plane with physical steps p, and five inner variables h with physical steps p^2, the packet H=F_out/p^4 mod p^2 has weighted degree at most five under weights (1,1,2,2,2,2,2). The 116 weighted lower-set Newton nodes recover every coefficient since all factorials are units. The fifth-layer obstruction in original row 28 is 8*(u+v-1)*(u+v+1)^3 modulo p, independently of h.

On either surviving line, let P(h)=H(u,v,h) and Q=P mod p. For a coefficientwise translation subspace W of Q, each old coordinate root b on a complement gives all roots b+Ww and a fixed Jacobian J there. A next free digit exists exactly when the projection of P(b+Ww)/p to the cokernel of J vanishes. The carry uses the full packet modulo p^2. Each compatible w gives p^(15-rank J) sixth-layer roots: p^(5-rank J) second-digit choices and p^10 choices of the remaining top digits. On the positive line ten quotient roots have rank one and 2*p^2 compatible w each, and one rank-zero quotient root has p^2. The negative line has eleven rank-one quotient roots, all inconsistent. Uniqueness of the unit graph transfers every count to original coordinates.

Original controls include an actual sixth-layer root and a genuine fifth-layer nonlift in the same literal parent with the same first free digit. The negative case on the other line is also verified against the full 33-by-32 original Jacobian, not only the reduced carry.

## Replay

Set BASE to the [pinned evaluator and helper directory](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero); run `PYTHONPATH="$BASE" python3 -B index1_plane.py "$BASE/frozen"`. The ledger digest is af4fe3485a1ea263e33c8818a2deb4417bbcc8bb388184c9193c9161aa895be6.
