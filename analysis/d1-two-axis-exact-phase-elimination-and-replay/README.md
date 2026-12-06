# Eliminate both 3-phase loops in the original D=1 chart

**The original D=1 search can eliminate both powers of \(3\) as search dimensions.** Once the two \(3\)-free divisor parts are fixed, ordinary height and the two heads leave at most one candidate integer. I rebuilt all ten #2058 witnesses from their pinned receipts and used the reduction on an 800-pair divisor catalogue. All ten six-row witnesses reappeared. The catalogue contained no seventh, and the two low47 searches were not rerun. [Pinned #2058 receipts](https://github.com/Samsen879/a303656/blob/83bf0a5a88a1dc552b92d7536c526c4422039e70/analysis/analysis/d1_literal_ten_six_row_witnesses/ten-receipts.json)

### Exact phase elimination

Use the original constants \(B=3^{92378}\), \(C=3^{22610}\), \(A=(B-C)/2\), \(S=(B+C)/2\), and \(V=\lfloor\sqrt{2B^2+25}\rfloor\). Write the complementary factors as
\[
ab=A,\qquad de=S,\qquad 2U=a^2+b^2+d^2+e^2.
\]
Both \(A\) and \(S\) have \(3\)-valuation \(N=22610\). For fixed \(3\)-free parts \(c\mid A/3^N\) and \(f\mid S/3^N\), write \(a=c3^k,\ d=f3^\ell\).

- **Height gives at most two adjacent phases on each axis.** If \(P\) is the product on one axis and \(Q\) on the other, the first axis contributes at most \(2V-2Q\), since the other contributes at least \(2Q\). For both ordered pairs \((P,Q)\), the exact constants give \(2V-2Q<17P/4\). A factor \(u\) on that axis must therefore have \(P/4<u^2<4P\). The only possible phases are the ones immediately below and above \(\sqrt P\), with the endpoints of \([0,N]\) handled exactly.
- **The dyadic head selects at most one of the four pairs.** Here \(v_2(A)=4\) and \(S\equiv9\pmod{16}\). Original coordinate integrality requires \(a,b\) even. The split \((v_2(a),v_2(b))=(2,2)\) gives \(2U\equiv2\pmod{16}\), while the head requires \(2U\equiv54\pmod{128}\). The remaining splits are \((1,3)\) and \((3,1)\). Increasing the minus phase by one changes its contribution to \(2U\) by \(32\) or \(-32\bmod128\), respectively. Increasing the plus phase by one changes its contribution by \(64\bmod128\). Thus the four pairs give distinct residues modulo \(128\).
- **The ternary head requires exactly one boundary phase.** An axis contributes \(1\bmod3\) at phase \(0\) or \(N\) and \(0\bmod3\) in the interior. Therefore \(U\equiv2\pmod3\) holds exactly when one axis is at a boundary and the other is interior.

This removes both phase loops for arbitrary admissible \(3\)-free parts in the original-exponent chart. The remaining search is over divisor parts. Every selected phase pair still needs the two Gaussian identities, seven physical \(p^2\) rows, and 42 inert conditions checked on the resulting integer.

### Exact catalogue result

I took the ten minus parts and three plus parts from #2058, stripping powers of \(3\) and identifying each part with its reciprocal. Separately on each axis, I added the gcd and lcm of each pair of original representatives, then identified reciprocals again. This gives \(100\times8\) pairs. The second line below is disjoint from the first by construction.

| Catalogue | Part pairs | Height-feasible phase pairs | Both heads | Inert-passing | Best physical row count among inert-passing |
|---|---:|---:|---:|---:|---:|
| Original cross product | 30 | 33 | 30 | 20 | 6 |
| Added gcd/lcm pairs | 770 | 447 | 51 | 12 | 1 |

Every head-and-height candidate in the table was checked with both original Gaussian products, all seven prime-square rows, and all 42 inert conditions. The ten six-row integers were checked against their full-integer hashes, recorded residues, and heights. Nine miss \(5301533\), and one misses \(956353\). The absence of a seventh is scoped to this 800-pair catalogue.


### Reproduce

`python3 -I -B verify.py ten-receipts.json` independently reconstructs the pinned ten actual integers, computes each cyclotomic value with exact division, and tests all 800 explicit divisor-part pairs after the new phase elimination. The residue increments modulo 128 are +32 or -32 on the minus axis and 64 on the plus axis; together they select at most one of the at most four adjacent-phase pairs. A no-seventh result is restricted to this catalogue; no claim on all original divisors.
