# Complete index 14 census through modulus 11^13

For catalog index 14 of the frozen original equations, labels (1740,1722,1688,1362), twist one and gauge x_0=1, all eleven mod-121 parents are counted. Put p=11 and C=21(p^35+p^37). Each parent has C roots at p^13 except j=2, which has C+p^31. The total is **79198287717158088250345610728452496802693**. This accounts for 14,641 low keys including zeros. The exact original-coordinate ledger hashes to `6ad06f7f73926444d48bef4dac5d1d23906074cbb18d5cc9ee08dd032024fa08`. Counts refer to mod p^13 only. Higher counts in one named j9 chart, such as [#845](https://github.com/Samsen879/a303656/pull/845), do not describe this whole family.

The already-known twelfth-layer discrepancy is at j=9, with N12=(322202−1)p^30. It does not persist at p^13. The unique extra p^31 mass at p^13 is at j=2 on the line v=(i,4−i,8−4i,2−3i,5) mod 11. There are eleven such keys with p^30 new roots each. Distinct mod-121 parents use the actual original 32 coordinates, not just the projected keys.

## Final-gate quotient

After solving the affine equations in the left nullspace of the nonlinear coefficient span, let P:F_p^d→F_p^m be the remaining map on that affine chart, deg P<p. Define L={ell:D_ell P_{≥2}=0}; on this field polynomial domain, P(x+ell)=P(x)+DP(0)ell. Quotient by the image DP(0)L of rank ρ. On a complement to L the resulting projected polynomial has a full translation kernel of codimension e. Thus the weighted count contributed by the reduced roots is p^{d−ρ−e} each, further multiplied by the native free-tail weight. Checking actual affine sections, all coefficient rows and deg P<p matters; counting translations of values without these checks does not give the same certificate.

## Replay

Run `python -I -S verify_ledger.py` for the light pinned-ledger check. The release-side census independently ran all 121 (j, fixed v_4 digit) shards as two disjoint batches; each parent digest matched. `index14_full_pinned.py` replays the counts and includes actual original-equation controls. Use six lower source pins from [#749's dependency chain](https://github.com/Samsen879/a303656/blob/b71615711242782f4b987dc31dbf36b6bd45b9be/analysis/r12-native-index12-14-twelfth-lifts/README.md), [exact thirteenth.py](https://github.com/Samsen879/a303656/blob/aca1af9dfa9ed6cf0d67c7cd0e3e21c5bafd5aea/analysis/r12-native-index12-thirteenth-lifts/thirteenth.py), and [the base205 directory](https://github.com/Samsen879/a303656/tree/532e78ebfe69eb8cc8380ba815dd1624a3e21106/analysis/r10_three_native_fifth_lift_censuses). The code checks exact input SHA-256 values at every layer. Example:

```
python -B index14_full_pinned.py thirteenth.py twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py tenth.py eleventh.py 8 all base205
```

`known` and `seven` replay the two smaller batches separately. Full replay is substantially slower than the included ledger check. Neither an unrestricted gauge result nor an infinite lift is asserted.
