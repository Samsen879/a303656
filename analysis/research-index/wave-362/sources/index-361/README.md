# A303656 independent theorem index Wave 361

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The #787 predecessor is `46ff0c1ca871f1d652c79de9f36b5b6d87517d27`, with root tree `92f54ccc97362f70d64b303a64213c380957e310` and Wave 360 subtree `e6af2d66884415a8298b19eb52bddac147a38bac`. All 109 predecessor blobs were matched. This package retains 79 of them. [Release source map](indices/release-readback.json)

| Draft and immutable head | Verified scope |
|---|---|
| #2846 `b3f7ccf5fca6895df07d2bb3183df78c7ce7f77b` | D=13 fixed-\(U\), \(j=10\), signed \((1,1)\) partial prefix and omission, independently refolded from seven raw ZIPs |
| #2847 `7893cf39dac3cbde85cb23e86c667b197360842e` | Effective combined unequal-shift pair ledger, including the exact smooth coefficient and availability correction |
| #2849 `b7c4b702b41d8009b86e79e3b7b7499167c34c28` | Conductor-averaged unequal-shift charge for the two original physical cuts at \(X=2^{2048}+3/4\) |

## Effective unequal-shift ledger

The exact odd-gap doubling and the signed norm-halving components carry both endpoints as real numbers, with the lower endpoint excluded. They preserve the original phase test after translation and splitting, and change neither the label count \(N\) nor the physical denominator \(W\). The original integer availability \(D_I(t)=(U-t+1)_+-(L-t+1)_+\) differs from the corresponding continuous length by \(\mathbf1_{L<t\le U}\), which is charged against \(F_{60}\). The regular graph completion retains the full \(Q=DA,2DA,4DA\) as appropriate and pays the factor \(\gcd(A,J/g)^{1/4}\). Wedge errors are charged for each nonempty prefix. The weighted totient error keeps divisors \(g>T\) because they contribute to the smooth coefficient, even though they yield no lattice pivot. The exceptional arithmetic \(A=1\) deletion and the actual boundary records are separate terms, each charged once. The inherited source copies for all four stages are byte-identical to their earlier audited proofs.

The smooth coefficient follows from the actual determinant level. The chart-to-vector Jacobians are four and one in \(E,O\), respectively, and the squared-radius Jacobians with the determinant and lower squared radius as variables are four and two. Each canonical angular wedge has length \(\pi/4\). The allowed lower squared radii have lengths \((T^2-2z)_+\) and \((T^2-2z)_+/2\), giving the same \(\pi^2(T^2-2z)_+/64\) in the two charts. In the pivot sector the determinant-coordinate Jacobian is \(a\). On a compact neighborhood of \(J>0\) the maximum-entry constraint keeps \(a\) bounded away from zero. Norm, wedge and tie equalities at that \(J\) are contained in zero sets of nonzero polynomials after clearing \(a^2\). Their measure is zero, so dominated convergence identifies the slab at the exact determinant \(J\). The local mass uses actual reduced determinant fibers at each prime dividing the fixed part, including the singular zero matrix. After summing the \(p^{-i}\) weights, every compatible nonzero actual matrix has weight one. Only the zero-matrix correction remains. The two compatible mod-4 norm shares each have eight of the sixteen choices for each fixed odd multiplier and odd class. Direct determinant enumeration checks 720 coefficient slots, including both inverse chart maps where present. The independent check also exercises actual availability and the two strict singular native pivots \((g,A,J,Q)=(1,20,5,400)\) and \((13,5,325,25)\).

The four chart contributions in the uniform envelope follow using \(K=\lceil T^{1/8}\rceil\), \(K+B_K\le330T^{1/8}\), \(G_K\le656/K\) and \(\tau(J)\le A_\epsilon T^{2/b}\) with \(b=\lceil4/\epsilon\rceil\). The four contributions in units of \(T^{15/8+2\epsilon}\) are \(660L_cR_\epsilon A_\epsilon^2,1312L_c A_\epsilon,140L_c A_\epsilon,32A_\epsilon\). Both \(T^2\le2Z\) and the cap of at most four charts hold across the exact reductions. Adding the actual-record boundary and exact availability terms proves the published explicit \(C_\epsilon Z^{15/16+\epsilon}\), for \(Z=1+(U-t)_++h\). This supplies an effective constant for the combined pair error. The coarse uniform upper allowance alone is too large to certify the frozen score at the illustration scale. [Pinned pair proof](sources/2847/PROOF.md) · [Independent exact checks](receipts/math.log)

## Finite conductor average

The improved completion sum uses \(\tau(Q)\le12\tau(A)\) since \(Q/A\mid60\), keeping the actual conductors in the other factors. Expand \((A,\delta)^{1/4}\le\sum_{d\mid A,\ d\mid\delta}d^{1/4}\), write \(A=dm\), and use submultiplicativity of \(\tau\) and \(\tau(m)^2\le d_4(m)\). The prime-power inequality for the latter reduces to \(e(e-1)\ge0\). The ordered four-factor count is at most \(V H_{\lfloor V\rfloor}^3\), by fixing three factors. Thus the completion term is controlled by \(\mathcal D(J)=\sum_{gd\mid J}\tau(d)^2/(gd)^{3/4}\), with local factor at most \((1+x)/(1-x)^4\) for \(x=p^{-3/4}\). There is no average across different label gaps. The two literal upper endpoints imply \(J\le2^{2048}\), so the product of the smallest 234 primes excludes a 234th prime divisor. An independent sieve and outward fourth-root product check give 233 allowed support positions, first excluded prime 1481, \(\mathcal D(J)<2^{39}\), and \(\sigma_{-1}(J)<16\), allowing all multiplicities. The native \(Q=25\) control has \(\tau(Q)=3>\tau(A)=2\) and retained multiplier gcd \(5\).

The independent arithmetic rebuilds all six allowances with the same fixed \(K=2^{77}\), separately on each cut. The modulus-60 refined chart or the at-most-four unrefined charts cost at most \(8\cdot16\cdot2880\) in total sector/class multiplicity. The monotone exponent sweep retains every label and uses both score orders. The two labels of shift 28 retain their distinct phase tags. Multiplying by the exact phase-weight mass and dividing by the original \(W N^2\) gives these directed upper allowances.

| Cut | Width \(W\) | Eligible labels \(N\) | Unequal-shift allowance |
|---|---:|---:|---:|
| Initial | \(2^{2048}\) | 1,141,715 | \(1.333108930\cdot10^{-14}\) |
| Dyadic | \(2^{2048}+1\) | 1,141,719 | \(5.261015298\cdot10^{-14}\) |

The separate signed-tail harmonic allowance still exceeds the square-drop margin on both cuts. These pair bounds do not certify a new finite support onset. The existing finite-onset frontier and historical \(s=65\) scope remain as recorded, with original priority chains #367, #356, #693 and #765–774. [Pinned conductor proof](sources/2849/PROOF.md) · [Dependency graph](index/followup-dependencies-361.json) · [Onset frontier](index/best-onsets.md)

## Original signed native prefix

All seven whole archive hashes, member checksums, signed clip seams and products by clip and by mask were verified against the original block-31 stock. The new [10088,11528) interval includes 40 byte-identical copies from the probe, counted once. The forecast rejected the first planned production continuation, then allowed the remaining clips after recalibration, with the exact probe and recovery costs. Both packed commitments passed and no extra batches were admitted. The native engines were not rerun.

| Fold | Clips | Terminal count | Covered gcd | Whole gcd | Exact missing ranges |
|---|---:|---:|---|---|---|
| Cumulative | 11528 | 2015842597 | 1 | null | [11528,16001) |
| Omit 10088 | 11527 | 2015668044 | 1 | null | [10088,10089), [11528,16001) |

The independent and published comparators reproduced both certificate byte strings. This keeps the original \(j=10\) target open at \((1,1)\) and \((1,17)\), with 67 excluded nonempty and five empty windows. [Native refold](receipts/native.log) · [Published comparator](receipts/native-reference.log) · [External receipt pins](indices/external-receipts.json)

## Cold replay

`python -IB verify_bundle.py` checks the package. To rerun all offline checks, point it to a directory containing the seven raw ZIPs by their exact names in the receipt map.

```sh
python -IB verify_bundle.py --run --archives /path/to/raw-zips --reference
```

[Full regression](receipts/full-regression.log)
