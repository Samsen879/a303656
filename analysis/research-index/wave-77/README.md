# A303656 theorem index Wave 77

Fixed anchor #787 at 1e63a6c2058c7febb436c1bf18b8d9470c74de3d. Both PR heads and all frozen blob IDs are in [source-map.json](source-map.json). This wave preserves the original priority evidence and the verified global upper bounds.

## #1327 Real-window valuation-depth compression

The exact and compressed gates share the same labels, fixed compatible native target cell, and inert-prime ceiling \(X^{1/100}\le Y\le2X\). At each retained inert prime \(p\ge11\), the compressed gate rejects odd valuations below an odd \(e_p\ge3\) and accepts at or above it. It depends only on \(m\bmod p^{e_p-1}\) because the boundary valuation \(e_p-1\) is even. Put \(b_p=p^{e_p}\), \(\tau=\sum_p1/b_p\), and
\[
\Xi_X=\sum_p \frac1{b_p}\left(\frac1{\operatorname{ord}_{b_p}(3^6)}+\frac1J\right)^{1/2}.
\]
With \(D=\widetilde S-S\ge0\) and \(L=\log X\), the checked errors are
\[
\mathbb E(\widetilde S^2-S^2)/L\ll_{\mathcal C}\tau+LX^{-1/15},
\qquad
\mathbb ED^2/L\ll_{\mathcal C}\tau^2+\Xi_X+\tau/\sqrt L+LX^{-1/15}.
\]

- Large marks \(b_p>X^{1/10}\) cost \(O(X^{14/15}+X^{1/3})\) per label. For \(p\le X^{1/30}\), bound each reciprocal by \(X^{-1/10}\). For larger primes use \(b_p\ge p^3\), then sum \(p^{-3}\). The endpoint \(+1\) is summed only up to \(p\le(2X)^{1/3}\). Even a free second label leaves the stated normalized error.
- For two different small marked primes the actual forced progression costs \(M=b_pb_q\). For a shared prime it costs \(M=b_p\), and can exist only if \(b_p\mid h=(t-s)/9\). Older fixed congruences may either leave an empty intersection or a progression of index at least a constant times \(M\). This includes any old modulus sharing prime factors with the mark.
- The two compressed gates still reject valuation one at unforced primes. Outside the fixed step and \(Mh\), the two rows have distinct roots modulo an inert \(\ell\), and each gives \(\ell-1\) forbidden \(\ell^2\)-classes. The audited proof can use the elementary \(O(z^6)\) substitute for the sharper cited remainder. With \(z=X^{1/100}\), the squarefree optimal weights have \(|\lambda_d|\le1\) by the divisor-subsum argument. Each pair costs \(O([d,e]^2)\) in real endpoints and there are \(O(z^2)\) pairs. At most \(X^{1/30}\) small marks per side leaves normalized total \(O(LX^{-1+6/100+2/30})\). The sieve denominator is \(\gg L/W(h)\) for two rows and \(\gg\sqrt L\) for a single row. The Euler-product lower bound follows by truncating at \(z^\eta\), then using the expected-log bound to retain a fixed share below \(z\). [Nowak’s related prime-power sieve](https://elib.mi.sanu.ac.rs/files/journals/publ/97/n091p071.pdf)
- The actual label average of \(W(h)^2\) is bounded. Fix the other exponent and both family labels. Congruence modulo \(d\), prime to 3, occupies at most one class of the actual exponent modulo \(\operatorname{ord}_d(3^6)\). Dyadic blocks of orders have polynomial Euler cost and summable inverse-order weights. The integer \(1/J\) end term has polylogarithmic cost, and primes larger than \(L^2\) have bounded total factor by the log budget for \(h\). Cauchy–Schwarz applied to the additional congruence \(b_p\mid h\) gives the square root in \(\Xi_X\). Distinct co-prime marks need no such order cut. For disjoint mark sets their off-diagonal contribution is \(O(\tau_{\mathcal A}\tau_{\mathcal B}+LX^{-1/15})\). This bounds marked contributions by a union bound even when one label has several marks.
- The identical-label diagonal costs \(O(\tau/\sqrt L)\) using the single-row sieve. For the first display use \(\widetilde S^2-S^2\le2D\widetilde S\), requiring only one mark. If \(b_p\ge H\) is the first admissible odd depth at each prime, the split at \(H^{1/3}\) gives \(\tau=O(H^{-2/3})\). The order lower bound from \(b_p\mid3^{6\,\mathrm{ord}}-1\) gives \(\Xi_X\ll\tau((\log(2H))^{-1/2}+L^{-1/2})\). Even arbitrarily slow \(H\to\infty\) suffices.

Frozen counts were replayed on both windows. The distinct-prime pair is marked by \(11^3\) and \(19^3\); neither prime can be a shared mark at the published difference 6552. An independent counter-control constructs two actual labels 55 exponent steps apart and a target in a native window with valuation exactly three on both rows at 11. This verifies why the shared-prime summand is needed; it is a valuation-mark control, without a full-panel pass claim. The compressed panel’s main signed pair average and true covariance remain open. #1323 concerns a different error between the exact panel and the true count.

## #1324 One K5(9) zero address

The scope is index 14, \(j=9\), twist 1, \(x_0=1\), \(\alpha=(1,47,9,0)\), chart fingerprint 188cc9d9d9ebe5914968ccee5ed25711aa604321b49095474631ff806267c4d0, address \(q=(21,1,0,9,0,\ldots)\) with label \((9,5)\). This is a K5(9) address, separate from the K5(7) atlas. Physical keys are five-coordinate residues modulo \(11^4\), using \(v_*+11^2 I d_0+11^3 Jd_1\) with \(I\bmod121,J\bmod11\). The two direction vectors are independent modulo 11. In a collision, mod 11 first forces \(I-I'\equiv0\); dividing by 11 then forces both the high \(I\) digit and \(J-J'\) to vanish. This gives 1,331 distinct keys.

The original unit lift removes 27 pivot coordinates. Its free coordinates change by \(11^2\) times each change in \(v\); composition with the two motion directions and the \(z\) variables gives weights \(4,5,6,\ldots,6\). The unit lift has integral Hasse coefficients on the fixed residue class. Consequently monomials above \(4i+5j+6|\gamma|=18\) vanish modulo \(11^{19}\). Newton interpolation on the downward-closed set uses 128 nodes, with all factorials units. The live replay rebuilt the packet and verified the symbolic transport on all keys, including all 33 original equations at a \(p^{16}\) representative for each key. It matched the frozen output byte for byte.

With \(p=11\), the transported variable is \(u=9+I-2J\), and \(c=2(u^2-1)\). The move \(J\mapsto J-6I\) gives the same phase, independent of the high \(I\) digit. The \(p^{17}\) gate is \(y^2+c=0\). At every simple root the next normal digit is a unit pivot. On the two double-root phases, a free-coordinate digit supplies the unit pivot instead. On the resulting \(p^{18}\) fibre, the original row-29 digit at \(p^{19}\) is \(4+7c+5uy\). If this digit vanished, squaring \(5uy=-(1+3u^2)\) and using the old gate would give \(u^4=8\bmod11\), impossible even for a square \(u^2\). The symbolic proof exhausts the scalar branches. The independent check used all eight published original representatives at each of depths 16–19. Neither a finite set of representatives nor just the row-29 carry on those representatives would establish the uniform theorem alone.

| Physical classification | Count |
| --- | ---: |
| Roots modulo \(11^{16}\) | 1,331 |
| First empty modulo \(11^{17}\) | 605 |
| Two \(y\)-branches at \(11^{17}\) and \(11^{18}\) | 484 |
| One \(y\)-branch at those levels | 242 |
| First empty modulo \(11^{19}\) | 726 |

There are 1,210 scalar branches, and the branch ledger digest is c800426791f9f4cb22d05735f21d8b9e7c7c1c5bebd4739770cd220a916fa2bd. For a fixed key, the five free coordinates have \(5(\ell-6)\) digits at level \(\ell\). The regular constraints consume \((\ell-9)+(\ell-11)\), and the tail consumes respectively one, two, or three further digits at levels 16, 17, and 18, with branch fixed at 17 and 18. This leaves 37, 39, and 41 digits per key or per specified branch as applicable, giving \(11^{40},10\cdot11^{41},10\cdot11^{43},0\) original roots. Each displayed native digit column combination ranges over its actual digits \(0,\ldots,10\). Their independent sumset is the entire module, each key attained by 121 digit tuples. A separate native adapter rebuilt the frozen chart using the original low-level evaluator. It recovered the exact address, its five digit columns, an offset of (0,0) from the transported center, and the \(11^{40}\) native tally. Both the physical containment and equal level-16 cardinalities are therefore checked. The 287.36-second successful replay followed one bounded timeout; the exploratory shortcuts did not supply evidence. No other address of this chart or other chart is included. There is no integer Gram conclusion.

## Replays and inheritance

Run `python3 -I -S -B check.py` for short checks and integrity; add `--rerun-transport` to repeat the completed long replays. CLI commands, timings, and output hashes are in [receipt-index.json](receipt-index.json). The exact scopes and dependency types are in [scope.json](scope.json). Original priority evidence for #367, #356, #693 and #765–774 is unchanged. The #1185 upper bounds remain \(224883775765992/10^{18}\) overall and \(227576280560369/10^{18}\) on each fixed mod-216 slice.
