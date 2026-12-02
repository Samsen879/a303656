**For any actual interior-minus body, one signed residue lookup leaves at most one plus29 word and at most one ordinary-height phase to check.** The lookup covers both plus endpoints by exchanging the plus factors. It applies to arbitrary true minus divisors, including internal allocations outside the previous split searches. The unrestricted integer seventh remains open.

### Universal sieve and common-phase lookup

The ordinary-height bound gives \(T=d^2+e^2\le 2V-2A\), where \(V=\lfloor\sqrt{2B^2+25}\rfloor\). This leaves 8,749 plus endpoint words. I tested each word against every local trace image of a free minus pair with \(ab=A\).

| Exact local row added | Plus words remaining |
|---|---:|
| 73 | 6,806 |
| 1181 | 5,247 |
| 29 | 2,239 |
| 5501 | 1,645 |
| 53 | 999 |
| Both large rows and all inert comparisons | 999 |

For a row prime \(p\nmid A\), solve \(z^2-(\pm2-T)z+A^2=0\bmod p\), retaining nonzero squares \(z=a^2\). A noncritical root gives every next digit of the trace. A critical root has a fixed trace modulo \(p^2\), which is tested directly. When \(p\mid A\), the unit-side trace is a square modulo \(p^2\). The additional trace zero, with both coordinates nonunits, is available exactly when \(v_p(A)\ge2\). Exhaustive modular enumeration agreed on the native traces at 29 and 53. The direct comparisons used 23,653 and 171,648 trace tests, respectively. The discriminant method used 70 and 466 candidate lift tests, in addition to its field root calculations.

The **two large primes are individually powerless** as universal blockers. At either one, \(S^2\equiv1\) and \(v_p(A)=1\), so
\[
  2-T=-(d-d^{-1})^2,\qquad -2-T=-(d+d^{-1})^2\pmod p.
\]
Since \(-1\) is a square, at least one expression gives a nonzero unit root. Its lift is regular, and the exact row leaves allowable lifts. The obstruction comes from requiring **the same phase at both primes**.

For an actual body \(a=a_0\,3^k,\ b=b_0\,3^{N-k}\), write the unit coordinate at each large prime as \(x_p3^{\epsilon_p k}\), with \(\epsilon_p=1\) for \(a\) and \(-1\) for \(b\). A plus word contributes at most four unit roots per prime. Raise their residues to the respective signs \(\epsilon_p\) and take the existing quotient \(\psi\) by \(\langle(3,3)\rangle\). A body queries the same quotient at \((x_P^{\epsilon_P},x_Q^{\epsilon_Q})\).

For **each** of the four sign patterns, the 999 words give exactly **7,992 distinct keys**. Each word contributes at most eight keys because simultaneous negation equals phase 646. Equality \(7992=8\cdot999\) proves that **the keys of different words are disjoint**. At a matching key the two phase residues differ by 646 modulo 1292. Ordinary height forces \(\sqrt A/2<a<2\sqrt A\), so at most one of those phases can lie in the physical interval. That phase still needs the original heads, prime-square rows, and inert checks. On literal #2058 body `1462114907`, one lookup returned the same empty mask as **1,290,708** direct word–phase comparisons.

### Exact limit of the independent sieve

All 999 surviving words admit a *rational* minus pair with exact product \(A\), ordinary height, both original Gaussian identities, both heads, every row congruence, and all 42 inert comparisons. The local unit or valuation choices can be combined by CRT, including valuation one at 3 and the dyadic head. If the combined class is \(r\bmod m\), choose denominator \(m+1\) and the first numerator in that class above \((m+1)\sqrt A\). Then \(0<a-\sqrt A<1\), \(b=A/a\), and \(L-2A=(a-b)^2<4\). Every surviving word has height slack at least 80, since \(T\equiv114\bmod128\) and \(2V-2A\equiv66\bmod128\).

The replay verifies one such rational control at plus word `464788992`, with height floor `15746` on the scale of 10000. This identifies the missing condition precisely: the local tests and real height allow the rational pair, while an actual \(D=1\) target requires an integer divisor of \(A\). The minus-endpoint branch still uses a separate plus-interior join. The local trace classifier applies there with \(A,T\) replaced by \(S,L\), retaining the appropriate dyadic test.



Extract the exact N6 archive from [#2140](https://github.com/Samsen879/a303656/pull/2140), SHA-256 `f5697570fac980f7df906f2a6ade68ce2856706672cdaa3265929ae29413d6b0`. Check `sha256sum -c SHA256SUMS.txt` in its `n6` directory, then run `python3 -B -u /absolute/path/to/verify.py` from there. The survivor ledger SHA-256 is `034307c4b89e3e48552d8bb30d677e723a4bda8fb5aa11be8968fdee7747ba4c`.
