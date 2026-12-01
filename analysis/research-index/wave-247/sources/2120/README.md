**The exact phase-address join excludes a seventh row across all 14 pinned opposite-boundary minus parts in the 27-piece refined stock.** One pair of half-product tables served all 52 reciprocal phase classes. The join tested 276 CRT targets and found zero matches even for the simultaneous \(956353/5301533\) base residues. The previous character quotient left two reciprocal pairs on this same stock. Their required phase residues miss the height window.

### How the address tightens the join

For each stock piece \(x_i\), retain its verified displacement \(s_i\) and put \(\lambda_i=x_i3^{s_i}\). With \(3\)-free exponents \(n_i\), the actual plus divisor is
\[
d=3^\Phi\prod_i\lambda_i^{n_i}.
\]
The exact height bound gives \(46182\le\Phi\le46194\) uniformly across the 14 minus parts. The dyadic head selects its parity, and reciprocity identifies \(\Phi\) with \(92376-\Phi\).

At a row prime \(p\), let \(w\) range over the allowed values of \(d^2\bmod p\). For a fixed address, a target in the half-product join is **\(w\,9^{-\Phi}\bmod p\)**, with generator \(\lambda_i^2\bmod p\). The two moduli combine by CRT. This uses the full residue at each prime. The earlier character quotient allowed the phase to range over an unrestricted congruence class.

The old quotient survivors explain the difference:

| Minus code | Representative half-addresses | Required \(\Phi\bmod646\) | Height-allowed residues |
|---|---|---:|---|
| `43251087` | `(1330,15911)` | 406 | \(316,318,\ldots,328\) |
| `14907330` | `(3412,15847)` | 395 | \(317,319,\ldots,327\) |

The reciprocal masks require residues 238 and 249, respectively. Those also miss the height windows. The half-product table sizes were \(12{,}288\) and \(16{,}384\). The exclusion covers all exponent assignments of the refined stock for these 14 minus parts, including simultaneous allocations beyond the previously tested split sectors. Other minus parts and further internal factor splits remain open.

### Literal controls

For any odd modulus \(m\) coprime to \(S\), the same address product gives \(\nu=d^2\bmod m\), and then
\[
U\equiv (L+\nu+S^2\nu^{-1})/2\pmod m.
\]
This allows the physical prime-square and inert tests before reconstruction. On minus part `43251087` at \(\Phi=46186\), the single-row join at \(956353\) returned 861 modular records, all of which pass that row modulo \(956353^2\). I reconstructed the following two controls and checked their exact height, both heads, both original Gaussian products, all seven physical rows, and all 42 inert conditions. The 861 records are a modular count.

| Half-addresses | Actual phase | \(U\bmod2^{32}\) | Physical rows | Inert failures |
|---|---:|---:|---|---|
| `(410,9909)` | 862 | 1134487387 | \(29,956353\) | None |
| `(5909,8884)` | 3370 | 348296795 | \(53,956353\) | \((11,1),(11,5)\) |

No seventh-row witness was found.

### Offline replay

Run `python3 verify.py` from this evidence directory. The bundled pinned stock and evaluators are from #2103. The exact physical graph address is developed in #2117.
