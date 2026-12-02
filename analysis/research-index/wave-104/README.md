# A303656 audit · Wave 104

The priority evidence for #367, #356, #693 and #765–774 retains its existing scope. The #1464 verified true-integer limsup caps remain \(224883760290295/10^{18}\) overall and \(227576254883171/10^{18}\) for each fixed mod-216 slice.

## #1458 · Literal labels, exact scale and rank two

The replay reconstructed the original #765 exponent pairs, using its \(V=W\), \(R=(P+1)/2\) and \(C-WR=U\). These were compared with the original source and the literal #946 native height. [Pinned #1458](https://github.com/Samsen879/a303656/tree/e9fdd94158217e6c3b4e8e29bab6b72833c47d30/analysis/a303656-native-three-tag-two-inert-rank-obstruction) · [Pinned #765 verifier](https://github.com/Samsen879/a303656/blob/969d79bab53340ed6aaf46f2904207ccda1ddc07/analysis/r12-marked-original-integer-triple-diagonal-construction/verify.py) · [Pinned #946 verifier](https://github.com/Samsen879/a303656/blob/a00e15153d5f370481bbe458adb46bebf46f59b8/analysis/native-marked-bottom-height-strip/verify.py)

| Label | Exponent of 3 | Exponent of 5 |
|---|---:|---:|
| \(H\) | 20186395111860173428050 | 20186395111860173428050 |
| \(h_1\) | 20186395021793936303550 | 696150 |
| \(h_2\) | 20186395021793935607400 | 156026934841050 |

For \(Q=103\cdot131\cdot151,\ P=127Q,\ G=72P^2,\ D=16Q^2\), the target is \(n=H+GD\mu\) and \(R_i=(n-h_i)/G\). Each prime dividing \(3P\) is inert in \(\mathbb Z[i]\), so \(G\mid N(Z_i)\) forces both coordinates divisible by \(3P\) with the requisite multiplicities. The remaining norm is divisible by 8. Its coordinates are even and, after halving, have the same parity. This is exact divisibility by \(2(1+i)\). Hence \(Z_i=6P(1+i)z_i\) gives a bijection of integer representations, with the converse by norm multiplicativity. The same scaling transforms rational representations and has determinant \(G\).

| \(p\) | \(R_0,R_1,R_2\bmod p\) | \(R_2/R_1\bmod p\) | Character | Admitted directions |
|---|---|---:|---:|---:|
| 103 | \(0,94,20\) | 55 | \(+1\) | 52 |
| 131 | \(0,130,39\) | 92 | \(-1\) | 66 |
| 151 | \(0,60,72\) | 122 | \(-1\) | 76 |

For inert \(p\), the rational valuation of \(a^2+b^2\) is twice the minimum coordinate valuation. Thus \(p^2\mid R_0\) gives \(z_0\bmod p=0\), and \(R_1,R_2\) units give well-defined nonzero reductions. If the normalized determinant vanished, \(z_2=\lambda z_1\bmod p\) would make the norm ratio a square. The exhaustive finite-coordinate cross-check confirmed that 103 permits a zero determinant and 131 and 151 exclude it for every pair. Consequently the **normalized determinant has valuation 0 at 131 and 151 and the original-scale determinant has valuation exactly 2 at both**. The non-square ratio also forces both real and imaginary parts of \(z_2/z_1\) to be units there. The finite slopes are therefore counted by the character of \(1+s^2\). The rank obstruction applies to every rational affine-line representation on the literal labels.

For \(\mu_k=(2+Lk)^2+179^2\), where \(L=\operatorname{lcm}(64,27,103,127,131,151)\) and \(0\le k<2^{100}\), the endpoint is represented by \(z_0=4Q(2+Lk+179i)\). The six reads stay \(16,2,0,73,0,0\), and \(0<GD\mu_k<2^{512}<H\). The native-small integer collinear control at target 36 independently agrees with the literal remainders \(2,10,26\).

## #1461 · Local minima and exact fixed-ratio integrality

With \(\rho=R_2/R_1\), a rational direction \(w=z_2/z_1=\lambda(u+iv)\), \(\gcd(u,v)=1\), exists in the stated direction exactly when \(\rho/d\) is a rational square, where \(d\) is the squarefree part of \(u^2+v^2\). Constructing rational coordinates from such a ratio still requires the first norm. The two actual endpoints \(\mu_0=32045\) and \(\mu_1=199924424027428862852141\) have the same 2-adic and odd inert reads. At 5 their ratio types differ. [Pinned #1461](https://github.com/Samsen879/a303656/tree/0e5b4abd2cee5b091ae5608b0e61caf5e218e702/analysis/a303656-native-three-tag-gaussian-slope-height)

| Endpoint | Direction minimum, 2/5/131/151 | With 103 | Defect minimum, 2/5/131/151 | With 103 |
|---|---:|---:|---:|---:|
| \(\mu_0\) | \(1405=6^2+37^2\) | 1405 | 105 | 1345 |
| \(\mu_1\) | \(157=6^2+11^2\) | \(373=7^2+18^2\) | 1 | 321 |

The independent enumeration used squarefree norms of small coordinate pairs and exact residue sets. It also enumerated all smaller positive defects. The outputs are exact minima for the specified local conditions. For direction, \(R_1,R_2\equiv20,9\bmod64\) give \(v_2(\rho)=-2\) and \(4\rho\equiv5\bmod8\). At \(\mu_0\), the reads \((5,9)\bmod25\) give odd ratio valuation and square leading unit at 5. At \(\mu_1\), \((19,23)\) gives unit ratio \(2\bmod5\). Both sets have inert ratio characters \(+,-,-\) at 103, 131 and 151. These valuation and unit conditions characterize the local squares of \(\rho/d\).

For a primitive fraction \((a+ib)/c\), at 2 primitivity and \(v_2(\rho)=-2\) force \(v_2(c)=1\). Then \(E=c^2(\rho-1)\equiv1\bmod8\). At 5, \(v_5(E)\) has parity odd/even at \(\mu_0/\mu_1\), respectively, with square leading unit in both. At the three inert primes \(c\) is a unit, so \(E\) has the characters of \(\rho-1\), namely \(-,+,+\). For a given fraction let \(g_0=\gcd_{\mathbb Z[i]}(c,a+ib)\). Euclid's lemma on the coprime reduced Gaussian numerator and denominator gives \(c/g_0\mid z_1\) exactly when \(wz_1\) is integral. Taking norms gives the required divisibility of \(R_1\) and the remaining integral norm criterion. The fraction \((3+4i)/5\) misses every integer norm-1 orientation and sends \(2-i\) to \(2+i\) at norm 5.

## #1467 · Conditional denominator formula, actual defect bound and gap

Assume both early remainders are integral Gaussian norms, put \(g=\gcd(R_1,R_2)\) and \(\Delta=R_2-R_1>0\), and write \(R_1/g=ds^2\) with squarefree \(d\). The exact minimum over integral orientations is
\[
c_{\min}=ds=\sqrt{(R_1/g)d},\qquad E_{\min}=(\Delta/g)d.
\]
The same orientation attains both because \(E=c^2\Delta/R_1>0\). [Pinned #1467](https://github.com/Samsen879/a303656/tree/59e600e0dc59624af7174d6e5dcb80d107b20300/analysis/a303656-native-gaussian-minimal-denominator)

- At a split prime let \(A=v_p(R_1)\), \(B=v_p(R_2)\). Subtracting the exponents assigned to one chosen Gaussian factor gives an integer deficit \(t\) anywhere in \([-B,A]\). The other deficit is \(A-B-t\). A rational denominator must clear both, giving exponent \(\max(0,t,A-B-t)\). This attains \(\lceil(A-B)_+/2\rceil\), and taking \(t\) from a minimizing position toward \(A\) takes every allowed value through **\(A\)**. This proves the exact split maximum as well as the minimum.
- At an inert prime the norm valuations are even and the denominator exponent is fixed at \((A-B)_+/2\). At \(2\), the norm valuations themselves are the Gaussian \(1+i\) valuations. A rational \(2\) clears two Gaussian layers, so the exponent is fixed at \(\lceil(A-B)_+/2\rceil\), including an odd deficit. Gaussian factorizations let all local choices be made simultaneously. The independent verifier exhausted all integer orientations of 2,916 ordered pairs of represented norms up to 128, checking the formula and each permitted prime exponent range.
- The literal nonzero valuation pairs for primes through 10,000 are \((2,2,0),(5,1,0),(13,1,1),(29,1,0)\). The corresponding part of the minimum denominator is 290. The common 13 cancels and the 2-adic exponent drops by one, giving \(c_{\min}\le R_1/26\).
- The independent GMP computation expanded the four short moduli \(3^U\pm1,5^U\pm1\) and reproduced the full extraction pairs \((52,13),(290,1),(116,1),(26,13)\), in that order. It also computed the **full** \(S=\gcd(3^U-1,\Delta)\), rather than only checking the supplied divisor. Dividing by 13 gives exactly the pinned 908-bit \(F\). The gcd \(\gcd(S,R_1)=13\) proves \(F\mid\Delta/g\). Independently, \(9\cdot751\mid\Delta/g\) and is coprime to \(F\). Because \(R_1/g\) has valuation one at both 5 and 29, \(c^2/(R_1/g)\) is divisible by \(5\cdot29\). Thus \(Z=5\cdot29\cdot9\cdot751\,F\mid E\). The first positive multiplier consistent with all retained local conditions is 47. Hence \(E\ge47Z\), a **933-bit necessary lower bound**. This is the minimum for these necessary gates, and its attainment by an actual ratio is open.
- The literal exponent comparisons give \(5^C/(2G)<R_1<2\cdot5^C/G\) and \(0<\Delta<3^{K+U}/G\). Applying the exact 80-term independent outward logarithm enclosure to the resulting real lower and upper bounds gives the binary exponent brackets **7438339405218720462491** and **46871357944725056243735**. The floor of the difference between the **real bounds'** logarithms is exactly **39433018539506335781242**. This gap measures the certificate, while the actual \(c_{\min}\) remains unknown.

Neither early norm at the literal native target \(\mu=32045\) was decided. The short modulus extractions produced no odd inert valuation ruling out either one.

## Replay

Run `python3 -I -B check.py` from this directory. It validates the manifest, pins and receipt hashes and reruns the frozen source controls. Add `--full` to rerun the independent audit, including exact full-modulus gcds. The latter uses a local C compiler and GMP. All artifacts and receipts were written locally.
