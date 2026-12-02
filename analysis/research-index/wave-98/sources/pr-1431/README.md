# Finite native ordered load certificate through all inert primes ≤65,000

The full frozen inert-prime panel through **65,000** passes the #1428 greedy deletion test. It contains **3,257 primes, 103 active determinant divisors, 221 root addresses, and 102 CRT variables**. Every bucket was certified below one. The greedy product gives a passing-density lower bound of \(0.8290010127154473\ldots\). Grouping independent components improves the certified bound to **\(0.8805958831080356\ldots\)**. Neither calculation enumerates the total CRT modulus. [Frozen H91 plane and Pell evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Sparse load certificate

I enumerated each actual Pell orbit to its first return, retained **every** determinant-root address, and verified the depth-one step, nonzero determinant carry, and first lift modulo \(p^2\) at all 221 addresses. Only two active valuation primes, \(839\) and \(25799\), also occur in the period LCM, both to exponent one. The component graph retains the \(839/45307\) pair, the \(37/37^2\) triple, and the \(25799/51599\) pair.

Write \(\beta_p=p/(p+1)\), and let \(S_p\) be the root addresses modulo the actual order \(T_p\). For a bucket variable \(\ell\), put \(d=\ell^{v_\ell(T_p)}\). Fixing the other period variables fixes \(k\bmod T_p/d\). Thus the maximum fraction of the \(\ell\)-slice on which the factor is active is
\[
c_{p,\ell}=\frac{1}{d}\max_r
 \#\{s\in S_p:s\equiv r\pmod{T_p/d}\}.
\]
The factor’s maximum mean loss is \(\beta_p c_{p,\ell}\) when its valuation prime is private. When the valuation prime is shared, the maximum at a **period variable** is \(c_{p,\ell}\): one can choose the conditioned \(p\)-digit to miss all compatible first lifts, since \(|S_p|<p\). At the shared **valuation variable** \(p\) itself, the maximum mean loss is \(\beta_p\). One first digit survives, and on that digit the remaining tail passes with probability \(\beta_p\).

Summing these one-factor maxima bounds each bucket’s conditional load, even when the maxima cannot be attained together. I repeatedly removed the variable with the least certified load, breaking ties by prime. The largest load used was \(17919839/654156066<0.028\). The ordered-load theorem therefore certifies the product of the 102 multipliers \(1-\text{load}\).

For the stronger bound, the factor scopes split into **92 CRT components**, each with at most three variables. Within a component, the unconditional loss of a factor is exactly \(|S_p|\beta_p/T_p\), including when its first valuation digit is shared. A union bound within each component, followed by CRT multiplication across components, gives the exact rational lower bound
\[
\prod_{\text{components }C}
  \left(1-\sum_{p\in C}\frac{|S_p|p}{T_p(p+1)}\right)
  > 0.88059588.
\]
Here \(p\in C\) indexes the factors belonging to that component. The finite-panel density exists because truncation leaves at most one unresolved index prefix per root address, of density tending to zero. These are lower bounds for the finite panel. Larger primes and integer solvability remain open.

## Pinned replay

I ran this certificate against the frozen evaluator. The hashes fix the complete root-and-lift ledger and the greedy bucket ledger. Run from the [pinned verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


Run `python3 -I -B verify.py` from the artifact directory. The output bounds finite local density only.
