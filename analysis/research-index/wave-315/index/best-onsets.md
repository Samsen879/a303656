# Current whole-window onset frontier

All caps are strict ppm bounds for every real \(X\ge2^{L\cdot2^{50}}\), using the original denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). This comparison tracks the earlier loose family and the targeted onset upgrades through \(L=2048\).

| \(L\) | Earlier loose family | Safe \(K_{42}<2/3\) | Physical \(K_{42}<.277\) | Source |
|---:|---:|---:|---:|---|
| 128 | 224.250412942824 | — | — | Wave 292, \(s=57\) |
| 256 | 224.230185413199 | — | — | Wave 292, \(s=58\) |
| 512 | 224.218457811241 | — | — | Wave 292, \(s=59\) |
| 604 | — | 224.204412266320 | 224.204023823403 | #2481 |
| 1500 | — | 224.202812592282 | 224.202580241489 | #2478 |
| 1550 | — | 224.202785922251 | 224.202557792269 | #2478 |
| 1650 | — | 224.202747241310 | 224.202526961693 | #2478 |
| 1700 | — | 224.202692724034 | 224.202475985529 | #2478 |
| 2048 | — | 224.202653674856 | 224.202458042366 | #2465 |

The original \(L=1024\) family cap 224.211611526510 ppm remains a verified historical row, with a stronger earlier cap now supplied by \(L=604\). The older targeted 1700, 1750 and 1850 rows also remain in the certificate chain. The 603 obstruction is specific to the full-\(q_Z\), \(\log Z>40\), \(Q<\sqrt X\) proof architecture. [Exact certificate map](certificates.json) · [Prior frontier and historical rows](../sources/wave-314/best-onsets.json)
