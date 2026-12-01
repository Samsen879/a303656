# Extract oriented Xi clock blocks with exact saturated p² carries

Signed primitive-order extraction with saturated Gaussian gcd recovers the correct carry on true divisor moves. Both targeted literal residual queries are trivial; changed-exponent controls show full depth 44 and 67 carries differ from raw gcd marks. No sixth literal row. Root exact replay passed.

The \(53\) and \(73\) primitive-order tests can now return an **oriented Gaussian factor block and its exact physical \(p^2\) carry**, without factoring the block. The targeted queries returned \(1\) on both literal residuals. Two genuine changed-exponent controls show why taking the raw gcd would give the wrong carry: it captures one copy of the prime, while the full Gaussian factors have norms \(30529^{44}\) and \(1753^{67}\).

The fixed \(\Xi\), its five accepted rows, and the ordinary-height requirement are unchanged. No new literal factor or sixth row was found.

### Signed order extraction and the carry

Write \(z=13+4i\), \(W_\sigma=zT+\sigma\bar z\), and let \(C_\sigma\) be the corresponding literal residual, with \(\sigma=+1\) for \(C_1\) and \(-1\) for \(C_2\). Fix \(p\in\{53,73\}\) and \(p\nmid J\). Compute
\[
 x=(-\sigma T)^J\bmod C_\sigma,\qquad
 d=\gcd(C_\sigma,1+x+\cdots+x^{p-1}).
\]
Saturating \(d\) in \(C_\sigma\) gives the full prime powers \(G\) supported on this query.

For a prime \(q\mid C_\sigma\), the orientation dividing \(W_\sigma\) has \(\bar z/z=-\sigma T\bmod q\). Since \(q\ne p\), the geometric sum vanishes precisely when \(x\) has order \(p\). Thus this query extracts exactly the primes with primitive order \(k_q\mid pJ\) and \(p\mid k_q\). In particular \(v_p(k_q)=1\). The Gaussian gcd \(g=\gcd_{\mathbb Z[i]}(W_\sigma,G)\) has norm exactly \(G\): the two coordinates of \(W_\sigma\) cannot both vanish at any residual prime, so just one orientation occurs. This recovers the correct orientation including the saturated powers.

Every extracted prime is \(1\bmod p\). The digit for the whole block is therefore
\[
 c_p(G)=\frac{G-1}{p}\pmod p.
\]
It can also be recovered from the Gaussian factor. Evaluate \(g\) in the two embeddings \(i\mapsto\pm i_p\bmod p^2\), divide each component by the Teichmüller lift of its base residue, and add the two principal digits. The sum is \(c_p(G)\). **Conjugation swaps the two component digits. Moving a factor between the numerator and denominator reverses the carry sign.** The controls separate those operations.

For an actual allocation with \(\Xi=\bar g_0 f_0\), moving an oriented divisor \(w\mid f_0\) to the other side replaces \((g_0,f_0)\) by \((g_0\bar w,f_0/w)\). This preserves the exact Gaussian product and multiplies \(D\) by \(N(w)\). The reverse move divides \(D\) by \(N(w)\). Thus the carry test composes with genuine divisor moves while retaining the original coordinate formulas. A proposed move still needs the original height and all other readouts.

### Results

| Clock | Literal \(J\) bit length | Saturated gcds in \((C_1,C_2)\) | Exact forbidden carry |
|---:|---:|---:|---|
| 53 | 266 | \((1,1)\) | \(0,10,11,12\) |
| 73 | 265 | \((1,1)\) | \(0,2,5,47\) |

Each query covers \(k_q\mid pJ\), leaving orders outside that family unresolved.

For the genuine changed-exponent controls, the initial Gaussian factors are \(-127-120i\) of norm \(30529\) and \(27-32i\) of norm \(1753\). Their two principal digits are \((34,12)\) at 53 and \((57,40)\) at 73. Lifting the exponent gives exact norm valuations 44 and 67. The raw gcd still has valuation one in each case. The saturated carries are **10** and **2**, both forbidden in the original physical menus. Their reverse-role carries **43** and **71** pass those same exact \(p^2\) menus. These are genuine prime-power factors of changed-exponent norms, used to test the native carry calculation. Neither prime divides either fixed residual.

### Complete standard-library replay

Run `python3 -I -B check.py` in this directory.

```text
literal 53 266 [(1, 1), (1, 1)] [0, 10, 11, 12]
literal 73 265 [(1, 1), (1, 1)] [0, 2, 5, 47]
oriented control 53 30529 (-127, -120) (34, 12, 46)
exact depth 53 44 651 10 43
oriented control 73 1753 (27, -32) (57, 40, 24)
exact depth 73 67 720 2 71
```
