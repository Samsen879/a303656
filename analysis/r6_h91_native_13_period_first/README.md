# H91: period-first native certificate for six new order labels

**The literal H91 calculation certifies \(H_{5{,}824{,}975}=1\)** for \(5{,}824{,}975=25\cdot13\cdot17{,}923\mid B\). This adds six order labels to the certified \(44{,}359{,}425\) lattice. The exact covered set is the union of the divisors of those two integers. It has \(12+36-6=42\) elements. Mixed divisors outside that union and \(H_B\) remain unresolved. The nine positives, 47 negative gates, and literal \(e=73\) replayed unchanged.

### Period-first certificate

Write \(\gamma=39480499+2496966\sqrt{250}\), \(\beta=\gamma^2\), \(T_j=\beta^j+\beta^{-j}\), and \(g=\gcd(E,S)=600836544\). Thus \(F(T_E)=10000W(Z_E)\) for \(F(T)=T^2+356T+49284\). Let \(\Psi_d\) be the primitive trace polynomial defined by
\[
\Phi_d(U)=U^{\varphi(d)/2}\Psi_d(U+U^{-1}).
\]

If \(p\mid\gcd(Z_{gm},W(Z_E))\), then \(p\nmid10\) and \(\beta^g\) has exact order \(d\mid m\) in the appropriate finite field. Since \(E/g\) is a unit modulo \(B\), \(\beta^E\) also has order \(d\). Therefore \(p\) divides the norm of \(\Psi_d\) in \(\mathbb Z[T]/(F)\) and \(T_{gd}-2\). It also divides \(F(T_E)\). The two exact gcds below successively impose these conditions. \(N_d\) is the primitive trace norm stripped of powers of 2 and 5.

| New order \(d\) | Bits of \(N_d\) | \(A_d=\gcd(N_d,T_{gd}-2)\) | \(\gcd(A_d,F(T_E))\) |
|---:|---:|---:|---:|
| 13 | 94 | 181 | 1 |
| 65 | 375 | 1 | 1 |
| 325 | 1,871 | 1 | 1 |
| 232,999 | 1,676,297 | 1 | 1 |
| 1,164,995 | 6,705,186 | 1 | 1 |
| 5,824,975 | 33,525,930 | 1 | 1 |

Five orders close using the physical period alone. Only modulus 181 needs the literal origin. This route uses neither a cyclic inverse nor a second-trace comparison on the new labels. The largest modulus is 33,525,930 bits. The verified P5 equivalence gives scalar membership \(10000\in J_{5{,}824{,}975}\), with explicit two-trace coefficients still uncomputed.

**Exact origin control.** At 181, \((T_g,T_{13g},T_E)=(117,2,117)\) and \(F(T_E)=7\), so \(26\cdot7-181=1\) closes the remaining gcd. The six reciprocal traces at exponents \(1,\ldots,6\) of \(\beta^g\) are \(117,112,136,53,92,32\). Only \(92\) is a root of \(F\). Thus among comparison origins \(E'\) with \(\gcd(E',S)=g\), the order-13 sector contains 181 exactly when \(E'/g\equiv\pm5\pmod{13}\). The frozen origin has \(E/g\equiv-1\). The deliberately changed origin \(E'=E+6S/13\) has \(E'/g\equiv5\) and \(W(Z_{E'})\equiv176\cdot181\pmod{181^2}\). This is a genuine valuation-one failure for the comparison origin.



## Root's independent replay

Compile and run:
```sh
g++ -O3 -std=c++17 replay.cpp -lgmpxx -lgmp -o replay
./replay
```

The new proof does not require explicitly computing the two-trace coefficients. The replay takes each large period gcd first, then evaluates the literal E only on its (mostly trivial) surviving modulus. The six sectors are built recursively in the exact trace quotient. For a prime p not dividing q, evaluate the quotient of Ψ_q(D_p(T)) by Ψ_q(T); for p dividing q, use Ψ_{pq}(T)=Ψ_q(D_p(T)) instead. This is an alternative to constructing and dividing the producer's dense polynomials. It verifies the exact origin-change countercontrol and independently enumerates the 42-label union with [#2382](https://github.com/Samsen879/a303656/pull/2382).
