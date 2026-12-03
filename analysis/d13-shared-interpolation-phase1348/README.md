# Shared interpolation for one original D13 phase fiber

**The \(4297\)-phase \(T^2\equiv1348\pmod{4297}\) is closed in the original \((443713,17)\), state-1 owner-31 singleton with \(53\)-depth two and \(47\)-unit square passes.** Across all four \(53^2\) parent roots and all eight admissible \(47\)-unit residues, the exact product of **2,631,908,384** addresses in the original signed interval has gcd \(1\) with the literal owner-31 stock. The combined residue has SHA-256 `8e2989a174b36691efccc2a79d0a37e04c067a54ec8fd35ab281ce6f6aebc73a`, using lowercase hexadecimal without a trailing newline. [Original state-1 receipt](https://github.com/Samsen879/a303656/blob/4199cd6cf05ed0efc8c2db3f6cd053f22441fce0/analysis/d13-j1-joined-floor-square/receipt.json), [Exact owner stocks](https://github.com/Samsen879/a303656/blob/b3504c69eaf7798572dece790247bc54cc5cc339/analysis/d13-j10-sign17-whole-window/evidence/stocks.json)

### Disjoint phase cover

Write \(T=V/u-Ku\), with \(V=g(N/E)\) and \(K=13HE\). At \(q=4297\), the two radicands depend only on \(T^2\). The involutions \(u\mapsto-u\) and \(u\mapsto (V/K)/u\) preserve that phase. Direct evaluation gives **539 disjoint four-element fibers** passing both square caps. The two lower-zero residues \(1720,2577\) have valuation one throughout their lifts and fail the square cap. The phase \(T(1)^2=1348\) has precisely the four residues \(1,2064,2233,4296\). [Original square-cap and signed-trace definitions](https://github.com/Samsen879/a303656/blob/4199cd6cf05ed0efc8c2db3f6cd053f22441fce0/analysis/d13-j1-joined-floor-square/PROOF.md)

For each \(53^2\) parent, let \(a\) be its first signed-window address, \(c=279072\cdot53^2\), and \(w=53\cdot47\). For an exterior residue \(s\bmod q\), choose \(\mu=(s-a)(cw)^{-1}\bmod q\) and write
\[
u=a+c(w\mu+qi).
\]
The \(53\)- and \(47\)-conditions give a common 208-position mask on \(i\bmod w\), independent of \(\mu\). With \(b=cq\) and block size \(d\), a single block polynomial per \(53^2\) parent serves all four exterior residues by evaluation at \(X+\mu/(qd)\). The signed interval determines the exact initial and final fragments. The four shared tables took **36.9 s** for the full phase. For one parent, the four residues matched independent masked products exactly, with **9.31 s** for the shared table and **13.02 s** for the four separate constructions. [Pinned interpolation routines](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/fast_progression.cpp)

The matched projected controls \(308551765115294490430385\) and \(308551569104373267140081\) pass the signed cuts and the checked square caps. They share the \(53\)-depth-two leading unit \(1\) and the \(47\)-unit address \(4\). Their \(4297\) phases are \(1348\) and \(2\), respectively. Both fail literal stock divisibility. After imposing the \(4297\) cap, the unit projection has \(1,418,598,624,598\) addresses. The certified phase leaves \(1,415,966,716,214\) addresses in the other 538 phases before further gates. Those counts are projections, and the whole key remains open.

The certificate covers exactly phase 1348 in the indicated state-1 singleton and conditional depth/47-unit branch. Other fibers remain; the result is not a whole-key closure. The producer's benchmark does not constitute an asymptotic guarantee.

## Replay

Once the six immutable files in INPUTS.txt are staged by basename, run `sha256sum -c SHA256SUMS` and `python3 -I -B replay.py STAGED_INPUTS` with g++ and GMP development headers. It cold-rechecks the full phase product, all mask and fringe address counts, the lower-zero valuation condition, and both signed controls. It does not repeat the optional timing run.

