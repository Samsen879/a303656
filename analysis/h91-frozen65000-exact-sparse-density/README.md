# Exact full inert-panel density through 65,000 by sparse rational CRT joins

The exact joint survival density for the frozen H91 \(+25\) panel of **all inert primes through \(65{,}000\)** is
\[
\boxed{0.88060599607096209026327511598506\ldots}
\]
The reduced rational has 639 digits in both its numerator and denominator. The replay below prints it exactly. Its SHA-256, taken over the ASCII string `numerator/denominator` without a trailing newline, is `6eeef50ff9767ee43d0ac9e911db802ef0e0e5654505314015ccd7198b25274f`. [Frozen H91 evaluator](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py)

## Exact contraction

The replay recovered all **103 active primes and 221 root addresses** among 3,257 inert primes. It verified the depth-one transverse carry and first lift at every address, reproducing #1431’s complete root-ledger hash.

Let \(T_p\) be the actual period, \(S_p\) its root addresses, \([s:T]\) the indicator of \(k\equiv s\bmod T\), and \(\beta_p=p/(p+1)\). If the valuation prime \(p\) is absent from the period LCM, its factor after integrating the tail is
\[
1-\beta_p\sum_{s\in S_p}[s:T_p].
\]
For the two shared valuation primes \(839,25799\), the LCM contains \(p\) to exponent one. Let \(\sigma_{p,s}\) denote the first lift in the absolute digit \(k\bmod p\). The exact factor is then
\[
1-\sum_{s\in S_p}[s:T_p]
+\beta_p\sum_{s\in S_p}[s:T_p][\sigma_{p,s}:p].
\]
On an active address, a mismatched digit has odd determinant valuation one. A matched digit leaves a tail that passes with probability \(\beta_p\). This extra term retains the coupling to any other factor that reads \(k\bmod p\).

In each of the 92 components, I multiplied these sparse signed congruence lists by generalized CRT. Incompatible terms vanish, and identical congruences combine. A remaining term \(c[a:m]\) averages to \(c/m\). The exact answer is the product of these 92 rational component averages, since their prime-power scopes are disjoint. The tail integration gives natural density by periodic truncation: the unresolved mass tends to zero, with at most one unresolved prefix per root address.

| Contraction measure | Count |
|---|---:|
| Dense separator entries, summed across components | 379,283,430 |
| Largest dense component | 332,781,301 |
| Sparse CRT join attempts across all components | 423 |
| Incompatible joins | 50 |
| Maximum live terms in any component | 19 |

The largest dense component is the \(25799/51599\) pair. Its 19-term contraction gives \(2860809947697/2861919188600\). The \(839/45307\) pair and the \(37/37^2\) triple reproduce their earlier exact densities. All components use the same congruence representation.

## Pinned replay

Run from the [frozen verifier directory at commit `97e535952ed09c24a4bb191fce80ea26f3c8bb20`](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


Run the standalone verifier in this directory. The exact density pertains only to this finite local panel.
