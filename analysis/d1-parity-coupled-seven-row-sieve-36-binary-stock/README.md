# A parity-coupled exact seven-row sieve on new D=1 divisor charts

**A parity-coupled product sieve excludes a seventh row in 30 new D=1 divisor charts covering \(2{,}061{,}584{,}302{,}080\) assignments.** The two large rows reduced the catalogue to 4,165 records. The remaining rows eliminated all of them before full integer reconstruction was needed. A separate exact pass found four integers satisfying both large prime-square rows. Two also satisfied all 42 inert conditions, and the better of those had three physical rows.

The charts use the ten #2058 minus cuts and the three literal #2058 plus divisors at the boundary phase. On the minus side I varied the **last 36 binary blocks** of the frozen 48-block stock, keeping every outside factor fixed. I chose the reciprocal representative with \(v_2(a)=1\), so the ten cuts are distinct and each mask has a unique physical divisor. This is a different search from the 800-pair gcd/lcm catalogue. I rebuilt all ten #2058 witnesses as controls. [Pinned #2058 receipts](https://github.com/Samsen879/a303656/blob/83bf0a5a88a1dc552b92d7536c526c4422039e70/analysis/analysis/d1_literal_ten_six_row_witnesses/ten-receipts.json)

### The product sieve

Write \(A_0=A/3^{22610}\), \(a=cm3^k\), and \(b=A/a\), where \(c\) is a fixed cut and \(m\) is the product selected by a 36-bit mask. Fix the literal boundary divisor \(d\) on the plus side and put \(R=d^2+(S/d)^2\). At a physical row prime \(p\), passing modulo \(p^2\) first requires \(2U\equiv\pm2\pmod p\).

If \(p\nmid A\), the possible unit squares \(w=a^2\bmod p\) solve
\[
w^2-(\pm2-R)w+A^2=0\pmod p.
\]
If \(p\mid A\), one minus factor is a unit throughout the chart. The square of that factor must be \(\pm2-R\bmod p\). In either case, discard zero and nonsquare targets.

The seven orders of \(9\) are \(2\ell_p\) for \(\ell_p=(3,5,7,11,13,17,19)\) in row order. For a fixed parity \(\eta=k\bmod2\), let \(u=c,\varepsilon=1\) when the read is on \(a\), and \(u=A_0/c,\varepsilon=-1\) when it is on \(b\). The latter exponent \(22610-k\) has the same parity as \(k\). The exact coset test is
\[
m^{2\varepsilon\ell_p}
=\left(\frac{w}{u^2\,9^\eta}\right)^{\ell_p}\pmod p.
\]
This is an equality test in the multiplicative quotient by \(\langle81\rangle\). For any chosen row target, passing prescribes the phase modulo \(\ell_p\). Since the seven odd orders are pairwise coprime, passing all seven tests at one common parity is equivalent to having a common unrestricted phase for the seven **base** residues. Height, heads and the prime-square carries still require exact checks.

I joined the two large-prime quotient keys with two \(2^{18}\)-entry half-products for each orientation. The join took 240 keys. The exact survivor counts were:

| Required quotient reads | Mask/parity records |
|---|---:|
| \(956353,\ 5301533\) | 4,165 |
| Add \(73\) | 332 |
| Add \(1181\) | 11 |
| Add \(29\) | 11 |
| Add \(5501\) | 0 |

The separate two-large-row pass used the actual phase, height, both heads, both Gaussian products, and all seven prime-square and 42 inert checks. Its four controls are below. An address is `(sorted cut, plus shelf, left mask, right mask, minus phase)`, with indices starting at zero.

| \(U\bmod2^{32}\) | Address | Physical rows | Inert failure |
|---:|---|---|---|
| 316927899 | `(4,1,229368,165936,2412)` | \(956353,5301533\) | None |
| 1756495195 | `(5,1,147230,82006,2519)` | \(956353,5301533\) | \(31\) |
| 2002667355 | `(5,2,193427,78483,2204)` | \(1181,956353,5301533\) | None |
| 2577946075 | `(2,1,190625,76311,20737)` | \(956353,5301533\) | \(31\) |


### Reproduce

Run `python3 -I -B verify.py ten-receipts.json` with SymPy. This standalone replay reconstructs the defined block stock from exact cyclotomic/GCD operations, solves all nonzero quadratic target discriminants independently, verifies the pinned actual integer witness hashes, and reruns the quotient join and literal controls. The archived mathematical stock and original row evaluator used as input had SHA-256 `ff992f0f31527a463d5a54c302dadb8c058e197bf9f0bf71442cf49a2bdc7563`; the replay embeds the reviewed definitions and performs no dynamic archived code execution. The claimed size is divisor assignments on the specified 30 charts, not actual distinct integers or the entire original domain. The original seventh still remains unproved.
