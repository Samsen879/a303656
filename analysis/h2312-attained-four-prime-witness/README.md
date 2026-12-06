# A physical four-reserve witness for H2312

**Four physical reserve rows attain \(H=2312=3^7+5^3\) with the tight head fixed.** They give the actual witness
\[
24{,}212{,}836{,}319{,}138
=2312+477315^2+4897449^2,
\]
and reject all 37 distinct earlier shifts. Combined with the preceding free-head obstruction, this makes **four** the minimum reserve count at this endpoint.

| Role | Required residue | Shifts rejected in the tight residual |
|---|---:|---|
| Dyadic head | \(418\bmod512\) | — |
| 3-adic head | \(449\bmod729\) | — |
| Reserve | \(5\bmod49\) | \(26,82\) |
| Reserve | \(16\bmod121\) | \(82,126,368\) |
| Reserve | \(27\bmod361\) | \(8,730\) |
| Reserve | \(13\bmod529\) | \(82,634\) |

The head leaves exactly \(\{8,26,82,126,368,634,730\}\). At the **same integer** in the display, every reserve rejection in the table has valuation exactly one. The valuations of \(n-2312\) at \(2,3,7,11,19,23\) are \(1,4,0,0,0,0\), respectively, and the dyadic odd part is \(1\bmod4\).

The modulus is **\(422{,}611{,}989{,}262{,}848\)**, the exact minimum for this fixed head. To see the lower bound, give weight one to the six residual shifts other than 368. Every reserve class hits at most two weighted shifts. A three-row completion would have to partition them into pairs, with one pair sharing its row with 368. That row can only be 11 with \(\{82,126\}\) or 19 with \(\{26,634\}\). In the first branch both remaining pairs need 19. In the second, pairing 8 with 730 reuses 19, while pairing 8 with 126 leaves the incompatible pair \(\{82,730\}\).

Thus at least four useful reserve primes are required. Each costs at least \(p^2\), and the rows attain the product of the squares of the four smallest allowed primes, \(7,11,19,23\). The displayed integer is the least positive CRT representative **for these six rows**. Modulus optimality is for the fixed head.

### Standalone replay

Run `python3 verify.py`. The arbitrary-head lower bound of four is from [#580](https://github.com/Samsen879/a303656/pull/580); the exact modulus here is conditioned on the specified two head rows.
