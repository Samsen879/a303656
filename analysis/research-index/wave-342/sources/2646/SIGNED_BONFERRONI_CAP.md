The frozen survivor test uses **rejection by equality mod \(p\)** at every inert \(p\ge7\), including primes retained in \(Q\) at higher powers. The Bonferroni transfer therefore needs no change to its auxiliary periods. I charged the mixed polynomial error in both strict scalers. They passed for **every real \(X\ge 2^{290\,000\,000}\)**.

| Scaler | Strict exception ceiling in \((X,2X]\) | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **20.3805795756262130%** | `203805795756262130` |
| Safe moment | **20.3858810181591795%** | `203858810181591795` |

The denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\). This advances the onset by \(3{,}000{,}000\) in \(\log_2X\). The tighter ceilings at \(2^{293\,000\,000}\) retain their original onset. 

### Why the gate reads only mod \(p\)

The frozen low-head proof keeps the **unit part** of the Gaussian norm kernel at each inert \(p\ge7\). The signed continuation proof independently specifies the same leaf factor:
\[
1+\frac{1-p\mathbf1_{n\equiv h\pmod p}}{p-1}
=\frac{p}{p-1}\mathbf1_{p\nmid n-h}.
\]
The label \(h\) keeps its simultaneous exponent residues. The factor reads its residue mod \(p\). The adaptive clipping switch changes how the resulting survivor mass enters the score.  · 

For every inert \(p\) and every \(e\ge1\), normalize the Gaussian kernel by
\[
\nu_{p^e}(r)=p^{-e}\#\{(u,v)\bmod p^e:u^2+v^2\equiv r\bmod p^e\}.
\]
Its exact values are
\[
\nu_{p^e}(r)=
\begin{cases}
1+1/p,&v_p(r)<e\text{ is even},\\
0,&v_p(r)<e\text{ is odd},\\
1,&r\equiv0\bmod p^e,\ e\text{ even},\\
1/p,&r\equiv0\bmod p^e,\ e\text{ odd}.
\end{cases}
\]
A unit has \(p+1\) norm representations mod \(p\), and each lifts in \(p\) ways per level. At valuation \(2j<e\), divide both coordinates by \(p^j\). The unit count at depth \(e-2j\), with \(p^{2j}\) free lifts, gives the same normalized value. Odd valuations are impossible because \(v_p(u^2+v^2)=2\min(v_p(u),v_p(v))\) for inert \(p\). At the zero residue both coordinates must be divisible by \(p^{\lceil e/2\rceil}\), giving the last two cases.

Thus at every depth,
\[
\nu_{p^e}(r)\ge (1-p^{-2})\frac{p}{p-1}\mathbf1_{p\nmid r}.
\]
The survivor gate rejects both \(r=p\) and \(r=p^2\). At depth \(e\ge3\), the full Gaussian kernel distinguishes them, assigning zero to \(p\) and positive mass to \(p^2\). The full \(Q\) profiles retain that distinction. The frozen \(3\)-adic read remains mod \(27\), where the eligible phase forces valuation zero or two. The dyadic and split-mark reads remain in the augmented low period. I directly checked the kernel formula for \(3^e\) through \(e=6\), \(7^e\) through \(e=4\), and \(11^e\) through \(e=3\).

### Transfer charge

Let \(N=\lfloor2X\rfloor-\lfloor X\rfloor\), \(V_X=ab(Y_X-H)\), and \(V_Q=ab(J-H)\), with the original weights. On the earlier interval the polynomial transfer gives
\[
\mathcal A_N g_*^2\le\mathbb E_Qg_0^2+2^{-1400},\qquad
\left|\mathcal A_N(g_*V_X)-\mathbb E_Q(g_*V_Q)\right|
 \le \frac{2}{4503}\|V_X\|_{L^2(\mathcal A_N)}+2^{-590}.
\]
The head inequality uses the frozen affine square \(g_0^2\). The mixed inequality uses the actual adaptive test, with the degree-1500 Chebyshev error at most \(1/4503\). For a monomial of degree \(j\), Bonferroni expands over primes hitting **any** of the \(j\) sampled labels. Each selected prime therefore enters the auxiliary period once. Conditional on the Gaussian shift and low address, a gate at \(p\) costs at most \(j(1+1/p)/p\), by exact CRT projection of the full Gaussian kernel. The complete remainder is below \(2^{-1484}\) in the modular measures, and its positive majorant transfers on the same small periods. The period logarithms are below \(118\,044\,000\). The raw split at \(D=2^{120000000}\) pays the products with \(H,J\) and gives \(\|V_Q\|_Q^2\le\|V_X\|_{L^2(\mathcal A_N)}^2+3\cdot2^{-1200}\).

The signed cross term has coefficient two. The combined additional payment is therefore bounded by
\[
\frac4{4503}\sqrt{R}+2^{-588},
\qquad R\ge\mathcal A_N V_X^2.
\]
Both scalers independently gave the same outward raw rows, including the AP and endpoint allowance. Their sum was \(r=203071536740874548\) ticks, so \(R=r/10^{18}\) suffices. The exact integer charge added to the signed row was
\[
\left\lfloor\sqrt{\frac{16r\,10^{18}}{4503^2}}\right\rfloor+2
=\boxed{400297218182577}.
\]

| Scaler | Signed row after charge | Once-rounded total payment |
|---|---:|---:|
| Safe | `563071852020564` | `203634608596585385` |
| Physical | `510057426690899` | `203581594171255720` |

Both runs used the complete tail `375913635795596043` at scale \(10^{-24}\). The full \(Q,Q_I\), both shifted endpoints \(X-\sigma,2X-\sigma\), and all literal label multiplicities remain in the calculation. Each integer shift preserves the difference of floors exactly. The earlier estimate covers \(2^{290\,000\,000}\le X\le2^{293\,000\,000}\), where the frozen tighter bound takes over.



The comprehensive transfer argument is in SIGNED_BONFERRONI_TRANSFER.md. From the parent tree, independently replay the finite ledger and original p-level controls with python3 -I -B a303656-stage-L20-ranked/control_signed_bonferroni.py, then both fully charged strict scalers with python3 -I -B a303656-stage-L20-ranked/replay_signed_bonferroni.py . full hex.
