**The opposite-boundary search excludes a seventh row in a family of \(38{,}654{,}705{,}664\) divisor-part assignments.** Here the minus divisor \(a\) is prime to \(3\) and has \(v_2(a)=1\), while the plus phase is interior. This is disjoint from the preceding plus-boundary search. The new sieve puts the dyadic head directly into a multiplicative quotient, so the join no longer branches on phase parity. No seventh was found.

### The dyadic head becomes a multiplicative character

Write \(a b=A\), \(d e=S\), \(L=a^2+b^2\), and \(2U=L+d^2+e^2\). For a \(3\)-free plus part \(f\mid S_0=S/3^{22610}\), put \(d=f3^k\). Here \(S\equiv25\pmod{128}\). At \(k=0\), the plus contribution modulo \(128\) is \(114\) if \(\chi_2(f)=(2/f)=1\), and \(50\) if \(\chi_2(f)=-1\). Each phase increment adds \(64\bmod128\). Consequently the head \(2U\equiv54\pmod{128}\) requires \(L\bmod128\in\{4,68\}\), and fixes
\[
(-1)^k=\delta\,\chi_2(f),\qquad
\delta=\begin{cases}-1&L\equiv4\pmod{128},\\+1&L\equiv68\pmod{128}.\end{cases}
\]

At any physical row prime \(p\), \(S\) is a unit. A base-row hit has \(w=d^2\bmod p\) a nonzero square satisfying \(w^2-(\pm2-L)w+S^2=0\). Since \(9\) has order \(2\ell_p\), raising to \(\ell_p\) gives the quotient target
\[
\underbrace{\chi_2(f)\,f^{2\ell_p}}_{\text{multiplicative in }f}
   =\delta\,w^{\ell_p}\pmod p.
\]
The test is exact for the coset of phases with the required head parity. Across rows, the \(\ell_p\) are pairwise coprime, so compatible quotient reads give a common unrestricted phase by CRT. Actual height and prime-square carries still require literal checks. The same construction works for any fixed minus-boundary divisor and any stock of plus factors prime to the row primes.

### Complete scoped result

The fixed minus backbone is \(2\) times atoms numbered \(17,27\) through \(69\), and \(71\) through \(74\), using zero-based indices in the pinned stock. I varied the full exponents of the row-prime-coprime atoms numbered \(1\) through \(16\). On the plus side I used all mixed-radix assignments of the 21 original blocks.

| Check | Count |
|---|---:|
| Minus parts before filtering | 12,288 |
| In the necessary one-axis height window | 384 |
| Pass the dyadic exclusion | 186 |
| Have nonempty base target sets at all seven primes | 17 |
| Also pass the exact lower bound on height from the other axis | 14 |
| Plus part assignments per retained minus part | 3,145,728 |
| Joint quotient keys at \(956353,5301533\) | 76 |
| Matches to those joint keys | **0** |

The final join used half-products of sizes \(3072\) and \(1024\). The absence of even a joint quotient match excludes every seventh-row integer in this family. The 21-block stock can contain composite blocks, so internal splits of its blocks remain outside the certificate.

For exact controls, I repeated the join with \(956353\) alone. It returned 4,920 quotient records and 12 actual height-and-head integers up to plus reciprocity. All 12 pass that physical prime-square row. Both original Gaussian products, all seven physical rows and all 42 inert conditions were checked. These two controls use the **same minus part**. Addresses are `(minus code, left plus code, right plus code, plus phase)`.

| \(U\bmod2^{32}\) | Address | Physical rows | Inert failures \((p,\text{label})\) |
|---:|---|---|---|
| 4051297883 | `(43251087,451,544,2266)` | \(956353\) | None |
| 109384795 | `(43251087,739,548,1450)` | \(73,53,956353\) | \((11,1),(11,5)\) |

### Offline replay

Run `python3 verify.py`. The bundled frozen stock and evaluators are pinned by SHA-256 in the replay.
