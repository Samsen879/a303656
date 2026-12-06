**The order-parity sieve gives a certified saving on the marked-prime contribution, but it does not pay the \(s=67\) even-core allowance.** There is also a cofactor obstruction at the same scale as that allowance. Retained split primes force more than **0.7682447236%** of the actual smooth core energy onto even-base-3 cores, even if the omitted prime that marks a conductor has odd base-3 order.

At the current **714,049,643-tick** core envelope, this forced fraction corresponds to **5,485,648 ticks**, already above the sufficient allowance of **5,477,880**. This comparison concerns saturation of the envelope. It gives a relative lower bound for the actual energy and places no absolute lower bound of 5.48 million ticks on that energy.

### Effective parity packing at the order cuts

For \(t\ge10^6\), consider primes with \(2^\nu\mid\operatorname{ord}_p3\) and \(\operatorname{ord}_p3\le t\). Their log mass is bounded by the sum of \(\log\Phi_n(3)\) over \(2^\nu\mid n\), \(n\le t\), since a prime of exact order \(n\) divides \(\Phi_n(3)\). The bound
\[
\sum_{\substack{m\le x\\m\ {\rm odd}}}\phi(m)
 \le \frac{2x^2}{\pi^2}+x\left(\frac{\log x}{2}+\frac54\right)
\]
follows by Möbius inversion using \(\sum_{a\le y,\ a\ {\rm odd}}a=\lfloor(y+1)/2\rfloor^2\). Summing over the exact \(2\)-adic valuations of \(n\), and using the cyclotomic error \(3/4\) per factor, gives the effective coefficients in the table.

For \(\nu=1\), the tagged primes are in classes \(1,5,7\bmod12\). The remaining class \(11\bmod12\) has odd base-3 order by the quadratic character and \(v_2(p-1)=1\). For \(\nu\ge2\), the primes lie in \(1\bmod 2^\nu\). With AP density \(d_\nu\) and \(\ell_\nu=d_\nu-10^{-4},\ b_\nu=d_\nu+10^{-4}\), BMOR and Abel summation therefore bound the tagged reciprocal mass by
\[
\sum_{\substack{p>Z,\ 2^\nu\mid\operatorname{ord}_p3\\
                  \operatorname{ord}_p a\le t}}\frac1{p-1}
 \le \frac{Z}{Z-1}\frac{b_\nu}{\log Z}
           \log\!\left(1+\frac{A_{a,\nu}t^2}{\ell_\nu Z}\right).
\]
For \(a=3\) use the parity cyclotomic coefficient. For \(a=5\) use the complete \(49/100\) coefficient together with the same AP restriction on the **same prime**. [BMOR, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

I integrated these bounds from the actual order cuts \(57500^2\) and \(52200^2\), retaining the complete excluded-low, \(5\)-free cofactor factor \(12/37\). The numbers are upward ticks for the two order terms of the prime union on tagged omitted first powers.

| Divisibility of marked base-3 order | \(A_{3,\nu}\) | Base-3 order term | Base-5 order term |
|---|---:|---:|---:|
| \(2\mid\operatorname{ord}_p3\) | 0.111403 | 140,461,723 | 269,740,655 |
| \(4\mid\operatorname{ord}_p3\) | 0.055746 | 77,986,534 | 227,275,995 |
| \(8\mid\operatorname{ord}_p3\) | 0.027918 | 39,046,523 | 165,734,722 |
| \(16\mid\operatorname{ord}_p3\) | 0.014004 | 19,576,522 | 116,769,486 |

The base-5 column shows the limit of this particular sieve. The AP restriction survives on the shared marked prime, but it supplies no corresponding saving in the base-5 cyclotomic order pack. These charges also leave the \(p^{-1}\) term and omitted higher powers to be paid. (complete cofactor envelope from the coupled invoice, #2233)

There is a small unconditional lower supply of marked even primes as well. In \((Z,2Z]\), class \(7\bmod12\) has log mass greater than \(0.2499Z\). Both selected lists together spend less than \(0.1699Z\), so their complement contains more than \(0.08Z\) of log mass in that class. These primes have even base-3 order and lie above the relevant retained order cuts. Using \(\rho(p)\ge1/p\) yields only \(0.02/(Z\log(2Z))\) as a collision-energy lower bound. This illustrates the gap between an effective log-mass statement and the energy estimate the invoice needs.

### A full-cofactor obstruction

Let \(U\) be the actual \(5\)-free smooth omitted core energy \(\sum_d\rho(d)/d\), or its literal-prefix version. Let \(U_{\rm even}\) restrict this sum to \(\operatorname{ord}_d3\) even. Take the finite set \(\mathcal A\) of split primes \(p\le10^5\), excluding \(5\), with even base-3 order. All 3,983 such primes are admissible retained high cofactors at the tested cutoff.

An odd-order core \(d\) is coprime to every prime in \(\mathcal A\). For each \(r>1\) supported on \(\mathcal A\), \(dr\) is a smooth omitted even core. Marginalizing the same label distribution from \(dr\) to \(d\) and applying Cauchy–Schwarz gives
\[
\rho(dr)\ge\frac{\rho(d)}r.
\]
The pairs \((d,r)\) give distinct conductors because factorization recovers the \(\mathcal A\)-part. Summing **all powers** of the retained markers gives
\[
\boxed{\displaystyle
U_{\rm even}\ge
\left(1-\prod_{p\in\mathcal A}(1-p^{-2})\right)U
> \frac{7682447236}{10^{12}}\,U .}
\]
This argument uses the entire mixed cofactor support. It applies to the literal prefix as well as the eventual law. It changes neither the adaptive weight nor the prefix and endpoint payments in the coupled invoice.

Consequently the 5,477,880-tick even-core criterion would itself imply \(U^\#<713,038,415\), with \(U^\#=10^{18}fVU\). The earlier safe receipt for \(U^\#\) was 714,049,643. A sieve confined to the order parity of the omitted marked prime cannot certify the even-core criterion at that receipt.

For a native control, take the previously certified omitted prime \(p=43811017175060311549\), with odd orders \(3q,q\), \(q=3650918097921692629>10^{14}\). The entire tower \(17^jp\), \(j\ge1\), consists of actual smooth omitted even cores. Both bases have full unit order at every \(17^j\). Their clocks are coprime to the two clocks at \(p\), so the eventual collision factors exactly on this tower. Its reciprocal-weighted energy relative to \(\rho(p)/p\) is \(4097/1179648\). This is one explicit retained-cofactor contribution even when the marked prime carries **no** even clock.

The useful remaining target is an upper bound on the **coefficient-weighted conditional collision of these mixed cores**, as opposed to their total even mass. The estimates above do not provide that bound, and \(s=67\) remains open.


Replay the exact enclosure and retained-marker product with `python3 -I -B check.py`. No claim of an absolute lower tick bound for the actual energy or of an s=67 theorem.
