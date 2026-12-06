# Exact outward-rounded integer-window gate verifier

The exact checker reproduced all six payment totals from #2177, #2181, and #2186. It recomputes the finite inert-prime masses, checks outward log and root bounds, and sums the raw-square, signed, and endpoint payments as rationals before rounding the total. The window check uses \(N(X)=\lfloor2X\rfloor-\lfloor X\rfloor\).

| Replay | \(x\) in \(X_0=2^x\) | Payment ticks | Gate |
|---|---:|---:|---|
| [#2177](https://github.com/Samsen879/a303656/pull/2177) | \(11\cdot2^{72}\) | 781,527,900 | Pass |
| [#2181](https://github.com/Samsen879/a303656/pull/2181), adjacent control | \(1334\cdot2^{65}\) | 784,744,738 | Fail |
| #2181 | \(1335\cdot2^{65}\) | 784,379,618 | Pass |
| [#2186](https://github.com/Samsen879/a303656/pull/2186), pure \(s=75\) control | \(2^{75}\) | 862,623,018 | Fail |
| #2186, adjacent control | \(149\cdot2^{68}\) | 786,716,743 | Fail |
| #2186 | \(75\cdot2^{69}\) | 783,532,513 | Pass |

The budget is **784,431,391 ticks** at probability scale \(10^{-18}\). The three passing strict caps are **224.202366534310**, **224.202369386028**, and **224.202368538923 ppm**, respectively. The checker also reproduced the #2186 bare \(s=75\) diagnostic of **775,076,160 ticks** and the #2177 historical refund intervals.

The tests rejected nine certificate mutations, including inward rounding, a missing Hilbert overlap, a missing signed endpoint, replacing the full-modulus prefix payment, evaluating at the wrong log endpoint, and changing the integer-window convention. At \(X=5/2\), the actual window is \(\{3,4,5\}\), while the ceiling-difference mutation counts two. The finite arithmetic replay takes the analytic bounds and the physical integer-window transfer as inputs. The 12-cover and persistence engines retain their previous hashes.


Run `python3 -I -B -O tailcheck.py --self-test` or `python3 -I -B -O tailcheck.py --verify samples.json`. Regenerate JSON with `--emit`. Source SHA-256 `79da42cf02120e26d388f5b1af95fe14f3ca5b1d9a5e541e1f273e4dac171fcd`. The receipt contains the complete arithmetic replay. This verifier takes mathematical lemmas as inputs, does not certify a new onset, and does not treat a tested arithmetic inequality as a formalization of the analysis.
