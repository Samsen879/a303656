# Exact original D=13 height interval in Lean

Lean 4.28.0 verified the exact integer height interval for the original \(D=13\) trace at fixed \(d,e\), and checked all four square-root brackets on the literal #2242 chart with anchor tag `3368738971`.

For \(a>0\), \(ab=A>0\), and \(26U=169a^2+b^2+R\), put
\[
V=\operatorname{isqrt}(2B^2+25),\quad W=26V-R,\quad
D=\operatorname{isqrt}(W^2-676A^2).
\]
Under \(26B<R+26A\le26V\), the ordinary height bound \(25+B^2<25+U^2\le2(25+B^2)\) is equivalent to \(L\le a\le H\), where
\[
L=1+\operatorname{isqrt}\bigl((W-D-1)\mathbin{//}338\bigr),\qquad
H=\operatorname{isqrt}\bigl((W+D)\mathbin{//}338\bigr).
\]
Here `//` denotes floor division. Lean also proves that \(26V<R+26A\) rules out a compatible trace in the band. [Published height formula](https://github.com/Samsen879/a303656/pull/2224/files)

On the literal chart, Lean proved the anchor lies inside the interval. It also proved that \(L,H\) pass the quartic gate and \(L-1,H+1\) fail it. The endpoint residues modulo \(2^{32}\) are `3776682075` and `2298350228`, matching the independent Python calculation. Newton iteration proposes the four roots and Lean checks each bracket directly. The divisor and orientation gates remain separate, and this result adds no sixth row.

The fresh `Std`-only replay rejected dropping the `-1` in the lower endpoint on an exact equality case. It also rejected assigning root `1` to a zero discriminant. The numerical root and endpoint checks report no axiom dependencies. The symbolic interval theorem reports `propext`, `Classical.choice`, and `Quot.sound`. No GitHub writes were made.


Place these four sources alongside pinned #2286 replay sources (dependencies #2254, #2260, #2265, #2271) and run `sh replay-height.sh` with Lean 4.28.0. Sol ran the pinned formal replay; root independently verified the archive and exact four literal endpoints by quartic arithmetic. This does not check divisor existence or imply a sixth row.
