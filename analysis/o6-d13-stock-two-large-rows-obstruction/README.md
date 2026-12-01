# Exact two-large-row obstruction on the declared D=13 factor stock

### Exact common join

In each of the eight \(P,Q,73\) placement panels write \(a=Kxy\), \(b=T/(xy)\), with \(T=A/K\). The two half-product lists have lengths \(196608\) and \(262144\). Put \(r=xy\); every \(r\) is a unit at \(P\) and \(Q\). Each exact large row requires \(U^2=1\bmod p\). Since \(v_p(A)=1\), the original equation reduces to
\[
26U\equiv
\begin{cases}
(13Kr)^2+R & p\nmid K,\\
(T/r)^2+R & p\mid K
\end{cases}
\pmod p.
\]
Both values \(26-R\) and \(-26-R\) have two distinct nonzero square roots at each large prime. Taking those roots gives exactly four allowed \(r\) residues per prime and therefore sixteen CRT targets per panel. For each target \(z\bmod PQ\) and each left product \(x\), the test is whether \(zx^{-1}\) belongs to the right-product residue set. All eight intersections were empty. No small-row residue appears in this join.

I also replayed the height-filtered single-prime joins independently. They returned \(3176\) base candidates at \(P\) and \(587\) at \(Q\), so the individual large-row gates are genuinely attainable. Two literal controls from panel `000` reconstruct in the original \(3-2i\) orientation, pass both heads and all 42 inert checks, and satisfy the original Gaussian identities.

| \(U\bmod 2^{32}\) | \(U\bmod13^4\) | Exact rows | Failed opposite base reading | Height ratio, scaled by \(10^4\) and floored |
|---:|---:|---|---|---:|
| 1212777243 | 5702 | \(P\) | \(U^2\bmod Q=4837046\) | 14187 |
| 1512115227 | 13607 | \(Q\) | \(U^2\bmod P=22441\) | 13873 |


Root independently reproduced all eight zero-hit joins, the 16 targets per panel, the two half-residue hashes, the aggregate target hash, and both literal controls. Run `python3 -I -B both13.py stock13.py`. This rules out every six-row pattern on this factor stock that requires both large rows, i.e. any omitted one of the five small rows. The five-small-plus-one-large cases require the separate prior exact census; this entry point does not establish them. Fixed d, v3(a)=0 and the declared multiplicative atoms only; no result on general minus divisors or internal splits.
