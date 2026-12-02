# Joint affine and clipping first-variation payment

For every real \(2^{290000000}\le X\le2^{293000000}\) in the original #2646 safe row,
\[
                 |C_1+C_{\rm clip}^{(1)}|<15559390726488/10^{18}.
\]
The bound is undoubled. It uses the #2767 degree-one norm allowance once for the combined term. The marked finite control below has the switch active and reverses the sign of the summed pairing even as each individual prime-bin contribution contracts. No cap changes.

The embedded sources are byte-pinned in SOURCES.json. The clipping first variation is that of #2772 at 45e42e90e8acdc05c073186b7481dfda9a003251. The affine normalization and cofactor payment are those of #2761 and #2767 at 5b10bd057c51dcbfc0fe87fe9ffe247f73ba025c and 7fd8b698f2bde28bc2878f742ce936a6373f1f6f.

## 1. Frozen score and scope

Work on the full \(Q,Q_I\) of #2646. Let \(q_0\) be the original augmented low modulus through \(Z=2^{26}\), with the 64, 27, 5 and 17 reads. Write \(\omega=n\bmod q_0\), \(P_0\) for conditional expectation there, and \(\mathcal P=\{p\mid Q_I:p>Z,\ p\ {\rm prime}\}\). The original \(a=1/T\), \(z=T/(\lambda\kappa)\), \(b=b_5b_{17}\), and the switch are unchanged. Specifically,
\[
  d_Z=P_Z(bP_{680Q_I}(J-H)),\qquad \chi=\mathbf1_{d_Z\ge0},
\]
where \(P_Z\) is the unaugmented original low projection. Thus both marks are inside the switch's projection.

Keep the exact shared phase posterior \(\pi_\omega\) on the surviving exponent labels. Write \(Y(t)\) for its survival mass against all fresh target reads, and \(c_{\cal P}=\prod_{p\in\cal P}(1-1/p)\). With \(\gamma=S_Z/(z c_{\cal P})\) on a nonempty posterior, the actual switch uses
\[
      g_*=g_0+\chi(\gamma Y-1)_+,\qquad g_0=1-\gamma Y .
\]
A zero posterior has \(\gamma=0\). Each fresh \(p\) target is a read mod \(p\), while the Gaussian norm density retains the full prime powers on \(Q\). Projection of the full \(p^e\) norm density to this read is \(\nu_p(t-\sigma)=1+1/p-\mathbf1_{t=\sigma\bmod p}\).

The literal profile has each label \(\sigma=3^c+5^d\) with its multiplicity, using
\[
 L_j(X)=\left\lfloor\frac{(99/100)\log X-\log4}{\log j}\right\rfloor+1,
 \qquad j=3,5 .
\]
The original transfer uses the two shifted endpoints \(X-\sigma,2X-\sigma\), upper closed disk minus lower closed disk, and the exact physical denominator
\[
 N_X=\lfloor2X-\sigma\rfloor-\lfloor X-\sigma\rfloor
     =\lfloor2X\rfloor-\lfloor X\rfloor.
\]
The transfer, low history, head, raw square, and moduli keep their original roles.

## 2. Combine the two factors before the norm estimate

For a fixed \(p\) and low address, hold all other fresh targets fixed. Let \(B\) be the mass surviving those reads and \(w_t\) the mass of those survivors whose shift reads \(t\bmod p\). Thus \(\sum_t w_t=B\) and the last read leaves \(Y(t)=B-w_t\). For \(\gamma>0\), put \(s=(B-1/\gamma)_+\). The exact score is
\[
 1-\gamma B+\gamma w_t+\chi\gamma(s-w_t)_+
  =1-\gamma B+\chi\gamma s+
                  \gamma\bigl(w_t-\chi\min(s,w_t)\bigr).
\]
The first terms are independent of \(t\). The bin on the active branch is the excess \((w_t-s)_+\). On the inactive branch it is \(w_t\).

Let \(c_{-p}=\prod_{q\in\mathcal P\setminus\{p\}}(1-1/q)\) and put
\[
 e_{p,t}=\mathbb E_{-p}\bigl[w_t-\chi\min(s,w_t)\bigr],
 \qquad
 \overline e_p=p^{-1}\sum_t e_{p,t}.
\]
The expectations over the other targets are Haar on their CRT coordinates. The shared label law remains unchanged. For any nonempty posterior, \(\mathbb E_{-p}w_t=c_{-p}\pi_{\omega,p}(t)\), since the survival probability of each fixed label under those targets is \(c_{-p}\). The joint target factor is
\[
    G_p=ab\gamma(e_{p,t}-\overline e_p).
\]
This is precisely the singleton-target projection of \(abg_*\) relative to \(P_0\).

To check the #2772 sign, write \(\eta_\sigma=ab\,\nu_{q_0}(\omega-\sigma)(m_J-m_H)(\sigma)\), with the original finite and eventual shift laws. The derivative of the Gaussian target density at zero is \(1/p-\mathbf1_{t=\sigma\bmod p}\). For the affine normalized bin \(\mathbb E_{-p}w_t\) the pairing is \((\overline{\mathbb E_{-p}w}-\mathbb E_{-p}w_{\sigma_p})/p\). The #2772 clipping first variation uses the opposite orientation on the capped mass,
\[
 \frac{\chi}{p}\left(\mathbb E_{-p}\min(s,w_{\sigma_p})
           -\mathbb E_{t,-p}\min(s,w_t)\right),
\]
before multiplication by \(\gamma\eta_\sigma\). Summing yields exactly
\[
 C_1+C_{\rm clip}^{(1)}
 =-\mathbb E_\omega\sum_{p\in\mathcal P}\frac{\gamma}{p}
              \sum_\sigma\eta_\sigma(e_{p,\sigma_p}-\overline e_p)
 =\sum_{p\in\mathcal P}\langle D_p,G_p\rangle_Q ,
 \qquad D_p=P_{q_0p}(J-H)-P_{q_0}(J-H).
\]
For the affine part \(c_{-p}/p=c_{\mathcal P}/(p-1)\), agreeing with the #2761 shift-side normalization. In particular \(ab\) enters once and the original physical square has multiplier \(-2\) on the signed sum.

## 3. Exact rebate expression and uniform joint bound

For a nonempty posterior define the removed mass
\[
  R_p=\chi\,\mathbb E_{-p}\sum_{t\bmod p}\min(s,w_t).
\]
Then \(0\le e_{p,t}\le c_{-p}\pi_{\omega,p}(t)\) and \(\sum_t e_{p,t}=c_{-p}-R_p\). Pointwise,
\[
 \frac{1}{p}\sum_t(e_{p,t}-\overline e_p)^2
 \le \frac{c_{-p}\max_t\pi_{\omega,p}(t)}p(c_{-p}-R_p).
\]
This bounds the raw sum of squares by maximum times remaining mass and uses nonnegativity of the subtracted centering square. With
\(m_p=\max(\operatorname{ord}_p9,\operatorname{ord}_p(5^{18}))\), the inherited posterior cap is \(\gamma\pi_{\omega,p}(t)\le C_*/(z m_p)\). It gives
\[
 \|G_p\|_2^2\le\frac{C_*}{p\,m_p}
        \mathbb E_\omega\left[\frac{(ab)^2\gamma}{z}
                                      c_{-p}(c_{-p}-R_p)\right].
\]
The empty posterior contributes zero to this expectation. For \(\gamma>0\), \(\sum_t\min(s,w_t)\ge s\) since \(\sum_t w_t=B\ge s\). Jensen therefore also gives \(R_p\ge\chi(c_{-p}-1/\gamma)_+\). The rebate is retained in the formula and is not numerically claimed on the full history.

Dropping \(R_p\), and using \(b,c_{-p}\le1,\gamma<10/7,C_*<25/7\), gives \(\|G_p\|_2^2\le M/(pm_p)\) with the same #2767
\[
 M=\frac{250}{49}\frac{31}{100}\lambda^{-2},
 \qquad \lambda=\frac{320000}{31734567}.
\]
Here \(\mathbb E[a^2/z]\le\lambda^{-2}K_{32}\) with \(K_{32}<31/100\), because \(z\ge S_Y\). The bound is on the combined factor and requires no signed comparison of the clipped and affine pairings.

The other factor \(D_p\) is exactly the original degree-one Gaussian discrepancy. The included #2767 proof bounds it by \(p^{-1/2}(\sqrt{E_3(m_p)+E_5(m_p)}+\epsilon)\). Its \(E_j\) uses the literal period sums through 4096 and a complete cofactor allowance beyond them. Its \(\epsilon\) pays the two preperiods. The resulting summand after Cauchy is
\[
 \frac{1}{p}\sqrt{M/m_p}\,
          \bigl(\sqrt{E_3(m_p)+E_5(m_p)}+\epsilon\bigr).
\]
It has the original decreasing order envelope in \(m_p\). The same #2767 greedy allocation of reciprocal prime mass \(1/50\) under odd base-9 order capacities \(11g/(90Z)\) gives 15559390726488 outward ticks at scale \(10^{-18}\). The replay runs precisely that arithmetic function from the included byte-pinned verifier.

The affine terms above degree one and the #2772 second-variation remainder keep their separate charges. In particular the disjoint threshold crossings are outside this payment. The result supplies no updated full signed ledger or cap.

## 4. Active marked sign reversal with literal endpoints

Use the finite two-fresh-gate model of #2761 with \(p=7,q=19\), phase \((0,0)\), and the original mod-5 and mod-17 marks. At \(X=2^{27}+1/4\) the actual literal rectangle has lengths 16 and 11 and shift 28 occurs twice. The integer denominator is \(2^{27}\). For both copies of shift 28 the shifted floors are \(134217700,268435428\). The replay checks the difference of floors separately for every shift.

In low class \(116\bmod216\), represented in the physical window, the exact weighted \(d_Z=10620307/183110400>0\). The control uses the original threshold formula at \(S_Y=S_Z=\kappa=1\), so \(z=A_0+\beta\) and the actual switch is active. The per-gate affine pairings and the multipliers after combining clipping are

| Gate | Affine pairing divided by \(a\gamma\) | Joint multiplier |
|---|---:|---:|
| 7 | \(-3214745/30685640832\) | \(286063022375749572780929/499999854098220770827001\) |
| 19 | \(44771343721/421653582504000\) | \(1/3\) |

Each multiplier is a strict contraction of the entire bin contrast. The normalized affine and joint sums are respectively
\[
      \frac{8362242719}{5903150155056000}>0,\qquad
      -\frac{11438746734387851957945136356620949}
              {466038034144403576899125914921284272000}<0.
\]
The magnitude of the latter exceeds seventeen times that of the former. The replay also checks the #2772 clipping first-variation sign separately before comparing the exact sum to the excess-bin calculation. Thus the original marks and active switch allow signed reversal under binwise contraction. This is a finite control and supplies no frozen large-window sign.
