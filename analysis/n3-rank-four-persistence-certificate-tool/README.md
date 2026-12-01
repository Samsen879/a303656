# Standalone exact four-dimensional persistence checker

The standalone checker verifies all four persistence certificates. It confirms that the two #2168 fibres have no children at period 241,920, while the two #2172 fibres each have exactly two. I left the 12-cover verifier unchanged and confirmed its original SHA-256. [#2168](https://github.com/Samsen879/a303656/pull/2168) · [#2172](https://github.com/Samsen879/a303656/pull/2172)

| Certificate | Residual allocation \(d_0\) | Valid doubled children |
|---|---:|---:|
| #2168 | 1 | 0 |
| #2168 | 3 | 0 |
| #2172 | 1 | 2 |
| #2172 | 3 | 2 |

**Exact modulus provisioning.** Starting with \(37^M-1\), the checker updates \(g\leftarrow\gcd(g,p_i^M\bmod g-1)\) for the other three bases. This computes the full maximal compatible modulus, including prime powers. The integer sizes along the two computations were `630136 → 511 → 445 → 445` bits and `1260271 → 612 → 526 → 511` bits. It independently verifies
\[
G_{241920}/G_{120960}
=2\cdot257\cdot769\cdot23041\cdot26881\cdot241921.
\]

Each doubled fibre needs ten odd-prime square tests and one GF(2) elimination. The five sign rows have rank four, with the same row at 769 and 241921. The dyadic check follows from \(F_d(t)/256\equiv1-((dt-e)/16)^2\pmod4\), so \(F_d(t)\) is \(0\) or \(256\bmod1024\). CRT then gives the exact child count. Neither the four-dimensional residue grid nor the sixteen children of a fibre are enumerated.

**Witness correction.** Both printed #2172 decimal roots fail the square check. The upstream script has a CRT fallback. I independently reconstructed both roots and included the replacements. The checker rejects the printed values, and its separate CRT test reproduces the replacements. Eleven mutations were rejected, including proper-divisor moduli, an omitted quotient prime, a changed repeated sign row, false ranks, a wrong signed axis, and an invalid child lift. I also checked rank and child-sign rejection through the CLI on mutated JSON files.

The verifier certifies modular persistence and the child counts of the four supplied fibres. The all-four support and literal \(C\) remain open. 

Run `python3 -O persistence4.py --self-test`. Run `python3 -O persistence4.py --emit > certificate.json` to export the built-in certificate, then `python3 -O persistence4.py certificate.json` to verify it separately. Source SHA-256 `71c88f97fd741fa8547407e1b1e61492765b143b40db8a519a10f39df333201c`. This adds a non-enumerative persistence checker, not a modular-cover or global norm decision. The original 12-cover engine remains in #2185 unchanged.
