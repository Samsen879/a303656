# Certificate for the global unmatched-event objective

Keep the frozen H91 panel, the same two literal boundary bands, and ±10^7 allowable width band of [#3136](https://github.com/Samsen879/a303656/pull/3136). Let G count the common veto, E the gated endpoint events, R the high-layer reads, and J positions with simultaneous outgoing and incoming vetoes not blocked by the common veto. The new cost is E−2J+R, the unmatched dispatch count plus repair reads. The verified endpoint-union floor gives E+R ≥ 250017−2G. Thus for any bounds G≤Gbar and J≤Jbar,
**E−2J+R ≥ 250,017−2Gbar−2Jbar.**

Any simultaneous odd veto pair has a compatible pair of first-layer roots. Outgoing root a mod T and incoming root b mod T' can meet only on W≡b−a mod gcd(T,T'). Root pairs with a shared modulus may be bounded by the ceiling of the physical band length divided by their least common multiple. The first screen builds 290 aggregate resonance clauses. For the coprime periods it sums the pair bounds on each retained prefix of rows and covers the omitted tail by the count of all possible first-layer hits there, then picks the smallest valid bound. Common veto is bounded using the sum of literal clipped odd row counts for each complete feasible LCM signature. That covers every width, including all 20,000,001 allowed integer values, and reduces candidates to 12,975. In the second screen the program replaces ceiling pair bounds by exact CRT intersection cardinalities in the literal endpoint interval, excludes synchronized rows, and sums the possible remaining pairs before any odd-shell or common-veto tightening. This leaves exactly 13 widths at the inclusive certified second-place threshold. Direct exact union, same-step netting and repair at those widths verify the entire ranking frontier.

| Proven rank | Width | Unmatched dispatches | Repair reads | Cost |
|---|---:|---:|---:|---:|
| Unique best | 1999999996826844 | 122,949 | 60 | 123,009 |
| Unique second | 2000000006444778 | 131,316 | 54 | 131,370 |

A tiny independent point-by-point control of the parent pairs tests seven different widths. The optimized certificate uses NumPy integer arrays and byte-fixed sources. It proves a finite event count objective, not actual runtime or an infinite-panel result.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -B h91_unmatched_global.py | cmp ROOT_REPLAY.txt -
```
