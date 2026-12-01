**The controlled address switch added exact row 29.** The new literal integer target has tag **`1473732379`** and passes exactly the rows **29, 956353, and 5301533**. It also passes ordinary height, both heads, both original Gaussian identities, and **all 42 inert checks**. The unrestricted seventh remains open.

| Coordinate data | Value |
|---|---:|
| Fixed high half masks | `(136898, 11525)` |
| New low half codes | `(1209663, 6477)` |
| Interior minus phase | `5703` |
| Plus29 word at phase zero | `503365290` |
| New common-phase key | `3236558643` |
| Height floor on scale 10000 | `16983` |

The high masks are those of the second previous control. The new key differs from its key `1868026526`. The low codes allocate the first 37 nonspecial blocks below index 44, split after 20 blocks. The remaining four low blocks, menu indices 40–43, have exponent zero on the \(a\) side.

For each plus word of trace \(T\), I compiled the allowable \(a\bmod841\) by checking
\[
a^2+A^2a^{-2}+T\pmod{841}
\]
against the exact row-29 values of \(2U\bmod841\). Here \(A\) is a unit modulo 29. The half-address join recovered the common phase, and the exact residue mask tested row 29 at that phase before reconstructing any full integer product. The witness has \(a\equiv30\), \(T\equiv85\), and \(U\equiv579\bmod841\). The deterministic scan stopped on this witness at right code `6477`, after testing 20,715 address matches. The scan establishes existence within the stated chamber.

Independent integer division gave these valuation vectors in the original exponent order:

| Prime | Valuation vector |
|---:|---|
| 29 | `(1,1,0,0,1,1,0)` |
| 956353 | `(0,1,1,1,1,0,0)` |
| 5301533 | `(1,1,0,1,0,0,1)` |

At each of the other four row primes the valuation vector is zero.



Extract the pinned [#2140 N6 archive](https://github.com/Samsen879/a303656/pull/2140), check `sha256sum -c SHA256SUMS.txt`, and run `PYTHONPATH=independent python3 -B /absolute/path/to/verify.py` in `n6`. This is a direct native existence certificate; the search stopped at the first hit and makes no exhaustion claim. The existing six-row frontier is not raised by this targeted three-row combination.
