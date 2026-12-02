The frozen 24400-cut certificate now gives a strict whole-window bound for **every real \(X\ge 2^{293\,000\,000}\)**. Both scalers passed with the original weights, full \(Q,Q_I\), and literal label multiplicities.

| Scaler | Strict exception ceiling in \((X,2X]\) |
|---|---:|
| Physical moment | **20.1353924148355917%** |
| Safe moment | **20.1406632677868988%** |

This advances the onset by \(101{,}000{,}000\) in \(\log_2 X\). The later \(2^{394\,000\,000}\) onset retains its tighter ceilings. The denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\).  · 

### The phase payment has a smaller sufficient threshold

In the directed phase inequality, let \(f_{ij}\) be the size of the actual projected sum fiber containing the phase pair \((i,j)\). Keeping this value inside the cellwise Cauchy bound gives the two coefficients
\[
\max_i\sum_j f_{ij}q_j^2,\qquad
\max_j\sum_i f_{ij}p_i^2
\]
for the two axis discrepancies. Indeed, each pair contributes \(p_i^2q_j^2\) times its conditional squared error, multiplied by the number of pairs sharing its projected address. The conditional two-valued convolution bound and the orthogonal decomposition of the axis discrepancies then give these maxima. The separate phase-mass term can still use \(\max_{ij}f_{ij}\).

The exact orbit counts are:

| Projection | \((u,v)\) | \(\max f_{ij}\) | Maximum row sum | Maximum column sum |
|---|---:|---:|---:|---:|
| \(8\) | \((2,2)\) | \(1\) | \(2\) | \(2\) |
| \(13\) | \((3,4)\) | \(2\) | \(7\) | \(5\) |
| \(533\) | \((24,20)\) | \(5\) | \(51\) | \(58\) |

For a padded prefix of literal length \(L_5\), \(q_j\le 1/v+1/L_5\), including the case where the cyclic part is empty. Likewise \(p_i\le 1/u+1/L_3\). At lengths at least \(64\), the row and column bounds for \(13,533\) already give coefficients strictly below \(f/v,f/u\). For retained \(8\mid d\), \(A_5>2^{26}\) gives cyclic lengths above \(2^{25}\) after the at-most-16 preperiod. Its extra coefficient is then below \(2^{-50}\). Thus the frozen directed coefficients, rounding payments and transient payments all apply under the smaller guard. The original diagonal inequality also holds from \(c=.99\log X\ge2^{27}\), by evaluating its decreasing upper bound at \(2^{27}\).  · 

### The weighted square can transfer when \(Q\) exceeds \(X\)

Write the full Gaussian profile as \(H=S+R\), with \(S\) retaining primitive denominators at most \(D=2^{115000000}\). Put \(T=2^{22000000}\). The divisor bound \(\tau(Q)<T\) follows from
\[
\log_2\tau(Q)\le \frac{\log_2Q}{20}+29\pi(2^{20}-1)<22000000.
\]
For primes at least \(2^{20}\), use \(e+1\le p^{e/20}\). For smaller primes use \(e+1<2^{29}\) and the exact count \(82025\).

The primitive Gaussian coefficient bound gives \(\|\widehat S\|_1\le2T\) and \(\|R\|_Q^2\le4T/D\). With \(\mathcal A_X=X^{-1}\sum_{X<n\le2X}\), exact residue counts give \(\mathcal A_X|R|^2\le(1+Q/X)4T/D\). If \(W\) has the original period \(M\) and \(|W|\le 2^{22}\), each term of \(WS^2\) has period at most \(MD^2\). Applying the residue-count bound term by term gives
\[
|\mathcal A_X(WS^2)-\mathbb E_Q WS^2|
 \le 2^{22}(2T)^2MD^2/X.
\]
The same comparison with \(W=1\) bounds \(\|S\|_X<2^{17}\). On both the physical and modular sides, Cauchy pays \(W(2SR+R^2)\) using that norm and the small norm of \(R\). This is the step that removes the former \(Q/X\) charge on the **whole** weighted square. The full weighted raw pair count retains its original AP proof. The mixed term still uses the original shaped lattice bound on periods at most \(MD<\sqrt X\), followed by Cauchy on \(R\). 

At the new onset, the low and high mixed terms and the low and high square terms have respective base-two error bounds
\[
(-9474154,\,-535913,\,-18974156,\,-535942).
\]
The near-linear signed transfer and periodic count give \((-368,-146499972,-439695,-880347)\). The AP reserve is \(105265\). Both shifted endpoints \(X-\sigma,2X-\sigma\) are retained. Their difference of floors is exactly \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\), and \(|N_X-X|\le1/2\). The normalization and the displayed errors fit inside the existing allowance. The stronger frozen 24400-cut cap covers the interval after the earlier branch’s raw norm bound expires.

### Audit of wrapped dual frequencies

For a primitive denominator \(d=s_dm\) with \(m\) odd, the odd Gauss phase is \(e_m(-\overline{4as_d}\|k\|^2)\). Fixing \(a\bmod s_d\) fixes the even factor for each dual vector. The remaining odd Gauss prefactor has constant absolute value, and \(a\mapsto-\overline{4as_d}\) permutes the odd units. After dropping this unit restriction in the nonnegative squared sum, Parseval applies to the coefficient
\[
C_b=\sum_{\|k\|^2\equiv b\ (m)}C_k .
\]
In particular, vectors of different norms in the same residue class contribute before squaring. With \(\beta(t)=\min(1,(U/t)^4)\), each class has weight at most \(1+4U/(3m)\). Weighted Cauchy then bounds the wrapped energy by this factor times the single sum \(\sum_{n\ge1}r_2(n)^2\beta(n)\). The bound is valid at arbitrary odd prime-power depth and requires neither distinct norm residues nor independence of the even and odd phases.

I independently checked the algebra at \(d=200=8\cdot25\) using weighted dual vectors \((2,0),(10,2),(0,2),(0,4)\), with weights \(1,2,3,4\). Their wrapped energy over the 25 odd frequencies was
\[
230400+51200z^{25}-51200z^{75},\qquad z=e^{2\pi i/200}.
\]
Grouping by exact norm instead yielded \(230400\). The finite control verifies the CRT completion and this wrapped Parseval identity for those inputs. The uniform estimate follows from the class-weight and partial-summation bounds, not from the enumeration.



Root reproduction: run python3 -I -B a303656-stage-L20-ranked/replay_raw_square_split.py . full hex from the parent workspace with the exact #2623 operand. The exact row-fiber counts and both original full-modulus scaler assertions are included in the replay; the analytic wrapped Parseval estimate is distinct from the finite control cited in the text.
