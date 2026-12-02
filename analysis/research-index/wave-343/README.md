# A303656 independent theorem-index audit, Wave 343

| Exact draft head | Verified result | Scope |
| --- | --- | --- |
| [#2757](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10) | All 74 native signed fixed-\(U\), low-\(s\) qp3 windows of phase \(j=12\) close. | Full published regeneration at root. Independent input-only rebuild, all window stock gcds, both saved-ledger folds and all three published hashes verified here. 759 intervals remain in the inherited ledger. |
| [#2763](https://github.com/Samsen879/a303656/tree/0460d18d1fe42ee99dad85ae5a0d3dd6fc7def33) | A mod-3 short-gap correlation theorem for ordinary canonical two-square counts, with main coefficients \(\sigma_{-1}(H)/24,\sigma_{-1}(H)/96,\sigma_{-1}(H)/96\). | \(h=2H\), \(H\) odd, \(3\nmid H\), \(H\le(1+Y)^{1/8}\). Individual gaps and residues only. |
| [#2762](https://github.com/Samsen879/a303656/tree/98468a39417ce5e425355901d6eed5cbae6e2c76) | Lean 4.28.0 kernel checks the exact labelled halving bijection, zero norm, and rational floor endpoints. | 36 axiom reports and exact finite controls. The analytic even/odd moment budget is a separate antecedent. |

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. At #787 head `70ac3b598a5cbec222c9c90367d00ccbf5f326aa` the published Wave 342 README and manifest Git blobs match the prior local seal `495fc6ed334c13067d985131279bd474d21f1b24`. The maintainer separately verified the published root tree `e80ee7e2bea427a9b737fe6c2a8fb528c04007a9` and Wave 342 subtree `e41377311689592d6677d1bacbf0e23d85abc996`. The Wave 342 manifest blob is `cd2dd576dfc1ef809d9ff5eebe8e0b2e8bee3dbf`. Priority chains #367, #356, #693 and #765–774 remain explicit, and the explicit-onset table is byte-identical.

## #2757 · Native j12 closure and portable verification

The original positive-\(R\), negative-\(L\), high-\(t\) frame keeps the same fixed \(U\), receiver 1694572635 and blocks 34 and 36 outside \(k\). For \(F=qp_3\), \(E=Fs\), \(e=Eu\), the exact physical interval is \([\lceil E_L/E\rceil,\lfloor E_U/E\rfloor]\). An actual divisor must satisfy \(e\mid N\) and both original signed square conditions. The known residual prime lower bound \(B=296728550909\), \(E<E_L\) and \(FB^3>E_U\) require one or two residual prime factors, counted with multiplicity. The original 27 allocation rules and the six-rule shared-mask projection agree on the native prefix classes. The pinned plan is byte-identical to #2753's mask-plan input. It has 37 admissible stock multipliers and both signs, stride \(32\cdot3^{25}\) and aligned prefix step 323323. For all 74 keys I independently recomputed the closed height endpoints and both immediately adjacent excluded addresses.

The packed engine intersects the eight indexed square gates in 256-bit words. Its final bitmask is clipped to the inclusive endpoint. The four-prime wheel engine uses physical residues modulo \(61\cdot79\cdot89\cdot47=20157877\), 50,688 permitted wheel positions, and direct checks of the other four gates. The wheel inverse is modulo that small wheel, never the composite residual stock. Both full engines compare the actual terminal index-and-mask byte arrays, not just hashes, and exact individual mask product residues. The independent fold uses the matching block atom table and separately multiplies each window's products modulo the literal \(R_1\). If any screened \(u>1\) divided \(R_1\), that product's gcd would be nonunit.

| Quantity | Exact result |
| --- | ---: |
| Signed windows and unit window gcds | 74 / 74 |
| Inherited empty windows rechecked | 5 |
| Closed paired blocks | 555 |
| 7/11/13-prefix visits | 1,949,283,157,326 |
| Four-prime wheel visits | 4,901,575,099 |
| Packed words | 7,615,299,744 |
| Terminal addresses | 87,012,084 |
| Nonunit block and window gcds | 0 / 0 |

I rebuilt the three C++17 programs for the input-only mode. The replay reconstructed all 74 windows, rechecked the actual anchors 1694572635 and 337744603, the three bounded prefix controls, the signed nonunit control, and a whole short window \((s,\mathrm{sign})=(1326817,1)\) with 22 terminal addresses. The nonunit control is a real \(e\mid N\) with gcd \(55432752090077377\) against the stock divided by \(q\), but both signed radicands are nonsquares. This is distinct from the 74 unit products in the j12 windows.

The maintainer regenerated the full 74-window run from the exact public source package, in 666.14 seconds. I checked all three saved file hashes and ran the pinned streaming fold and an independent product fold on those saved bytes. Both give every block product and 74 unit complete-window products. The ZIP includes a compressed copy of the exact detailed receipt, whose 74 products and per-window committed digests can be checked with Python alone. The two large ledgers can be regenerated with the optional standalone flag. This clean verification did not repeat the full terminal scan.

| Original uncompressed output | SHA-256 |
| --- | --- |
| `full_receipt.json` | `7e206db9ba56be0a39d48b790f527f89d8daab6b6fadd5128551d707e14efdcf` |
| `dual_blocks.jsonl` | `4e2aa58362dff81e18f091462888a2b2473c6f0e198dd2e07fce7c6f7fd299a3` |
| `complete_windows.jsonl` | `bb8733f67f1b8c156eaf4434a0f25603fee870b2f4599bf99bdeb4fcab1f3de3` |

The inherited #2751 ledger had 828 remaining intervals. The 69 newly closed j12 intervals reduce it to 759. All claims stay within the original fixed-\(U\) low-\(s\) qp3 scope. [Pinned proof](sources/2757/PROOF.md) · [Input controls](receipts/2757-inputs.txt) · [Pinned saved fold](receipts/2757-saved-fold.txt) · [Independent saved fold](receipts/2757-independent-fold.txt)

## #2763 · A short-gap determinant twist mod 3

Put \(t=s+2H\), \(Y=X-t\ge0\). For signed ordered vectors \(U,V\) of squared norms \(n-s,n-t\), let \(D=U-V\) and \(S=U+V\). They have equal component parities and \(D\cdot S=2H\). For odd \(H\), the two components of \(D\) have the same parity and both are odd. The change \(D=(a+b,a-b)\), \(S=(d-c,d+c)\) therefore gives precisely the determinant-\(H\) matrices of the two stated parity classes. The squared Frobenius norm is \(2(n-s-H)\); the cutoff is \(2(Y+H)\). Reduction to \(U,V\) is invertible mod the fixed odd prime. The inclusive \(n=t\) atom is retained. At gap 4 this parity reduction would omit actual pairs, as the pinned controls verify.

Choose the unique largest entry as positive pivot \(a>H\), with the exceptional small matrices charged by \(O(H^4)\). Write \(a=gA,\ b=gB\), \(g\mid H\). The parity constraints produce a unit \(r\) and a modular inverse graph on \(q=A\) or \(q=2A\). If \(p\nmid A\), impose both required residues via invertible affine substitutions and the determinant fixes \(d_0\). If \(p\mid A\), lift the graph to \(pq\). In the even case use the unique even lift of \(d_0\bmod p\) modulo \(2p\). This selects the actual bottom-right residue, so the graph has \(\varphi(pq)/(p-1)\) permitted complete unit residues of the specified type. An unlifted modulus leaves wrong \(d_0\)'s in this branch. Independent finite enumeration at \(p=3,5\) checked both divisibility branches and both parities of \(A\).

The complete Kloosterman estimate is obtained from the prime fourth moment, prime-power inverse expansion and CRT. In the \(p\mid A\) branch the frequency shift is trivial modulo \(q\), and passing to \(pq\) costs at most \(p\) in the frequency gcd. The original multiplier gcd costs at most \(H/g\). Fourier expansion of the intervals, separating the zero pair, gives rectangle error \(O_{\epsilon,p}(g(H/g)^{1/4}A^{3/4+\epsilon})\). Combining the relative rectangle main weights \(1/p^2\) and \(1/[p(p-1)]\) with the respective pivot totient progression weights \(p/(p^2-1)\) and \(1/(p+1)\) gives the same \(1/[p(p^2-1)]\) for each determinant class. This uniformity is at the matrix level. The eight rotations are applied only after summing a norm-residue set invariant under them.

For the curved region take \(K\asymp T^{1/8}\), with \(T^2=2(Y+H)\). The sum of the strip and rectangle errors is \(O_\epsilon(H^{1/4}T^{15/8+\epsilon})\). The \(1/g\) summation comes from \(g(H/g)^{1/4}(T/g)^{7/4}\). Totient errors, the bounded-radius perturbation and small matrices cost lower orders under \(H\le(1+Y)^{1/8}\). Thus the stated error is \(O_\epsilon((1+Y)^{31/32+\epsilon})\), and for bounded \(H\) it is \(O_{\epsilon,H_0}((1+Y)^{15/16+\epsilon})\).

At \(p=3\), \(3\nmid H\) gives local class counts \(16,4,4\) with the first at the literal physical residue \(j_*\) outside \(s,t\bmod3\). The signed main term, divided by 64 up to the usual axis, diagonal and zero-vector error, yields the coefficients \(\sigma_{-1}(H)/24,\sigma_{-1}(H)/96,\sigma_{-1}(H)/96\) per unit \(Y\). Their sum is the unrestricted coefficient \(\sigma_{-1}(H)/16\). Their first nonconstant additive twist is \(\sigma_{-1}(H)Y\omega^{j_*}/32\). The determinant-3 control instead gives \(1,16,16\), so the nonsingular density cannot be carried over. At \(X=123/4\) the exact interval \((30,61]\) retains both pairings of shift 26 with the distinct labels of shift 28. The independently enumerated two-copy canonical vector is \([4,2,2]\) by residue. The estimator does not sum over arbitrary gaps or assert a full A303656 moment by residue. [Pinned proof](sources/2763/PROOF.md) · [Finite controls](receipts/2763.txt)

## #2762 · Kernel-checked labelled parity transfer

The map on canonical ordered natural pairs is \((a,b)\mapsto(b-a,b+a)\), and its norm doubles exactly. For even norm, \(a,b\) have the same parity and the inverse divisions by two are integral. Both compositions are checked on the corresponding fibers. The origin is fixed. Labels are slots in a supplied list, so an equality of numerical shifts cannot merge the two exponent labels at 28. The finite list permutation uses both coordinate caps with the next square strictly above the appropriate target. Completeness here is for the supplied label list, with those caps.

At \(X=P/D\), \(D>0\), the even target \(2m\) in the physical interval satisfies the exact natural-number inequalities \(\lfloor P/(2D)\rfloor<m\le\lfloor P/D\rfloor\). There is a separate initial-interval identity; the lower equality endpoint is excluded and upper equality endpoint included in the dyadic control. The original zero-norm atoms at 28 transfer with their separate labels. The 13 addresses at \(X=107/4\) run from 28 to 52 and have half-target squared-count sum 469 in both enumerations. Standalone independent Python checks use the original 12-label multi-set as well as exhaustive small norm and rational-endpoint controls.

I rebuilt the four Std-only Lean modules into a fresh directory using Lean 4.28.0 commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. All 36 axiom checks pass with only `propext`, `Classical.choice` and `Quot.sound` where used, and both executable control assertions pass. The source is bound to #2759's exact proof at `6b5027d362666f166e1cb83e7f89b96d172d8be3`. The formalized result is the exact arithmetic transfer. The analytic correlations and any support lower limit in the antecedent have separate proof obligations. [Lean source and scope](sources/2762/README.md) · [Kernel receipt](receipts/2762-lean.txt)

## Replay

`python3 -IB verify_bundle.py` checks the manifest, Git blobs, scopes and preserved frontier. Add `--run` for the independent Python controls, the 74 detailed-stock checks, and the exact antecedent arithmetic. `--lean /path/to/lean` tests the pinned Lean 4.28.0 kernel. `--j12-inputs` builds the three LP64 C++17/GMP programs and runs bounded native controls. `--j12-fold /path/to/replay` checks both saved-ledger folds against the original outputs. `--j12-full` is the optional standalone full regeneration and fold, requiring C++17/GMP and allowing the published timeout. No GitHub changes were made.
