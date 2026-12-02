Both strict scalers passed at the earlier onset **\(X\ge 2^{98\,000\,000}\)**. For every real \(X\) in that half-line, the exception fraction in \((X,2X]\), with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), is strictly below:

| Scaler | Ceiling | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **70.3596432182653272%** | `703596432182653272` |
| Safe moment | **70.3694128365136640%** | `703694128365136640` |

This advances the onset by \(27\,000\,000\) in \(\log_2 X\). The tighter 125-million ceilings of 51.6073153102527455% and 51.6158409832937872% still apply from their later onset. Both runs used the complete tail `375913635795596043` at scale \(10^{-24}\), the full \(Q,Q_I\), the original mod-\(p\) signed gate, and the literal Gaussian prime-power kernels.

### Weighted progression error

Put \(N_M=2M\), \(\Gamma=\mathrm{PSL}_2(\mathbb Z)\), and let \(\Gamma_{N_M}\) be the principal congruence kernel modulo signs. Write \(I=[\Gamma:\Gamma_{N_M}]\le N_M^3\). For a fixed determinant-\(h\) Hermite representative \(H\), let \(z=Hi\) and let \(a_g=F(gH)\) be the exact parity-filtered weight from the frozen determinant count. Thus \(|a_g|\le B\). The weighted spectral vector at this Hermite point is
\[
U_\tau=\sum_{g\in\Gamma_{N_M}\backslash\Gamma}a_g u_\tau(gz).
\]

For the positive shifted heat kernel at time \(T^{-2}\), unfolding gives the exact row sum
\[
\sum_{g'}K_{\Gamma_{N_M},T}(gz,g'z)=K_{\Gamma,T}(z,z).
\]
The identity includes coincident orbit points and their multiplicities. Positivity and \(2|a_ga_{g'}|\le |a_g|^2+|a_{g'}|^2\) therefore give
\[
\sum_{\tau}e^{-\tau^2/T^2}|U_\tau|^2
 \le K_{\Gamma,T}(z,z)\sum_g|a_g|^2.
\]
Here and below the spectral sum includes the continuous integral. The frozen height estimate bounds the kernel by \(10^9v_HT^2\), where \(v_H\) is the reduced height of \(Hi\). The frozen dyadic bump argument consequently bounds \(\sum_\tau|\widehat b_\delta(\tau)||U_\tau|^2\) by \(2\cdot10^{16}v_H\delta^{-2}\sum_g|a_g|^2\). Applying Cauchy–Schwarz against the evaluation at \(i\) costs \(B\sqrt I\) across the congruence classes. The constant eigenfunction still gives the original exact Hermite main coefficient, including at primes dividing both \(h\) and \(M\). (see pinned antecedent) · (see pinned antecedent)

The pre-log spectral bound is now \(10^{27}N_M^{3/2}B h^{1003/4004}Y^{3/4}\delta^{-2}\log^2(2Y)\). The boundary bound stays \(288BY\delta\log(2Y)\). With the frozen \(\delta=Y^{-1/1536}\) and \(h\le Y^{99/100}\), both exponents stay below \(1599/1600\). For a distinct pair of label values, take \(h=|\sigma-\sigma'|\) and subtract the two estimates at \(X-\max(\sigma,\sigma')\) and \(2X-\max(\sigma,\sigma')\). The main-term interval length is exactly \(X\). The integer count is \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\), and \(|N_X-X|\le1/2\). The main coefficient is at most \(24B\sigma_{-1}(h)\), so its normalization correction is absorbed by the spare constant. The normalized error is thus bounded by
\[
\boxed{10^{39}(2M)^{3/2}B X^{-1/1600}.}
\]
Equal-value labels keep their separate diagonal payment. With the original weight and \(\operatorname{bitlength}(2M)=25820\), the sufficient AP guard is \(\ell/1600>\tfrac32(25820)+400\), for \(\ell=\log_2 X_0\). Its reserve at the new onset is **22,120 bits**. The directed \(c>Z\) guard is much closer, requiring integer \(\ell\ge97\,795\,607\) under the current lower bound for \(\log 2\). (see pinned antecedent)

### Uniform first-cycle refund

On each selected \(d\in[15Z/16,Z]\) coprime to \(30\), the base-5 prefix has no transient. If its period is \(k\le d\) and its length is \(L=mk+r\), its exact squared discrepancy is \(D=r(k-r)/(kL^2)\). For **every** \(L\ge B_0\),
\[
D\le U(d,B_0):=
\max\left\{(1/B_0-1/d)_+,\frac7{40B_0}\right\}.
\]
The first entry handles \(m=0\). For \(m\ge1\), putting \(u=r/k\) gives \(LD=u(1-u)/(m+u)\le7/40\), from \(40u^2-33u+7>0\).

Freeze the **selected conductor payments** at \(U(d,B_0)\), with \(B_0\) the directed lower length at the certified onset. For the 125-million ledger, \(3Z/4<B_0<4Z/5\) gives \(U(d,B_0)\le1/(4B_0)\). Relative to \(d/(4B_0^2)\), the weighted saving after multiplying by \(2/d\) is at least \(11/(150B_0^2)\) per selected conductor. This comparison is evaluated once. Its bound holds for every subsequent literal length, including lengths above \(4Z/5\).

For the 98-million ledger, \(31Z/50<B_0<5Z/8\). In the first branch the weighted saving is \((2B_0/d-1)^2/(2B_0^2)\ge18/(625B_0^2)\). In the completed branch it is at least \(4/(15B_0^2)\). There are exactly 1,118,481 selected conductors. They lie below the high-conductor rank refunds and outside the mod-8 rebate. Their total certified deduction inside \(\Phi\) is \(20132658/(625B_0^2)\). The rest of the prefix bound uses its decreasing envelopes. (see pinned antecedent)
