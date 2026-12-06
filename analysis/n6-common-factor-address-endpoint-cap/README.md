**The two branches now have a common factor-address algorithm and explicit bounds on what must be reconstructed.** An actual interior-minus body has at most **one** plus word and ordinary-height phase to check. A fixed minus endpoint has at most **400** plus word–phase candidates after choosing one representative of each reciprocal pair. The endpoint cap covers the full plus29 stock. I computed it by exact convolution of projected half-table counts, without enumerating complete plus allocations.

### One address for the free minus factors

Write
\[
 A=16CPQG,\qquad a=tD3^k,\qquad
 b=t'(G/D)3^{N-k},\qquad tt'=16PQ,
\]
where \(P=956353,\ Q=5301533,\ C=3^N\), and \(D\mid G\). At a large prime \(p\), the unit coordinate is either \(a\) or \(b\). In the second case, invert its residue to reverse the phase exponent. The resulting normalized coordinate is always
\[
D\,c_p\,3^k\pmod p,\qquad
c_p=
\begin{cases}
t &\text{if \(a\) is the unit},\\
(t'G3^N)^{-1} &\text{if \(b\) is the unit}.
\end{cases}
\]
Thus every assignment of \(2,P,Q\) uses the **same additive free-factor address** \(g(D)=\psi(D,D)\). The assignment changes only the target shift \(\psi(c_P,c_Q)\) and the choice of signs in the 999-word lookup. All 80 assignments on the ten #2058 anchor cores agreed with direct signed-residue calculation.

This gives an exact algorithm for any certified coprime factor stock for \(G\), including finer internal splits.

- **Interior minus.** Build two half tables of physical products and additive addresses. Shift the target keys of the applicable 999-word table by \(-\psi(c_P,c_Q)\). Join the halves on the shifted address and the necessary body interval, using sorted product ranges within the address buckets. A hit identifies one plus word. Recover its common phase and test exact height.
- **Minus endpoint.** Exchange the minus factors if needed to use \(k=0\). The exact necessary interval on \(a=tD\) gives an ordinary product-range join of the same halves. For each endpoint obtained this way, use the refined plus-interior quotient and parity–height test.

The algorithm enumerates half lists and reports matches. It is output-sensitive, and I did not run the enormous full minus-stock join. The final acceptance test uses both original heads, both Gaussian identities, all seven exact rows, and all 42 inert comparisons on the reconstructed integer coordinates.

### Uniform endpoint cap

A plus-interior body in the ordinary-height envelope must select **exactly one** of the two largest plus29 factors. Omitting both gives a body of at most 22,937 bits, below the 37,373-bit lower bound. Selecting both gives a body of at least 87,643 bits, above the 73,207-bit upper bound. Checking only the 8,192 right-half products against the left-half extrema leaves **1,000** eligible right records, 500 in each chamber. The eligible set is identical for the two phase parities.

Project the refined key \((q,\eta)\) to \((q\bmod3104628,\eta)\). Exact cyclic convolution of the half-table histograms gives these occupancy maxima:

| Right-half chamber | Maximum for \(\eta=+1\) | Maximum for \(\eta=-1\) |
|---|---:|---:|
| Second-largest factor selected | 25 | 25 |
| Largest factor selected | 25 | 25 |
| Both chambers combined | 38 | 41 |

Each full quotient bucket is contained in its projected bucket. Swapping the plus factors exchanges the two chambers, so it suffices to use one. A minus endpoint has at most 16 target keys, with at most 25 words per key in that chamber. Each word has at most one phase of the required parity in the height interval. Hence the cap is **\(16\cdot25=400\)**.

The known collision at refined key \((347121453,+1)\) is a useful control. Its two literal words, `238971123` and `246541220`, have bodies of 29,515 and 31,501 bits. Both are removed by height before phase recovery. The cap is an upper bound on candidates. No new seventh was found.



Replay: in the hash-authenticated `n6` directory from the exact [#2140 archive](https://github.com/Samsen879/a303656/pull/2140), run `sha256sum -c SHA256SUMS.txt` then `python3 -B -u /absolute/path/to/verify.py`. Requires NumPy and system libgmp for exact, carry-free convolution. No floating-point bound and no exhaustion of the full minus family. See #2170 and #2175 for the two exact branch joins.
