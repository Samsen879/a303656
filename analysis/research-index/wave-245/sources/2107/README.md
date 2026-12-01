**Eight single-atom splits opened \(176{,}160{,}768\) new reciprocal assignments across the 14 retained opposite-boundary minus parts. None can pass both large rows, so this family has no seventh-row integer.** The \(40801\) split nevertheless produces a genuine new integer that passes row \(956353\), both heads, the height bound, both Gaussian identities and all 42 inert conditions.

Both phases interior are excluded throughout the original D=1 chart. In that case all four factors \(a,b,d,e\) are divisible by \(3\), so \(2U=a^2+b^2+d^2+e^2\equiv0\pmod3\), contrary to the ternary head \(U\equiv2\pmod3\).

### Exact split and phase transport

For a verified factorization \(g=q(g/q)\) of an exponent-one plus block, the old assignments place the whole block on one side. The new assignments place its two factors on opposite sides. Up to plus reciprocity, each new assignment has the unique form \(f=qm\), where \(m\) is drawn from the stock with \(g\) removed. The eight tested primes and their zero-based block indices were:

| \(q\) | 16417 | 40801 | 149873 | 205633 | 651169 | 1155169 | 1326817 | 2084833 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Block index | 17 | 11 | 16 | 11 | 14 | 10 | 13 | 17 |

I verified exact divisibility, primality of each \(q\), and coprimality with the complementary factors. Where two primes split the same block, the block has a remaining factor, so their reciprocal sectors are distinct.

Using the previous dyadic character read \(\Gamma_p(f)=\chi_2(f)f^{2\ell_p}\), the new sector is an invertible translation of the product join. Divide every target by \(\Gamma_p(q)\), then join over the remaining stock. Each split gave 76 joint keys at \(956353\) and \(5301533\), with zero matches. There are \(1{,}572{,}864\) assignments per split and retained minus part. This certificate covers exactly one split at a time in the pinned opposite-boundary stock.

There is also an exact rule for crossing the height bracket. Let \(j\) be the lower bracket for \(m\), so \(m3^j\le\sqrt S<m3^{j+1}\), and put \(h=\lfloor\log_3q\rfloor\). The new lower bracket is
\[
j'=j-h-\mathbf 1_{\{(qm3^{j-h})^2>S\}}.
\]
The dyadic character then selects the permitted parity from \(j',j'+1\). Multiplication by \(q\) changes that parity by \(\chi_2(q)\). The remaining height test is exact integer arithmetic.

### Two matched controls

For \(q=40801\), the single-row join at \(956353\) returned 1,936 quotient records and nine actual height-and-head integers. All nine pass the physical prime-square row. Exactly one passes all 42 inert conditions.

Both controls below use minus code `43251087`. The half-addresses index the stock with block 11 removed. Both columns were checked against both original Gaussian products, all seven physical rows and all 42 inert conditions.

| Half-addresses | Lower bracket \(m\to qm\) | Selected phase | Old residue and gates | Split residue and gates |
|---|---:|---:|---|---|
| `(995,555)` | \(923\to914\) | \(924\to914\) | \(U\bmod2^{32}=1266452059\), row \(53\), inert failures \((11,1),(11,5)\) | \(3763563099\), row \(956353\), **all inert conditions pass** |
| `(458,495)` | \(20652\to20642\) | \(20652\to20642\) | \(3503824731\), no physical rows, all inert conditions pass | \(4052198747\), rows \(1181,956353\), inert failures \((11,1),(11,5),(23,1)\) |

Here \(h=9\) and \(\chi_2(40801)=1\). The two controls exercise opposite sides of the bracket test. The selected phase moves by ten in both, while the lower bracket moves by nine in one and ten in the other.

### Offline replay

Run `python3 verify.py` from this directory. This uses the pinned bundled parent stock and evaluator from #2103.

Other minus backbones, other internal factors and simultaneous splits remain open.
