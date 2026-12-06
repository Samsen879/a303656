# H91 literal B: factorization and 1,343 independently certified divisor labels

**The literal \(B=S/\gcd(E,S)\) is fully factored, and 1,343 of its divisors are now certified.** There are 93 distinct prime factors. Only 3 and 5 are repeated, both to exponent two. Exact multiplication and trial division certify the factorization. The period-first calculation gives \(H_d=1\) for all 95 prime-power divisors and all 1,321 nontrivial divisors through \(10{,}000\). These add 88 prime orders and 1,301 labels through \(10{,}000\) relative to the previous 42-label union. The total of 1,343 counts each divisor once. **\(H_B\) remains unknown.** The original nine positives, 47 negative gates, and literal \(e=73\) replayed unchanged.

### Exact period and origin controls

For odd \(d\), set \(j=(d-1)/2\). In the quadratic ring defined by \(F(T)=T^2+356T+49284\), take the norm of the adjacent trace difference \(D_{j+1}(T)-D_j(T)\) and strip powers of 2 and 5. This gives the same modulus as using \(L_d=(D_{j+1}-D_j)/(T-2)\), since the norm of \(T-2\) is \(50000\). Every nonidentity \(d\)-th-root trace vanishes on \(L_d\). The two integer gcds then apply the physical period \(T_{gd}-2\) and the literal origin \(F(T_E)\).

For an exact-order test, one can also remove every prime in the period gcd that divides any \(T_{gd/q}-2\) for prime \(q\mid d\). This needs only repeated gcd and exact division. It reduces the number of nonunit period envelopes from **27 to 22** on the prime powers and from **1,029 to 116** through \(10{,}000\). Each remaining envelope still requires the origin read.

- **Mixed order \(533=13\cdot41\).** The period gcd is \(181\cdot44773\). The smaller-order test deletes 181 and leaves the exact-order prime 44773. The frozen origin gives \(F(T_E)\equiv3688\pmod{44773}\). The comparison origin \(E'=E+104S/533\) has the same gcd with \(S\), and \(W(Z_{E'})\equiv23391\cdot44773\pmod{44773^2}\). Its valuation is exactly one.
- **Prime order 61.** At the physical prime 487, both roots \(233,385\) of \(F\) have \(\operatorname{char}(T^2-4)=-1=\operatorname{char}(10)\). Only 233 has the required individual signs \(\operatorname{char}(T+2)=1\) and \(\operatorname{char}(T-2)=\operatorname{char}(10)\). Even that branch misses the frozen address. The comparison origin \(E+28S/61\) hits it and gives \(W\equiv113\cdot487\pmod{487^2}\).

The native torus condition also strengthens the progression test. With \(\chi=(10/p)\) and \(\gamma=(3+\sqrt{10})^{10}\), the actual order \(d\) divides \((p-1)/\gcd(p-1,20g)\) for \(\chi=1\), and \((p+1)/\gcd(p+1,10g)\) for \(\chi=-1\). In particular, \(v_\ell(p-\chi)\ge v_\ell(d)+v_\ell(10g)\) for each odd \(\ell\mid d\). The extra factors on the literal \(B\) come from 3, 5, and 11. These are necessary conditions on the physical prime.


## Independent replay
Compile and run `g++ -O3 -std=c++17 replay.cpp -lgmpxx -lgmp -o replay && ./replay`. The executable independently trial-divides and multiplies the full literal B, computes every exact adjacent-trace norm and both gcds, removes true lower-order support separately, and validates both changed-origin controls. The earlier 42-label union is replayed in [#2382](https://github.com/Samsen879/a303656/pull/2382) and [#2387](https://github.com/Samsen879/a303656/pull/2387). No new tenth or full-B unit certificate is claimed.
