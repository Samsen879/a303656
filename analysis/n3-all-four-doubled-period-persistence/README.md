**Period 241,920 does not close the literal all-four support.** I found an exact persistent class for each residual allocation, modulo the *maximal* modulus compatible with the doubled period. The doubled-period sign test reduces to one intersection of sign sets and a four-bit solve. **Literal \(C\) remains UNKNOWN.**

### Work bound and exact sign reduction

The recorded period-360 screen already leaves \(8,814,000+10,652,640\) classes. A plain two-by-two lift to 720 would require **77,866,560 left-pair trials** before later filters. I therefore capped the streamed search at 55 million trials per allocation and stopped at the first certified doubled-period survivor. The two searches used **12,373,858** and **15,350,729** trials, reaching five and ten old-period survivors respectively.

Put \(M=120960\) and order the bases as \(37,41,67362697,P\). The exact maximal modulus grows by
\[
G_{2M}/G_M=2\cdot257\cdot769\cdot23041\cdot26881\cdot241921.
\]
For a lift \(a+M\varepsilon\), the sign of the ratio at each new odd prime is determined by the following row applied to \(\varepsilon\in\mathbb F_2^4\):

| Modulus | Sign row |
|---:|:---:|
| 257 | 1111 |
| 769 | 1011 |
| 23041 | 0110 |
| 26881 | 1100 |
| 241921 | 1011 |

At each modulus, test \(F_d(t)\) and \(F_d(-t)\) for a square, including zero. The four distinct rows form a basis. Thus the only coupling between moduli is that **769 and 241921 must allow a common sign**. There is no further dyadic constraint. Under the seed conditions,
\[
F_d(t)/256\equiv1-\bigl((dt-r/d)/16\bigr)^2\pmod4,
\]
so \(F_d(t)\) is \(0\) or \(256\bmod1024\), both of the form \(4v^2\).

### Exact doubled-period survivors

Each row is in the canonical signed coordinates \(t=37^a41^{-b}67362697^{-c}P^{-f}\).

| Residual allocation \((d_0,e_0)\) | Parent modulo \(M\) | Certified child modulo \(2M\) |
|---|---|---|
| \((1,4881)\) | \((6960,40755,103752,2616)\) | \((127920,40755,103752,123576)\) |
| \((3,1627)\) | \((2880,77643,65088,120658)\) | \((2880,77643,186048,120658)\) |

The sign test gives exactly **two** surviving children for each displayed parent. The replay verifies a square residue modulo \(G_{2M}\) for the displayed child of each. The two allocations cover the residual \(3/1627\) placements up to exchange of \(W-U,W+U\). The signed ratio map includes every assignment of positive exponents. The witnesses are modular classes only.

Since every modulus compatible with a divisor of \(241920\) divides \(G_{2M}\), none of those periods can close this residue test. A further cover requires a genuinely new period or an additional invariant.



Run `python3 verify.py` for both exact residue witnesses and the rank-four sign test. The period-120960 parents excluded in #2168 were two other classes. No all-four cover or literal C decision follows.
