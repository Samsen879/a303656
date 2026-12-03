# H91: exact locked-clock coverage and a finite-cover criterion

Use the original \(V=W/Q\), \(Q=1621C^2\), and locked clock \(t=t_0+T_0u\), \(u\ge0\), of [#3348](https://github.com/Samsen879/a303656/pull/3348). At primes 5399 and 10531, respectively, the tame periods are 2699 and 2633, both primes are inert in \(\mathbb Q(\sqrt{11})\), and neither divides \(Q\). The replay finds all two labels at each prime and the actual unit slope at each first child.

**Exact density.** Each individual label has one Hensel center, by the primitive unit step at depth one. Conditional on that label, exact depth \(k\ge1\) occupies \(p-1\) residues modulo \(p^k\). Summing odd depths yields \(p/(p+1)\) conditionally. The moduli \(2699\cdot5399\) and \(2633\cdot10531\) are coprime, so the two finite-depth sections are exactly independent; this remains true after arbitrarily deep truncation, whose discarded mass tends to zero by the single-center tail. The individual densities are \(5399/7287300\) and \(10531/13865378\), the overlap is \(56856869/101041169099400\), and the union is
\[
151544875253/101041169099400.
\]
This is about 0.1499833% of the original locked clock, not a density of conjecture exceptions.

**Any finite inert panel.** Let \(d_p\) be the unit's tame order on the locked clock and \(h_p\) the first nonzero valuation of its unipotent step. Put \(D=\operatorname{lcm}d_p\), \(H_p=h_p+v_p(D)\), \(c_p=v_p(Q)\). On any address \(a\bmod D\), a depth less than \(H_p\) is fixed, and its cofactor parity is shifted by \(c_p\). If the initial depth reaches \(H_p\), the adjustable case has depth \(H_p+v_p(j-\kappa_p)\) on \(u=a+Dj\), by the simple-root slope from #3348. At the derivative-exception primes the native read is a unit, as checked in the replay. A possible center contributes zero density and is not needed to find a survivor. The even cofactor weight of a fixed-depth row is 1 or 0. An adjustable row has even weight \(p/(p+1)\) if \(H_p-c_p\) is even, and \(1/(p+1)\) otherwise. Conditioned on \(a\), the adjustable digits are at distinct primes, so their even weights multiply by finite CRT and a vanishing-tail limit. Averaging these products over \(a\bmod D\) gives the exact panel survival density. Every positive-weight address has an actual infinite surviving progression: choose one finite even valuation in each adjustable row and impose those finite prime-power conditions by CRT. Hence the panel covers the entire clock iff every address has a forced odd row.

**Ancestor reduction.** Mark \(p\) when some reachable tame label forces odd cofactor depth below \(h_p\). Draw an edge \(p\to r\) when \(p\mid d_r\). For odd panel primes each edge increases prime size, since the tame order divides \(r-(250/r)\), and the small exceptional reads are fixed units. Keep all marked rows and all their ancestors. Given a surviving core progression fix only digits required by its tame addresses and chosen even reads. Restore discarded rows in increasing prime size: none is marked and the row's own prime digits have not been constrained by any core address (otherwise it is an ancestor) nor by a previously restored smaller row. It therefore has an even choice on its induced tame address. This inductively gives an actual full-panel survivor. Conversely a cover by the core is already a cover by the full panel. The replay verifies a native 25799 → 51599 countercontrol to ignoring a smaller shared digit.

The exact integer factorization support of \(ST_0\) yields no marked inert row: for \(\mathbb Q(\sqrt{11})\) there are **51** inert primes dividing \(S\) and seven dividing \(T_0\). The replay checks all their native unit reads except the three depth-two contents that cancel in \(Q\). Thus any finite cover requires a marked inert prime outside \(ST_0\) with \(h_p>1\), which implies the necessary Pell–Wieferich congruence \(\gamma^{p-(250/p)}=1\bmod p^2\) because the locked exponent step \(ST_0\) is a unit at \(p\). The congruence alone is insufficient; a reached odd frozen phase is required.

The replay also certifies a signed local surviving progression where both new valuations are two and the normalized cofactor has the displayed positive-modulus local norm coordinates, with original orientation after restoring content. The global integer norm and tenth witness are still open.

Use the hash-pinned `h91_first_joint_odd_veto.py` from [#3208](https://github.com/Samsen879/a303656/pull/3208):
```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B verify.py "$PINNED_NATIVE_SOURCE" | cmp EXPECTED.txt -
```
