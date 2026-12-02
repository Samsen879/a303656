# A303656 independent theorem index · Wave 356

| Draft | Exact head | Verified scope |
|---|---|---|
| [#2815](https://github.com/Samsen879/a303656/tree/fd0bedb2e8dfe57ce417e25f5efc826107828c30/analysis/d13-j10-s17-sign17-native-full-fold) | `fd0bedb2e8dfe57ce417e25f5efc826107828c30` | Complete original fixed-\(U\) \(D=13\), \(j=10\), sign \((17,17)\), all 2,469 supplied boxes |
| [#2823](https://github.com/Samsen879/a303656/tree/2161dcbad5a08ce75e5f128acad74cd4e82ddb73/analysis/d13-j10-s1-sign1-interval-960-3840) | `2161dcbad5a08ce75e5f128acad74cd4e82ddb73` | Exactly two additional \((1,1)\) intervals, cumulated with the separately pinned #2818 predecessor |
| [#2822](https://github.com/Samsen879/a303656/tree/13b7e13b6e5862aaf0574a14b8511e16f7ca0b64/analysis/phase-ray-optimizer-mod60-8) | `13b7e13b6e5862aaf0574a14b8511e16f7ca0b64` | Signed fixed-ray phase transfer in \(8\bmod60\) on both original asymptotic windows |

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. All 98 blobs in the Wave 355 subtree `97e47ac70371af9ae59f5d73a0f40d537d7baa48` match the local cold-sealed directory and the published [#787 predecessor](https://github.com/Samsen879/a303656/tree/4db6ae56e7966cce251fcc915b61c72113c01f6e/analysis/research-index/wave-355), root tree `12e70d0985b2bb89dba34e6f8e0ef7c46765524e`. The local parent seal is `a5b6928fdb73b3861cc2e0bada9c3eecba5c40fb`. [Release readback](indices/release-readback.json) · [Immutable source files](indices/immutable-pins.json)

## #2815 · Complete native sign \((17,17)\)

The two intervals \([0,1232)\) and \([1232,2469)\) give 236,193,071 and 236,981,320 terminal addresses, respectively. The total is 473,174,391 with exact whole gcd 1. The exact original domain has 517,429,804,303,190 native positions. Its quotient denominator is \(17F=751523345253473997563299418129\). The original affine step is \(32\cdot3^{21}\). The independent verifier checked both outer endpoints, each seam in the index and in \(u,e\), all three mask counts, visit counts, and the two independent folds of the atom products modulo the 3,635-bit block 31. It checked the four packed commitments at 0, 1231, 1232 and 2468 and eleven prior same-sign #2808 commitments. The replay separately binds the previous #2811 result on sign \((17,1)\).

The literal 27 support rules yield the published edges for this sign, each meeting block 31, with a singleton edge forcing it. The order powers and gcds at proper divisor exponents validate the primitive order at every prime in each stock block. Thus a remaining candidate within this prescribed domain would contribute a nonunit. The independent refold and the published comparators reproduce the whole result and compact receipt byte for byte.

Withholding only clip 1232 leaves exactly \([1232,1233)\) missing, 2,468 verified clips, 472,982,868 terminal addresses, and null whole gcd. Both omission outputs match byte for byte. The supplied raw archives contain commitments and numerical atoms, and this audit did not regenerate their native terminal streams. [Full result](sources/2815/compact.json) · [Omission result](sources/2815/evidence/omission1232/compact.json) · [Native replay log](receipts/native.log)

## #2823 · Positive-sign continuation

The two new disjoint intervals \([960,2400)\) and \([2400,3840)\) contain 251,807,226 and 251,804,904 terminal addresses. Their 2,880 boxes stay under the continuation plan. The separate #2818 [predecessor](https://github.com/Samsen879/a303656/tree/72d86ba7a9e5b68ce8d7a8b4b3c1d122bc046cf6/analysis/d13-j10-s1-sign1-first-960-interval) contributes all 960 original boxes and 167,871,523 addresses under its own plan. Exact affine seam checks include 959–960 and 2399–2400, with the original ranges, original quotient denominator \(F=44207255603145529268429377537\), and all covered and physical whole-window endpoints preserved. The four packed commitments in the continuation are 960, 2399, 2400 and 3839. Independent reconstruction gives the original support edges \(\{30,31\},\{31,33\}\), both covered by block 31.

The combined \([0,3840)\) range has 671,483,653 terminal addresses and covered-product gcd 1. The full rank contains 16,001 clips and the whole gcd is null, with exactly \([3840,16001)\) missing. Withholding clip 2400 makes \([2400,2401)\) additionally missing and preserves the null whole gcd. The independent and supplied offline folds match both range certificates byte for byte. The original ledger therefore still has **67 nonempty exclusions, five rank-empty and two nonempty open**. The open keys are \((1,1)\) and \((1,17)\). [Continuation certificate](sources/2823/range_certificate.json) · [Omission certificate](sources/2823/evidence/omission2400.json) · [External archive hashes and 6,309 entry pins](indices/external-receipts.json)

## #2822 · Signed phase transfer in \(8\bmod60\)

The analytic input is the previously audited uniform mod-60 pair formula and positive order envelope. The transfer retains the joint law of both exponent phases and the shift residue. For each fixed modulus this law is reconstructed from the actual eventual cycles. On the two physical windows the label rectangle differs from the true eligible set by \(O(\log U)\), and \(W=U-L\) uses the integer boundaries. The exact availability for the larger shift \(q\) is \((U-q+1)_+-(L-q+1)_+\), preserving its zero-norm atom in the finite count. The aggregate replacement by \(W\) costs \(O((1+\log\log U)/\log U)\) after normalization. The equal-shift contribution is \(o(1)\) under the pinned repeat bound, with separate labels at shift 28 retained. Uniform collision bounds give the \(O(\eta)\) medium-divisor error and the divisor bound controls divisors above \(U^\eta\) for nonzero gaps. The same argument takes absolute values for a bounded signed contraction.

The directed tail uses the actual inequalities \(P_r(z,x)\le1/(2\ell_r)\) and \(\sum_xP_r(z,x)\le1/\ell_r\), where \(\ell_r\) is the base-3 unit period. For fixed column \(y\), two entries at the per-tag cap maximize a possible negative loss under the mass budget. The two largest positive losses give a bound before summing over \(z,y\). The mass of \(y\) is \(1/8\). We checked the four directed envelope ceilings with the archived recurrence, including exact prefix subtraction and the high-order addition.

The independent replay constructs all phase fibres by attaching the genuine exponent indices through modulus \(\operatorname{lcm}(r,120)\) for the prefix \(r\le4096\). It uses the local norm counts to construct the kernels. Its optimizer builds the upper affine hull of pairwise loss sums and tests the interval boundaries and stationary points over the exact final quadratic pieces. This independently recovers the maximizer on the specified ray, with step in \([0.347023908352,0.347023908353]\). The centered contrast has positive directed mixed moment and variance \(1208/3675\). With the original limiting mass \(m\), the weights \(1-tg\) preserve \(m\) and have the same support. Their directed second-moment drop is at least \(0.000030398046001\). The class support contribution bound increases by **0.000188469558824** on the full-window denominator, giving a within-class lower bound of **86.12627920%** for this route, from its own coarse **84.99546185%**. The centered lower-third surplus is at least \(0.000004076113449\), including for the distinct-shift contribution under the pinned negligible repeats. These limits give no finite onset, third main term, or global best claim.

At \(X=301/4\), the exact two integer denominators are both 75. Independent wedge enumeration gives 12 and 18 eligible original labels for the two upper cuts, and class points 8, 68 and 128 with respective total counts \(3,7,7\). The finite fixtures preserve the zero block and weighted contraction while the first-moment centering is an asymptotic identity. The separate mod-25 split-prime check gives joint collision \(1/320\) at the actual two tags \((8,28)\), compared with the factored \(1/1280\); the physical kernel is positive. [Pinned proof](sources/2822/PROOF.md) · [Independent replay](receipts/phase.log) · [Order-envelope replay](receipts/order-reference.log)

## Historical scope and portable replay

The priority chains **#367, #356, #693 and #765–#774** and the prior historic whole-window \(s=65\) certificate are preserved. Best-onset index files are byte-identical to Wave 355. The three external ZIPs supply the native data; the portable delta carries their exact per-file receipt pins rather than duplicating their full contents.

```sh
python3 -IB verify_bundle.py --run
python3 -IB verify_bundle.py --run --archives /path/to/raw-zips --reference
```

The second command reproduces the complete regression with the independent and supplied offline comparators. These replays require no native engine or network.

