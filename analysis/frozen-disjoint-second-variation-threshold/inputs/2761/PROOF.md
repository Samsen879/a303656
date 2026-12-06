# A303656 #2646 safe row: signed fresh-conductor decomposition

For every real \(2^{290000000}\le X\le2^{293000000}\) in the pinned #2646 safe calculation, the modular centered pairing has the exact decomposition
\[
 C_X=C_1+C_{\rm aff,\ge2}+C_{\rm clip},
 \qquad |C_{\rm aff,\ge2}|<\frac{144}{10^7}.
\]
This is an undoubled bound for the affine component of degree at least two. The nonlinear term remains in the ledger. A sufficient remaining condition for a one-tick improvement over the #2646 safe row on this interval is
\[
 C_1+C_{\rm clip}\ \ge\ -\frac{6911483782151}{10^{18}}
\]
uniformly in real \(X\). The proof below establishes the decomposition and its high-degree bound. The remaining inequality is open.

## Frozen inputs and endpoints

Use the full \(Q,Q_I\) of [#2646](https://github.com/Samsen879/a303656/blob/58090ac5fdd5f11a5966d34c7b6c2cc4fc031f1e/analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md). Let \(Z=2^{26}\), \(Q^\star=680Q_I\mid Q\), and
\[
 q_0=64\cdot27\cdot5\cdot17\prod_{\substack{7\le p\le Z\\p\equiv3\bmod4}}p.
\]
Let \(\mathcal F_0\) be the augmented low address \(n\bmod q_0\), \(P_0\) its conditional expectation, and \(P_Z\) the original unaugmented low projection. All modular expectations are uniform, lifted to \(Q\). The threshold \(z=T/(\lambda\kappa)\), \(a=1/T\) and the selected phase use the original low history. Keep both split marks \(b=b_5b_{17}\in[0,1]\). They are \(\mathcal F_0\)-measurable. The switch is \(\chi=\mathbf1_{d_Z\ge0}\), where \(d_Z=P_Z(bP_{Q^\star}(J-H))\). Here \(J,H\) are the finite-label and eventual-label Gaussian profiles on \(Q\), and \(P_{Q^\star}\) means projection to the indicated modulus. In particular \(b\) is inside \(P_Z\).

The physical label law counts every \((c,d)\) in the rectangle of side lengths
\[
 L_j(X)=\left\lfloor\frac{(99/100)\log X-\log4}{\log j}\right\rfloor+1,\quad j=3,5 .
\]
For \(\sigma=3^c+5^d\), the remainder window is \((X-\sigma,2X-\sigma]\). Subtract the lower closed-disk count from the upper one so equality at the left endpoint is excluded and equality at the right endpoint is included. Since \(\sigma\) is integral, the continuous length is \(X\) and the difference of floors is always
\[
 N_X=\lfloor2X-\sigma\rfloor-\lfloor X-\sigma\rfloor
     =\lfloor2X\rfloor-\lfloor X\rfloor .
\]
Writing \(X=m+\theta\) shows \(N_X=m+\lfloor2\theta\rfloor\) and \(|N_X-X|\le1/2\). Define \(Y_X(n)\) as the average of \(r_2(n-\sigma)/\pi\) over the literal labels and \(V_X=ab(Y_X-H)\). The modular profile \(V_Q=ab(J-H)\) retains all depths in \(Q\). We use the frozen one-sided head and raw-square budgets and the existing mixed transfer
\[
 \left|\mathcal A_{N_X}(g_*V_X)-\langle g_*,V_Q\rangle_Q\right|
 \le \frac2{4503}\|V_X\|_{L^2(\mathcal A_{N_X})}+2^{-590},
 \qquad \mathcal A_{N_X}=\frac1{N_X}\sum_{X<n\le2X}.
\]
These are inputs from the #2646 proof, with the later comparator pinned separately in SOURCES.txt.

## Conditional signed identity

Write \(\mathcal P=\{p\mid Q_I:p>Z,\ p\text{ prime}\}\), and \(c_{\mathcal P}=\prod_{p\in\mathcal P}(1-1/p)\). Fix \(\omega\bmod q_0\). Let \(\mu_\omega\) be the original unmasked uniform phase law of the shared exponent coordinates \(u,v\) in \(3^{c_0+2u}+5^{d_0+18v}\). The law \(\pi_\omega\) is its posterior on labels surviving the low gates, using their simultaneous residues at all fresh primes. Let \(Y(t)\) be the \(\pi_\omega\)-probability of survival against the fresh CRT target \(t\). Every fresh gate is the original unit-part gate \(\mathbf1_{t_p\ne h\bmod p}\). Put
\[
 \gamma=\frac{S_Z}{z\,c_{\mathcal P}},\qquad
 g_0=1-\gamma Y,\qquad g_{\rm clip}=\chi(\gamma Y-1)_+,\qquad g_*=g_0+g_{\rm clip}.
\]
For a zero posterior mass set \(\gamma=0\). Here and below the same \(h\) is used in every gate. If \(L_\omega(h)\) is the low survival mask, the posterior normalization is
\[
 \gamma\,d\pi_\omega(h)=\frac{C_*}{z}L_\omega(h)\,d\mu_\omega(h),
 \qquad C_*=\prod_{\substack{p\mid Q_I\\ p\ge7}}\frac p{p-1}.
\]
Indeed \(S_Z\) is the unnormalized surviving mass times the low reciprocal survival product. The finite product through \(35801\) is below \(5/2\). The pinned bound \(270760259111/10^{12}+19/1000<3/10\) for \(\sum_{p>35801,\ p\mid Q_I}1/(p-1)\) yields \(C_*<25/7\), by \(\prod_p(1-1/p)\ge1-\sum_p 1/p\). Also \(S_Y\le z\), where the frozen \(S_Y\) here is the head stopped at prime \(35801\). This gives \(\gamma<10/7\). The fresh reciprocal bound \(W=\sum_{p\in\mathcal P}1/p<1/50\) comes from the stronger #2646 bound for \(\sum_{p\in\mathcal P}(1+1/p)/p\).

For every modulus \(m\), use \(\nu_m(r)=m^{-1}\#\{(x,y)\bmod m:x^2+y^2=r\bmod m\}\) as a density relative to uniform measure. A \(p^e\)-density projects to \(\nu_p\) exactly by counting the lifts of \((x,y)\bmod p\). At an inert prime \(\nu_p(r)=1+1/p-\mathbf1_{r=0}\). Conditional on a Gaussian shift \(\sigma\), the fresh target density is therefore \(\prod_p\nu_p(t_p-\sigma)\). This factors over the target residues. The orbit label and its coordinates remain shared throughout.

Let \(m_J,m_H\) be the original finite and eventual probability laws of shifts on \(Q\). Write
\[
 \eta_\sigma(\omega)=a(\omega)b(\omega)\nu_{q_0}(\omega-\sigma)
                       (m_J-m_H)(\sigma),\qquad
 \beta_p(\sigma,h)=\frac{\mathbf1_{\sigma\equiv h\bmod p}-1/p}{p-1}.
\]
Integrating the \(p\)-survivor indicator against the shifted density gives \((1-1/p)(1+\beta_p)\). Under uniform target measure it gives \(1-1/p\). Thus the exact centered affine pairing is
\[
 C_{\rm aff}=-c_{\mathcal P}\,
  \mathbb E_\omega\left[\gamma\sum_\sigma\eta_\sigma
  \int \left(\prod_{p\in\mathcal P}(1+\beta_p(\sigma,h))-1\right)d\pi_\omega(h)\right].
\]
For the corresponding target-side orthogonal expansion, each factor
\(\mathbf1_{t_p\ne h}/(1-1/p)-1\) has conditional mean zero in \(t_p\). Products indexed by distinct prime subsets are orthogonal before and after integrating the common \(h\). The displayed identity is their Gaussian pairing. In particular
\[
 C_1=-c_{\mathcal P}\,\mathbb E_\omega\!\left[
   \gamma\sum_{p\in\mathcal P}\frac{1}{p-1}
         \sum_\sigma\eta_\sigma
           \Bigl(\pi_\omega\{h:h=\sigma\bmod p\}-\frac1p\Bigr)\right].
\]
Use
\[
 \ell_X=\langle V_Q,P_0g_*\rangle_Q,\qquad
 C_X=\langle V_Q,g_*-P_0g_*\rangle_Q,\qquad
 C_{\rm clip}=\langle V_Q-P_0V_Q,g_{\rm clip}\rangle_Q.
\]
This proves the decomposition with the switch and the old low pairing intact. Equivalently, the clipping term pairs \(\eta_\sigma\) with the difference between the shifted-Gaussian and uniform averages of \(g_{\rm clip}\) at the same \(\omega\).

## Absolute payment for degrees at least two

For \(p,r\in\mathcal P\) distinct put
\[
 K_{p,r}=\max\bigl\{[\operatorname{ord}_p9,\operatorname{ord}_r9],
                    [\operatorname{ord}_p(5^{18}),\operatorname{ord}_r(5^{18})]\bigr\},
\]
where brackets are LCM. For a prescribed pair of residues, freezing the other exponent gives at most one class modulo the LCM on the chosen axis. The two axes therefore give the atom bound \(1/K_{p,r}\) under \(\mu_\omega\), for every phase and every \(\sigma\).

We have \(|\beta_p|\le1/p\) and \(|\beta_p|\le(\mathbf1_{\sigma\equiv h\bmod p}+1/(p-1))/p\). Each monomial of degree at least two can be charged positively to a pair of its factors, with any remaining factors bounded by \(1/p\). Since \(c_{\mathcal P}\prod_p(1+1/p)\le1\), it follows that the absolute conditional payment before the factor \(\sum_\sigma|\eta_\sigma|\) is at most \(C_*/z\) times
\[
 \mathcal B=\sum_{p<r}\frac{1}{prK_{p,r}}
       +\frac{(1/50)^2}{2}\left(\frac2Z+\frac1{Z^2}\right).
\]
The first summand uses the simultaneous two-address requirement. In the other terms each indicator can be bounded by one. This treatment keeps the posterior mask in the identity and uses its domination only for the absolute payment.

For any fixed odd order \(a=\operatorname{ord}_p9\) the reciprocal prime mass is at most \(ka\) with \(k=11/(90Z)\). In fact all such primes divide \(9^a-1\) and are greater than \(Z\), and \(\log9/\log Z<11/90\). The order is odd because \(p\equiv3\bmod4\). Write \(W_0=1/50\). The unordered reciprocal pair mass with \(K_{p,r}\le t\) is at most \(W_0^2/2\) and at most
\[
 \frac{k^2}{2}\sum_{\substack{a,b\ {\rm odd}\\[a,b]\le t}}ab.
\]
Writing \(a=gd,b=ge\) with \((d,e)=1\) and using \(\sum_{g\le x,\ g\ {\rm odd}}g^2\le x^3\), the displayed sum is at most \((25/16)t^3\), since \(\sum_{d\ {\rm odd}}d^{-2}<5/4\). The last strict bound follows by integrating the strictly convex \(x\mapsto(2x+1)^{-2}\) over centered unit intervals for \(x=1,2,\ldots\). For \(t\ge128\), separate \(d=e=1\). That contribution is at most \(t(t+1)(t+2)/6\), by summation of odd squares, and the others at most \(9t^3/16\). The sum is then less than \(3t^3/4\).

The layer integral for \(1/K_{p,r}\) uses \(dt/t^2\). Integrating the small-\(t\) bound up to 128 and bounding the rest by the full integral of \(\min(W_0^2/2,(3/8)k^2t^3)\) gives
\[
 \mathcal B\le\frac{25}{64}k^2 128^2
       +\frac32\bigl((3/8)k^2\bigr)^{1/3}(W_0^2/2)^{2/3}
       +\frac{W_0^2}{2}(2/Z+1/Z^2)<\frac{553}{10^{11}}.
\]
The replay verifies the last inequality by subtracting the rational terms and cubing the positive remainder.

### Head prefactor

Because the two shift laws are positive probability measures,
\[
 \sum_\sigma|\eta_\sigma|\le ab(J_{q_0}+H_{q_0}).
\]
Each projected profile has squared \(L^2\) norm bounded by \(\|\nu_{q_0}\|_2^2\), by Jensen under its shift law. At a primitive Fourier denominator \(d\mid q_0\), the squared Gaussian Fourier coefficient is \(w(d)/d^2\), with \(w(d)=1,0,4\) for \(d\) odd, \(2\bmod4\), or \(0\bmod4\), respectively. This follows by squaring the two one-axis Gauss factors. For a coprime numerator, the one-axis sum has squared magnitude \(d\), \(0\), or \(2d\) in those three cases by writing the two-variable difference as \((x-y)(x+y)\) and summing first over \(y\). Counting at most \(d\) frequencies per denominator gives
\[
 \|\nu_{q_0}\|_2^2
 \le \sum_{d\mid q_0}\frac{w(d)}d
 \le \frac{47}{16}\frac{40}{27}\frac65\frac{18}{17}\frac{25}{7}
 =\frac{2350}{119}<20.
\]
The frozen safe inverse fourth moment is \(K_{42}=\mathbb E[\kappa^{-2}S_Y^{-4}]<2/3\). Hence \(\|a/z\|_2\le\lambda^{-1}\sqrt{2/3}\), because \(a/z=1/(\lambda\kappa z^2)\). The exact safe \(\lambda=(8/225)/(3526063/10^6)=320000/31734567\). Cauchy–Schwarz, \(b\le1\), and the sum of the two profile norms give the prefactor
\[
 C_*\,2\sqrt{20}\,\lambda^{-1}\sqrt{2/3}
 <\frac{50}{7\lambda}\sqrt{\frac{40}{3}}.
\]
The replay compares its square times \((553/10^{11})^2\) with \((144/10^7)^2\), in the upper-bound direction. This proves the stated uniform high-degree estimate.

## Sign and exact safe-row comparison

At an actual exception \(Y_X(n)=0\), and the pinned test ensures \(g_*+abH\ge1\). Thus the test is \(\mathbf1_{\mathcal E}(n)\le(g_*-V_X)^2\). Its centered cross payment is \(-2C_X\). A positive pairing reduces this upper-bound payment. An absolute bound \(144/10^7\) on the new block therefore costs at most \(288/10^7\) after doubling.

In \(10^{-18}\) units the frozen low charge and doubled physical transfer are \(120151666273683\) and \(400297218182577\). Put \(P=203634608596585385\), the old once-rounded nonhead total. The directed upper endpoint for its nonsigned component is \(A^+=203071536744564821325955/10^{24}\). The head numerator \(224201585006408\) and two reserve ticks yield the original safe cap \(203858810181591795/10^{18}\). With the old low and transfer retained, a sufficient one-tick condition is
\[
 A^+ + \frac{120151666273683+400297218182577}{10^{18}}
        -2C_X \le \frac{P-1}{10^{18}}.
\]
The greatest grid magnitude for a negative \(C_X\) satisfying this comparison is \(21311483782151\) ticks. Subtracting the high-degree allowance \(14400000000000\) ticks from that undoubled tolerance gives \(6911483782151\) ticks. The replay checks both adjacent grid values and recalculates the frozen transfer integer by integer square root. The separate physical scaler and the later #2637 comparator are source pins only.

## Native finite controls

The replay uses \(X=457/4\), \(N_X=114\), the literal \(4\times3\) rectangle, and both appearances of shift 28. For that shift the endpoint floors are 86 and 200. The augmented modular control has \(64,27,5,17\), fresh gates 7 and 19, and a Gaussian \(7^2\) lift. It uses shared exponents of phase \((0,0)\), the original mark formulas and the weighted low sign switch. The two low histories in the following table are classes modulo 216. The pairing values are divided by the positive \(a\) on each history.

| Low class | \(d_Z\) | Centered pairing at \(\gamma=61/50\) | Centered clipping correction |
|---|---:|---:|---:|
| 12 | \(2040961/10404000\) | \(-1011721310197/559010431350000\) | \(6057059418419/4024875105720000\) |
| 86 | \(1120669/5508000\) | \(119142878131117/20124375528600000\) | \(-2850155361839/591893397900000\) |

The code checks the direct shifted Gaussian pairing against the conductor expansion, plus the exact mark averages and projection from \(7^2\) to 7. Both signs persist using the frozen threshold formula at the control state \(S_Y=S_Z=1\). With that threshold choice it also checks a positive pairing on class 116 and a negative pairing on class 12, represented by 116 and 228 in the same physical window. These are modular countercontrols built from native labels and shift windows. The uniform bound comes from the proof above. The controls give neither a physical covariance estimate at the proof scale nor a cap.

Run from the package root:

    sha256sum -c SHA256SUMS
    python3 -I -B verify.py

The verifier uses Python's standard library and exact integers and fractions. It replays the new finite arithmetic and countercontrols. The full-window analytic inputs and original scalers are upstream of this increment and pinned in SOURCES.txt.
