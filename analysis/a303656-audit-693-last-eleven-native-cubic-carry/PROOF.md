# Audit: inherited cubic precision and orientation in the #693 last-eleven branch

This is an independent 25-unit-equation digitwise check, not a re-run of the parent census. The source chain is [#693](https://github.com/Samsen879/a303656/pull/693) to [#345](https://github.com/Samsen879/a303656/pull/345), with [#322](https://github.com/Samsen879/a303656/pull/322) and [#334](https://github.com/Samsen879/a303656/pull/334) on its final tenth/eleventh layer, evaluated using the frozen #217 native twist-one chart.

For \(p=11\), after the original coarse class is fixed, changing one free coordinate by one packet unit changes the physical coordinate by \(p^3\). In the integral implicit graph of the 25 unit rows (invertible Jacobian), the resulting analytic slice is degree at most three modulo \(p^{11}\): a term of degree four is already divisible by \(p^{12}\). The replay builds the \(25\times25\) unit inverse modulo 11 and reconstructs the particular graph values by digits, without producer packet interpolation. On the genuine \((4,0,4)\) parent, zero-based row 31 has third forward difference exactly \(p^{10}\) modulo \(p^{11}\), and fourth difference zero, as one varies coordinate 25. With origin fixed as in the replay, the cubic coefficient is \(2p^{10}\), since \(6\cdot2=1\bmod11\). Dropping it is harmless modulo \(p^{10}\) but loses the required carry at \(p^{11}\). A distinct graph section over parent \((4,1,7)\), certified through \(p^5\), gives the same precision adverse. The fourth-difference controls match the integral expansion.

The literal tenth-layer root has only row 28 nonzero, equal to \(4p^{10}\) at precision \(p^{11}\). The row-28 derivative modulo 11 vanishes, so it cannot be repaired by an adjustment of size \(p^{10}\) within that lift. Omitting row 28 accepts the same vector, whereas using the evaluator's default twist 11 instead of the required twist 1 rejects it already modulo 11. The separate ninth-layer #322 witness has row 14 equal to \(5p^9\bmod p^{10}\), which prevents treating it as an exact tenth-layer input. These controls preserve literal coordinates and orientation.

Replay with the following four exact inputs, in order (the verifier checks the immutable Git blob IDs):
1. [#217 twist-aware evaluator](https://github.com/Samsen879/a303656/blob/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero/frozen/ramified.py)
2. [#345 literal parent ledger](https://github.com/Samsen879/a303656/blob/ec9f9f22838c46022cca6ce7fab209d5952a445a/analysis/r12_index76_literal_first_failure/parent_ledger.txt)
3. [#334 tenth-layer root receipt](https://github.com/Samsen879/a303656/blob/0501271ca7850cfe242b17009257970d3ff1ec0e/analysis/r12_native_q4_eleventh/replay_log.txt)
4. [#322 lower-precision control receipt](https://github.com/Samsen879/a303656/blob/e63e042a7e1fc721ea8660c9e0d3a5daeedd48b4/analysis/research/r12_native_q4_tenth_transition/replay_log.txt)

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B verify.py evaluator.py parents.txt p11.txt p10.txt | cmp EXPECTED.txt -
```

The final all-branches nonzero carry ledger, complete #693 census and arbitrary-seed or integer conjecture claims remain outside this bounded audit.
