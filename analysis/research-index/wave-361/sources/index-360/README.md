# A303656 independent theorem index Wave 360

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The #787 release predecessor is `461f73518176c02d3f0c8146d484b5538f284db6`, with root tree `64f18b48fb27d04026b504ae3ba1b15b9262e384` and Wave 359 subtree `af865d0d021856c47053461bbeadbe5cec3ae4b6`. All 81 predecessor blobs were matched. This delta retains 51 of them. [Release source map](indices/release-readback.json)

| Draft and immutable head | Verified scope |
|---|---|
| #2839 `bdddd7521b0e824b849e8027a92d9bc5be287bc3` | Uniform effective totient progression and weighted Abel error with the native nonunit pins and exact endpoints |
| #2841 `c8b6c985ea87c28908af6020c6e45ed57683cbc3` | D=13 fixed-\(U\), \(j=10\), signed \((1,1)\) partial prefix and omission, independently refolded from six ZIPs |
| #2843 `7dcdddb0dfc92d02541efbcdbdd3898f1b4a2a8d` | All ties and strict \(A=1\) rows in the canonical even-gap chart, with absolute bounds through each signed reduction |

## Effective totient progression

Prime powers give \(\varphi(Fn)=\varphi(F)n\sum_{d\mid n,\,(d,F)=1}\mu(d)/d\). On writing \(n=dk\), only \((d,M)\mid a\) is allowed and the surviving progression has modulus \(M/(d,M)\). The weighted count of positive \(k\le Y\) in one class differs from \(Y^2/(2q)\) by at most \(2Y\), using the unweighted floor-count error at most one and partial summation. The finite Möbius errors sum to \(2\varphi(F)ZH_{\lfloor Z\rfloor}\). For \(Z\ge1\) the reciprocal-square tail is at most \(1/\lfloor Z\rfloor\le2/Z\). Including the factor \(Z^2/2\) costs at most \(\varphi(F)Z\). The \(0\le Z<1\) case follows from the empty discrete sum. This proves the explicit prefix bound
\[
 B_F(Z)=\varphi(F)Z(2H_{\lfloor Z\rfloor}+1).
\]
Factoring the absolutely convergent main coefficient gives \(1-\mathbf1_{p\mid a}/p\) at each \(p\mid M,\ p\nmid F\), even when the class is nonunit. A pin \(gn\equiv b\bmod M\) either has no solutions or reduces modulo \(M/(g,M)\), and the remaining pins are joined by generalized CRT. In the native \(g=5,A=16\) control, \(5A\equiv20\bmod60\) reduces to \(A\equiv4\bmod12\); joining \(A\equiv1\bmod15\) recovers \(A\equiv16\bmod60\). Keeping modulus \(60\) after division would discard the atom. The actual odd weight at \(A=20\) is \(\varphi(40)=16\). Its density multiplier of \(1/\zeta(2)\) is \(1/48\); the unit substitution changes it to \(5/192\).

The original chart weights are \(\varphi(A)\) and \(\varphi(2A)\). For the latter, \(2\mid F\) removes the \(2\)-factor from the Euler distinction by residue. Replacing modulus 15 by 60 quarters each of the four lift coefficients. The original rectangle factor quarters them again. The all-class error remains absolute. For the weighted bound, partial summation against right or left prefix limits costs at most \(B_F(u)\) times the sum of the two endpoint absolute values and the pointwise variation. Partitioning at the integer atoms preserves their exact values and the continuous integral converges by bounded variation. On a prefix from zero the left endpoint term vanishes. This gives the per-class coefficients \(12P_g B_F(T/g)\) and \(20P_g B_F(T/g)\) from the area and variation bounds. The arithmetic \(A=1\) term is subtracted once with exact eligibility. Signed norm reductions and weighted scores keep their actual physical \(W=U-L\) and the original label count. Independent controls compare 273 exact prefixes against direct gcd counts, use a directed harmonic enclosure for \(1/\zeta(2)\), and check four authentic pivot charts, all 60 lifts and an isolated spike for all endpoint flags. [Totient proof](sources/2839/PROOF.md) · [Independent mathematics](receipts/math.log)

## Ties and strict \(A=1\) rows

For nonnegative sorted original vectors \(u,v\), the maximal entry in chart \(E\) has magnitude \((u_2+v_2)/2\). Equality with the other sum coordinate forces both vectors diagonal. Equality with the same-coordinate difference forces \(v=0\). In chart \(O\) the maximum is \((u_1+u_2+v_1+v_2)/2\); only \(v=0\) permits equality with another entry, since equality with the difference-of-coordinates sum would force both first coordinates to vanish, contrary to odd difference parity. Thus all ties come from the zero-vector atom, or from two positive diagonals in \(E\). After rotation to the positive strict maximum \(a'\), reduced \(A=1\) is equivalent to a zero top-row companion \(b'\), since \(|b'|<a'\). This is exactly the positive axis pair in \(E\) and the positive diagonal pair in \(O\).

The \(v=0\) atom scan is included only at the eligible \(n=t\). Positive diagonal rows follow from the equal-parity factors \(p<q\) of \(H=h/2\), even for an \(E\) tie and odd for an \(O\) exception. Strict positive axis rows in \(E\) follow from the even factors of \(h\). Hence the actual count per cut is at most \(1+3\sqrt h\), with a tighter factor-pair count in the proof. The \(n-t\) divisible part maps through the canonical sum-of-squares halving bijection, including zero. A further doubled odd gap has necessarily even norms. At most two signed components have effective gap at most \(h\), so their absolute omission charge is at most \(2+6\sqrt h\). Each transformed cut is the original pair of endpoints under its exact affine map, with \(L<n\le U\) and the same score denominator. At \(A=1\), \(B,c\bmod15\) determine \(d\) and yield at most 225 classes, with at most four mod-4 lifts whose density is quartered. Thus the separate arithmetic maximum is \(32T\tau(J)\) per chart, payable once if accounted for in the totient deletion. The independent check reconstructs six native boundary atoms, compares 256 signed reductions to a direct canonical count, and keeps both separately tagged labels of 28, which produce four boundary records when paired with 128 at \(n=128\). [Boundary proof](sources/2843/PROOF.md) · [Independent mathematics](receipts/math.log)

The effective rectangle, covering, totient and boundary estimates are separate constituents. This wave does not certify a combined pair-error constant or a new finite onset.

## Original signed native prefix

The six raw ZIPs and their complete member hashes were checked. The independent fold verifies all original clip adjacencies and products by clip and by mask against the actual 3,635-bit block-31 stock. The new ranges are \([8472,9912)\) and \([9912,10088)\). Both 40-clip forecasts, all four new packed endpoints, and the 22 additional batches were checked. The original native engines were not rerun.

| Fold | Clips | Terminal count | Covered gcd | Whole gcd | Exact missing ranges |
|---|---:|---:|---:|---|---|
| Cumulative | 10088 | 1764035627 | 1 | null | \([10088,16001)\) |
| Omit 8472 | 10087 | 1763860420 | 1 | null | \([8472,8473)\), \([10088,16001)\) |

The reconstructed certificate bytes and the published comparator agree in both cases. The historical \(j=10\) ledger retains 67 nonempty exclusions, five empty windows and two nonempty signs still open, \((1,1)\) and \((1,17)\). [Native refold](receipts/native.log) · [Published comparator](receipts/native-reference.log) · [10,088 receipt pins](indices/external-receipts.json)

The dependency graph retains original priority chains #367, #356, #693, #765–774, the historical \(s=65\) scope and both original moment columns of the audited finite-onset frontier. [Dependency graph](index/followup-dependencies-360.json) · [Certificate map](index/certificates.json) · [Onset frontier](index/best-onsets.md)

## Cold replay

`python -IB verify_bundle.py` verifies the exact package. For the full offline regression, supply a directory containing the six external raw ZIPs.

```sh
python -IB verify_bundle.py --run --archives /path/to/raw-zips --reference
```

[Full regression](receipts/full-regression.log)
