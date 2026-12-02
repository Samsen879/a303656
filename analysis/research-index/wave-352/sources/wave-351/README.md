# A303656 independent theorem index, Wave 351

| Draft | Immutable head | Checked scope |
| --- | --- | --- |
| #2796 | `f45ca5acd5bd3ec276a54e52b1c3d2211480c2f7` | Finite Frobenius swap, pinned odd layer and 42 cold Lean declarations |
| #2797 | `f0c940c529166d2423a35159e66d8c49906afb24` | Exact compressed-root physical bands and uniform restricted rank-two bounds |
| #2798 | `05cf2474faef88fefd358a819270b27b7b23d96b` | Integer rank-one divisor, line and exact-cut chart, with 51 cold Lean declarations |
| #2799 | `a72653c2f996b7db8ff61b849a556d103fc5d0b7` | Independent offline fold of 1,056 pinned clip receipts for three original signed j10 windows |

The base is frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Wave 350's release-side #787 head is `d239be68bd380757e1b1af5999a56ffaf17ccbbd`, root tree `ac8c4af33db41c72b5c4562d68359d44d490be53`, and 61-path subtree `9e7bbc41ab736d3ffa8e239dc5f6008aef4a6e19`. Eleven predecessor files were read back by exact blob. The priority chains remain #367, #356, #693 and #765–774. Both explicit-onset frontier files are carried forward byte for byte. [Immutable source map](indices/immutable-pins.json) · [Dependency graph](index/followup-dependencies-351.json) · [Explicit-onset frontier](index/best-onsets.md)

## #2796. Finite Frobenius swap

In the diagonal parity chart, toggling the even entry \(b\) by 2 changes \(ad-bc\) by \(-2c=0\bmod4\). In the antidiagonal chart, toggling the even entry \(a\) changes the determinant by \(2d=0\bmod4\). For an even entry \(x\), its square changes by \(4\bmod8\), and the other three squares stay fixed. Each chart and each odd determinant modulo four has eight matrices because the three free entries each have two choices, and the odd pivot forces the fourth entry. The involution splits them into four each at Frobenius residues 2 and 6. Odd top-row scaling preserves every square modulo 8.

Entrywise CRT uses \(45x+16y\bmod60\), with \(x\bmod4,y\bmod15\). A change by 2 modulo 4 at fixed \(y\) therefore lifts to a change by 30 modulo 60. The determinant is pinned at both factors and hence modulo 60. The squared norm modulo 8 is well-defined on mod-60 residues because a change of 60 changes a square by \(120x+3600\), divisible by 8. At fixed mod-15 data, any odd-layer filter, including local top-row primitivity modulo 3 and 5, is untouched. The parity-outside matrix changes determinant from 1 to 3 under the diagonal toggle, and the top-row-zero-mod-3 example fails local primitivity. The labels \((1,2)\) and \((3,0)\) both give shift 28 and remain individually present at offsets 0 and 2. The residue involution does not assert an involution of physical lattice points in a bounded window.

The pinned Std-only Lean 4.28.0 binary passed all 42 declaration checks and the native controls. Independent enumeration covered all mod-4 matrices and five mod-15 lift fibers. The finite CRT and product-count modules match two #2789 files byte for byte. [Cold log](receipts/2796-lean.txt) · [Arithmetic controls](receipts/independent.txt) · [Reused module pins](indices/reused-2789.json)

## #2797. Exact translated bands and small pivots

Keep the original ordered labels and sort only the three distinct numerical shifts \(s<u<t\). The available squared base norm uses the integer bounds \(\max(0,\lfloor L\rfloor-t+1)\) and \(\lfloor U\rfloor-t\). For \(D_1=gw\) with primitive \(w\), an integral companion \(q\) of determinant one gives \(D_2=aw+bq\). Write \(A=\|w\|^2\), \(C=w\cdot q\), and \(u_0=V\cdot w\). The active polynomial modulo \(m=|b|\) is \(Aa^2+2u_0a-h_2\). The second test uses the full polynomial with the \(2bCa+b^2\|q\|^2\) terms modulo \(2m\); it makes \(V\cdot q\) integral. Unimodularity then recovers \(V\) before the literal wedges and cut.

The difference disk uses \(Aa+bC\). The base cut uses \(Aa+bC+u_0\), since
\[
2b\,\det(w,V)=Ah_2+u_0^2-b^2-(Aa+bC+u_0)^2.
\]
Integral determinant bands project to at most four intervals by taking signed integer square roots. Their two centers coincide only when \(u_0=0\). With \(Q=\sqrt{(AK_+-u_0^2)_+}\) the upper cut bounds the total real interval length by \(O(\sqrt{|b|Q}/A)\), at most \(O(\sqrt{|b|T/\|w\|^3})\), including a zero-length interval charged by the counting constant. The root filter compresses content and ramified fibers before CRT. A prime dividing the primitive leading coefficient gives either a simple linear root or no root. At odd leading-unit primes one completes the square, and the dyadic branch with even linear coefficient completes using the half coefficient. The final parity test remains necessary.

Independently, for \(d=\gcd(c_0,m)\) where \(c_0\) is content, the root count is at most \(m^\epsilon d\sqrt{\gcd(m/d,\mathfrak D_0)}\) up to a fixed \(\epsilon\)-constant. The primitive discriminant \(\mathfrak D_0>0\) since \(h_2>0\). Summing \(m=dn\) and bounding each \(\sqrt{\gcd(n,\mathfrak D_0)}\) by the sum of \(\sqrt v\) over its divisors gives \(B^{1+\epsilon}\tau(c_0)\sum_{v\mid\mathfrak D_0}v^{-1/2}\) for \(m\le2B\). The two divisor factors fit \(T^\epsilon\) on the geometric range \(c_0\ll T^2,\ \mathfrak D_0\ll T^4\). Each translated interval costs at most its complete-period root count times \(1+\mathcal L/m\). Thus a fixed \(w,g\) costs \(O_\epsilon(T^\epsilon(B+\sqrt{BT/\|w\|^3}))\) in a dyadic determinant band. Summing \(O(R^2)\) primitive directions and divisor choices produces \(O_\epsilon(T^\epsilon(R^2B+\sqrt{RBT}))\). The \(T^{7/4+\epsilon}\) sector follows at \(\|w\|\le T^{1/2}, |b|\le T^{3/4}\). For \(\|w\|\le T^{1/3-\delta}\) the geometric constraint \(B\ll TR\) gives \(T^{2-3\delta+\epsilon}\), \(0<\delta<1/3\). This argument uses no equidistribution of translated roots. The generic large-pivot discrepancy and a full aggregate third moment remain open.

The pinned replay passed. Additional direct arithmetic covered 70,980 small polynomial/modulus cases and reproduced the native 3,936 band integers, 104 modular candidates and three triples. At \(b=-79\), the complete residues 31 and 48 have zero intersecting points in the two actual bands. [Proof](sources/2797/PROOF.md) · [Pinned output](sources/2797/ROOT_REPLAY.txt) · [Additional controls](independent.py)

## #2798. Integer divisor and line chart

For a supplied primitive \(w\) with Bézout vector \(u\cdot w=1\), the columns \(u,Jw\) have determinant one. This gives the exact affine parametrization \(V=q u+zJw\) at fixed \(q=V\cdot w\), with \(z=\det(u,V)\). Each \(D_i=m_iw\) forces \(h_i=m_i(2q+m_iA)\). Eliminating \(q\) gives the cross-multiplied relation \(m_1h_2-m_2h_1=m_1m_2(m_2-m_1)A\). With nonzero distinct multipliers this identifies \(A,q\) uniquely. The identity \(A\|V\|^2=q^2+\det(w,V)^2\), combined with the three pairs of linear wedge inequalities, gives the exact norm and canonical cut for the encoder and decoder. The Lean cut uses a positive common denominator and preserves both physical endpoints.

The \(2,8,10\) ray recovers \(z=3\) at \(n=28\) and the diagonal zero atom at \(n=10\) obeys the right-closed cut. The separate \(8,26,28\) determinant-two atom remains outside the rank-one parametrization and is retained for both labels of 28. Lean passed 51 declaration checks. Independent exact arithmetic covered 9,000 signed parameter controls. This formalizes the integer kernel of #2794, with the analytic growth estimate remaining in that antecedent. [Proof scope](sources/2798/README.md) · [Cold log](receipts/2798-lean.txt)

## #2799. Three original signed j10 windows

The raw archive `D13_fixed_U_qp3_j10_light_three_raw.zip` has SHA-256 `07b91c2cbefa8d90756b886a1fb039f7ed1630a5c2331f3e9580949f59d003df`. All 1,056 individual SHA-256 pins are kept in the compact delta. The independent fold binds every receipt to its worker, fixed plan and ranked window. It reconstructs clip adjacency and both closed native endpoints on step \(32\cdot3^{21}\), tests the signed physical residues, verifies both stream and atom commitments, and recomputes clip products, per-mask products, visits and whole gcds. The six stock blocks satisfy exact primewise order tests, and the selected graph-hitting stock cover is checked for each window. The necessity of the pinned allocation graph and the terminal stream contents come from the native enumeration and its inherited controls.

| Original window | Clips | Terminal addresses | Whole gcd |
| --- | ---: | ---: | ---: |
| \((769,1)\) | 266 | 50,932,050 | 1 |
| \((97,1)\) | 395 | 75,719,301 | 1 |
| \((97,17)\) | 395 | 75,722,144 | 1 |

The final result reproduced SHA-256 `f1439d42b76c82c2f22eb404f3cff4f531cca31e4510add277bfa2ffa21aea7d` and the compact result matched byte for byte. The first checkpoint independently refolded at 266/350/0 clips, with one exclusion and two null gcds. Omitting interior clip 200 of \((97,17)\) leaves that window open at 394/395 clips and exactly two complete exclusions. The preceding 61 nonempty exclusions comprise the original complete control, eight #2787 windows and 52 #2795 windows. The new total in the 74-window ledger is **64 nonempty excluded, five rank-empty and five nonempty open**. The five open keys are \((1,1),(1,17),(17,1),(17,17),(193,1)\), with 37,999 declared clips. The Wave 351 replay uses the external raw receipts and does not launch the native engines. [Independent fold and omission](independent_native.py) · [Fold receipt](receipts/2799-independent.txt) · [Raw receipt pins](indices/native-receipts.json)

## Offline verification

```sh
python3 -IB verify_bundle.py --run
python3 -IB verify_bundle.py --run --lean /path/to/lean-4.28.0/bin/lean --raw-archive /path/to/D13_fixed_U_qp3_j10_light_three_raw.zip
```

The Git bundle has the existing Wave 350 local seal as parent. The ZIP provides the same files and requires the external archive only for the optional receipt replay. GitHub was read only.
