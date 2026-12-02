The conductor split gives a strict whole-window bound for **every real \(X\ge 2^{640\,000\,000}\)** using the same full modulus as the 24400 cut. Both independent scalers passed.

| Scaler | Strict A303656 exception ceiling in \((X,2X]\) |
|---|---:|
| Physical moment | **10.1137466861830714%** |
| Safe moment | 10.1171328983524011% |

This lowers \(\log_2 X_0\) by \(129{,}856{,}518\). At the new point, \(Q''/\sqrt X>2^{64\,928\,025}\), so the preceding full-period lattice guard is genuinely unavailable. The bound uses the original denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), both endpoints \(X-\sigma,2X-\sigma\), and every original label multiplicity.

### Split the weighted mixed moment by conductor

Write \(Q=Q''\), \(H=H_Q\), \(J=J_Q\), and \(\mathcal A_X=(1/X)\sum_{X<n\le2X}\). Let \(W\) be the original raw weight, of period \(M\mid Q\), with \(0\le W\le B\). The shaped-lattice proof applies directly to a periodic test of period at most \(\sqrt X\). The raw term that previously required period \(Q\) is \(\mathcal A_X(WY_XH)\).  · 

For a primitive character of denominator \(d\mid Q\), the Fourier coefficient of \(H\) has absolute value at most \(2/d\). Indeed, the normalized Gaussian norm kernel has coefficient \(d^{-2}G(a,d)^2\). Squaring the absolute value of the one-variable Gauss sum and summing over the second variable gives \(|G(a,d)|^2\le d\gcd(2,d)\). The shared eventual label law multiplies this coefficient by a number of modulus at most one. The same bound holds for the finite label law in \(J\), including repeated labels.

Write \(H=H_{\le D}+R\), cut by primitive denominator. If \(MD\le\sqrt X\), apply the shaped estimate to \(W e(an/d)\) at period \([M,d]\le Md\). The estimate extends to complex tests by the triangle inequality on residue classes. Its Haar main term agrees with the full-\(Q\) main term because the finite Gaussian profile projects exactly to every divisor of \(Q\). Each primitive block has Fourier \(\ell^1\) norm at most two. For the remaining modes, Parseval gives \(\|R\|_Q^2\le4\tau(Q)/D\), and counting each residue class gives \(\mathcal A_X(|R|^2)\le(1+Q/X)\|R\|_Q^2\). Together these yield
\[
\begin{aligned}
\left|\mathcal A_X(WY_XH)-\langle WJ,H\rangle_Q\right|
&\le \frac{10BMD\,\tau(Q)}{\sqrt X}\\
&\quad+2B\sqrt{\frac{\tau(Q)}D}
\left(\sqrt{1+Q/X}\,\|Y_X\|_X+\|J\|_Q\right).
\end{aligned}
\]
Here \(\|Y_X\|_X^2=\mathcal A_X(Y_X^2)\). The periodic square \(WH^2\) uses the exact \(Q/X\) count directly. This pays every primitive block, including prime-power conductors, with the original Gaussian and signed profiles.

### Endpoint and signed-period budgets

The unchanged modulus has \(\log_2 Q<384928028\). The elementary product bound gives \(\tau(Q)<2^{50\,000\,000}\): primes \(p\ge256\) contribute at most \(Q^{1/8}\), and at most 256 smaller primes contribute at most \(2^{29}\) each. Set \(D=2^{60\,000\,000}\). On the earlier interval through \(X=2^{769856518}\), Jensen and \(r_2(n)\le4\tau(n)\) give \(\|Y_X\|_X<2^{48}\). For this last inequality, use \(\tau(n)^2\le d_4(n)\) and \(\sum_{n\le y}d_4(n)\le y(1+\log y)^3\). Also \(\|J\|_Q,\|H\|_Q<2^{16}\) by the coefficient bound and the harmonic sum through \(Q\). With \(B<2^{22}\), both mixed-moment errors and the periodic-square error are each below \(2^{-300}\).

For the original signed test, retain the full \(Q_I''\) and its augmented period \(q_s=680Q_I''\). The independent upper bound \(\log_2 q_s<292119629\) uses:

- The exact count \(1979314\) of inert primes \(7\le p\le2^{26}\), charged 26 bits each.
- The lower reservoirs \(L_3(24400),L_5(1500)\), with inert prime support covered by cyclotomic indices \(4\nmid j\), since an inert prime has \(v_2(p-1)=1\).
- The bounds `169818` and `21301` on the log sizes of the protected upper-band quotients, plus the factors 216 and 680.

Thus \(q_s/\sqrt X<2^{-27880371}\) at the new onset. The original signed shaped estimate and exact counts retain their entire support. The AP reserve is `322140`, and the frozen base-5 phase condition \(0.621c>2^{28}\) holds. On this proof path that phase condition requires \(\ell=\log_2X_0\ge629923392\). 

The earlier-interval errors fit inside the existing \(2^{-220}\) allowance. From \(2^{769856518}\) onward, the preceding \(8.7931423271211275\%\) physical bound and its safe companion are stronger. Combining the two intervals gives the claimed all-real half-line without needing a uniform bound on the crude physical norm as \(X\to\infty\).



Reproduce the signed-period bound and both scalers from the parent tree with `python3 -I -B a303656-stage-L20-ranked/replay_lattice_split.py . full hex`.

Independent transfer check: the shaped-lattice proof bounds the absolute error independently on each residue class before summing. Hence multiplying the individual real errors by complex character values and applying the triangle inequality gives the same constant 5, not a separate real/imaginary loss. For the bounded weighted character test the modular Gaussian profile is nonnegative of Haar mean 1, so its mean against the absolute test is at most B. The tail estimate uses the exact count bound X/Q+1 separately on each class. The eventual replacement of 1/X by the integer denominator is covered by the original strict physical scalers, and is not suppressed in a claim about actual integers.
