# Direct 5483 odd-valuation gate inside both frozen first-48 families

I found an additional **literal \(+25\) exclusion** inside both frozen first-48 trace families. In each family, \(5483\) divides the \(+25\) target to valuation exactly one on a relative density of **\(4/5483\)**. The nine positive identities, all 47 protected negative controls, and the actual \(e=73\) residue still hold there. This excludes a positive-density subfamily and leaves the tenth positive witness open.

### Exact exclusion inside the first-48 classes

Use \(Z=Z_k\) from the original Pell orbit and write
\[
t=500Z^4+180Z^2,\qquad W=(t+25)/5=100Z^4+36Z^2+5.
\]
Use \(K,T,K_0,A\) from the pinned first-48 certificate. Its two families are the point progression \(k=K+Tu\) and the sparse progression \(k=K_0+Au\) with 22 banned digits in \(u\). [Pinned first-48 certificate](https://github.com/Samsen879/a303656/tree/76ae17fcfac7ba2e1adc0d40319296216/analysis/h91-frozen-first48-trace-simultaneous)

At \(p=5483\equiv3\bmod4\), the actual period of \(\beta^{2M}\bmod p\) is \(2741\). The complete root-address set for \(W\) is \(\{2,2610\}\). Both first-48 families reach both addresses. On the indicated class \(u=u_0+2741v\), the last column gives the unique digit for which \(p^2\mid W\).

| Family | Address mod 2741 | \(u_0\) | \(W/p\bmod p\) | Banned \(v\bmod p\) |
|---|---:|---:|---|---:|
| \(K+Tu\) | 2 | 2695 | \(4895+491v\) | 4468 |
| \(K+Tu\) | 2610 | 1790 | \(2806+4992v\) | 3903 |
| \(K_0+Au\) | 2 | 274 | \(2678+152v\) | 1786 |
| \(K_0+Au\) | 2610 | 2671 | \(4936+5331v\) | 3784 |

The order-\(2741\) step is \(1\bmod p\). Its powers modulo \(p^2\) are affine in the lift digit, which proves the table for every \(v\) from two evaluations per row. Since 5483 is inert in the Gaussian integers and does not divide 5, every nonbanned digit excludes the actual integer \(t+25\) as a sum of two squares. The exact relative density of this valuation-one certificate is
\[
\frac{2(5483-1)}{2741\cdot5483}=\frac4{5483}.
\]
For the sparse family, \(2741\cdot5483\) is coprime to all 22 existing ban primes, so the same relative density holds after imposing all those bans by CRT.

For example, \(k=K_0+274A\) passes all 22 old bans and has \(W\equiv5483\cdot2678\bmod5483^2\). A matched control is \(k=K_0+4895700A\). It also passes the old bans, but has **valuation two** at 5483, with \(W/5483^2\equiv4491\bmod5483\). This second index passes the 5483 parity test. Its \(+25\) representability remains undetermined.

### What the actual \(e=73\) certificate contributes

On the original progression,
\[
10W+23=2t+73\equiv4259\cdot4017\pmod{4259^2}.
\]
This protection remains exact on every new subclass. In addition, it gives \(W\equiv2979\bmod4259\), a quadratic nonresidue. For the Gram trace term \(N_j\), put \(S=10Z^2+1\). Then
\[
4N_j=(2j+S)^2-W.
\]
So **4259 divides no \(N_j\)** at any frozen index, even beyond the first 48. The \(e=73\) prime therefore protects the original negative control but cannot supply a trace veto. The 5483 calculation acts directly on the \(+25\) target.

There is also a reusable obstruction to a uniform formula. Parametrize either first-48 progression by its Pell power variable over \(\mathbb Q(\sqrt{10})\). A pair of fixed rational functions giving a \(+25\) norm identity on infinitely many indices would give an identity of rational functions. It could then be specialized at a valuation-one index outside its finitely many poles. This is impossible: 5483 splits in \(\mathbb Q(\sqrt{10})\), so specialization at either place above 5483 lands in \(\mathbb Q_{5483}\), where a nonzero sum of two squares has even valuation. This rules out a uniform rational-function construction on either full progression. It leaves individual integer witnesses and recipes on narrower progressions open.

### Replay

I reran the original verifier and obtained `PASS: 9 integer identities +47 coprime negative blocks`. The first-48 verifier also passed. Their raw SHA-256 digests are:

```text
#213   17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06
#1436  ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd
```

Run this incremental checker with the pinned #1436 `verify.py`. The original 9+47 verifier is independently runnable. [Pinned original verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned #1436 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0d40319296216/analysis/h91-frozen-first48-trace-simultaneous/verify.py)


Run `python -I -B gate5483.py` beside the byte-exact pinned #1436 `verify.py`. Root verified SHA and replayed the first-48 certificate, all four affine packets, and native odd/even control. No tenth positive or all-prime density.
