# Expand the physical signed degree partition through 2^28

The tight \(s=61\) transfer passes the self-audit. Extending the direct signed calculation from \(2^{26}\) through \(2^{28}\) gives a stronger bound at the same onset. A separate full-modulus calculation gives an earlier onset. Both exact scalers agree, and both complete omitted-tail replays pass at each modulus.

Each entry below is a strict upper bound, in ppm, for
\[
\frac{\#\bigl(\mathcal E\cap(X,2X]\bigr)}
     {\lfloor2X\rfloor-\lfloor X\rfloor},
\qquad
\mathcal E=\{n>1:n\ne a^2+b^2+3^c+5^d
\text{ for all }a,b,c,d\in\mathbb Z_{\ge0}\}.
\]
The bound applies to every real \(X\) at or above the stated onset.

| Onset | Safe moment \(K_{42}<2/3\) | Physical moment \(K_{42}<277/1000\) |
|---|---:|---:|
| \(2^{2^{61}}\) | 224.202653674856 | **224.202458042366** |
| \(2^{1850\cdot2^{50}}\) | 224.202754653025 | **224.202547326727** |

The earlier physical result improves on the audited \(2^{2^{61}}\), \(2^{26}\)-cutoff cap of **224.202601167133 ppm**. The stronger physical cap in the first row still has the later onset. The earlier safe row beats the old 3550 safe row but does not beat the old 3650 safe row. No \(s=60\) claim follows.

### Transfer audit

**Frozen constants and the empty block.** At \(s=61\) both scalers give
\[
c_\star=\frac{5008291}{10^6},\qquad
\lambda=\frac{320000}{45074619},\qquad
t=\frac{41600}{45074619},\qquad w=\frac{13}{100}.
\]
Write \(A_0=(1-291803558458345998/10^{24})^{-1}\), \(\alpha=A_0-1\), and \(\beta=A_0(271772074279126736580-759407019371064967)/10^{24}\). For the frozen low score \(s=S_Y\), put \(z=\max(w/\kappa,A_0s+\beta)\) and \(a=1/(\lambda\kappa z)\). The empty block for the linear test is \(a(1-s/z)\). Its squared norm is at most
\[
\lambda^{-2}
\left(
 \alpha^2 K_{22}+2\alpha\beta K_{32}+\beta^2K_{42}
 +K_{11}\frac{4\cdot11^{11}}{13^{13}}w^9
\right).
\]
On the adaptive branch this follows by expanding \((\alpha s+\beta)^2/(\kappa^2 z^4)\) and using \(z\ge s\). On the floor branch the integrand, before the \(\lambda^{-2}\) factor, is exactly \((w-\kappa s)^2/w^4\). Maximizing \(x^{11}(w-x)^2\) for \(0\le x\le w\) gives the last term. The inputs are \(K_{22}<7/20\), \(K_{32}<31/100\), \(K_{11}<1123/200\), and the independently replayed \(K_{42}\le276048209661/10^{12}\). The safe version follows from \(K_{42}^3\le16(31/100)^2(19/100)<(2/3)^3\). [Frozen adaptive test and physical moment](https://github.com/Samsen879/a303656/tree/13e3868a4902346fa0ca3ebf5a20a24e4fd0848b/analysis/research-index/wave-295)

**Switch sign and augmented projections.** Use \(D^\star=J-H\), with \(J\) the literal finite-prefix Gaussian profile and \(H\) its periodic reference. Set \(b=b_5b_{17}\), \(W=P_B(bD^\star)\), \(g_0=1-S_A/z\), and
\[
g_* =g_0+\mathbf1_{W\ge0}(-g_0)_+ .
\]
Then \(\langle a(g_*-g_0),W\rangle\ge0\), which is the direction needed for the signed term \(-2\langle ag_*,bD^\star\rangle\). On a true zero, \(g_*+abH\ge1\). Also \(g_*^2\le g_0^2\), and the conditional second-moment bound for \(S_A\) gives the frozen head and \(D_{\rm test}\) with the same constants.

On the augmented target modulus \(Q^\star=8\cdot5\cdot17Q_I\), the CRT target lifts give \(\widetilde P_i(bF)=bP_iF\) for unaugmented \(F\). This is an identity on target coordinates and leaves the shared exponent clocks intact. For \(i\ge B\), the switch is fixed under the conditional projection and \(ag_*\) is \(a^2\lambda\kappa\)-Lipschitz in \(S_A\). The existing test-energy caps and the marked high-band bounds therefore apply on the complement of the low block. For the direct low block, the 7,200 exact local controls give
\[
\mathbb E[b^2\mid\mathcal F_{\rm inert}]
\le
\frac79\left[\left(\frac{81}{85}\right)^2+\frac{1109}{520200}\right].
\]
The low block uses this factor once. The complement uses the original marked decomposition, including its transient allowance. [Frozen marked-band interface and scalers](https://github.com/Samsen879/a303656/tree/b47e67001f17c4e5400e8b85d1ca285d15ec04dc/analysis/native-whole-window-s61-raw-and-terminal-refinement)

**Why the degree calculation can be widened.** For a new inert prime \(p\), the mean-zero target factor is \((1-p\mathbf1_{x=h_p})/(p-1)\). In a block indexed by a nonempty subset \(J\), anchor at \(p=\max J\). Applying Cauchy–Schwarz to the remaining target factors gives
\[
\|F_J\|_2^2\le
 \frac{K_{42}U_0^2}{\lambda^2}
 \frac{p\rho_p}{(p-1)^2}
 \prod_{q\in J\setminus\{p\}}\frac1{q-1},
 \qquad U_0<\frac{2484485959}{10^9}.
\]
Here the old surviving weight at each anchor residue is bounded by \(U_0\) times the prior mass at that residue. With \(A=\operatorname{ord}_p9\), \(B'=\operatorname{ord}_p5^{18}\), Young's inequality and the two one-axis Gauss bounds give
\[
p\rho_p\le \min\!\left(
 \frac p{\max(A,B')},
 1+\frac{p(p-B')}{A^2B'},
 1+\frac{p(p-A)}{(B')^2A}
\right).
\]
Cauchy–Schwarz is applied once per degree. Degrees nine and above use a positive elementary-symmetric tail. The \(2^{28}\) run includes **7,313,707** new inert primes and does not enumerate their subsets.

The Gaussian side uses the **full literal exponent prefixes**. The \(9,5^{18}\) orders above are for the posterior test, not for the prefix lengths. For a marked conductor \(d=2^v3^e5^i17^jm\), the full cyclic periods divide \(16K(m)\) and \(16\cdot3^{\max(0,e-1)}K(m)\), where \(K(m)=\prod_{p\mid m}(p-1)/2\). The actual preperiods are \(e\) and \(i\). Transient states are distinct and disjoint from the cycle. The centered cyclic error is orthogonal to the transient correction, giving the respective additional squared terms \((e+e^2)/L_3^2\) and \((i+i^2)/L_5^2\). The two-transient version of the \(3/2\) convolution inequality then gives the direct-sum bound used below. This calculation includes both split coordinates and every \(v\le6,e\le3,i,j\le1\).

**Physical endpoints and monotonicity.** At the earlier point I used
\[
Z=28\cdot2^{54},\qquad H_3=27554^2,\qquad H_5=12000^2.
\]
The \(s=61\) point retains \(Z=2^{59}\), \(H_3=27554^2\), \(H_5=15092^2\). Both use \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\) and its full inert \(Q_I\). The retained depths at \(5,17\) are exactly \(25,14\). The directed lower lattice slacks are respectively greater than \(14290788915897387\) and \(4162325549497254\). At the earlier point the lower log of \(Z\) exceeds 40, and the same \(2.51/\log\log\) guard gives the \(5/296\) cofactor offset.

For every integral label \(\sigma\), the two endpoints are \(X-\sigma,2X-\sigma\), taken from the same literal rectangle at \(X\). Their floor difference is exactly \(\lfloor2X\rfloor-\lfloor X\rfloor\). The signed test is uniformly bounded by \(128/t\). For example the inherited reciprocal mass bound gives \(W_I<19\), and \(\prod_{n\ge7}(1-n^{-2})^{-1}=7/6\) gives \(S_A\le(27/100)(7/6)W_I\), sufficient since \(z\ge13/200\). The AP reserve uses \(128/t\) in place of \(1/t\). The periodic-head and integer-denominator conversion fit in the two reserved units. At fixed \(Q\) the raw envelopes and degree energies decrease with \(c=.99\log X\). The high-band allocation uses the full onset envelopes frozen at the left endpoint. The actual prefix remainders need no monotonicity assumption.

### Exact receipts

Complete tail entries are upward ceilings in units of \(10^{-24}\). The other payments are in units of \(10^{-18}\).

| \(\log_2 X_0/2^{50}\) | Two complete tail ceilings | Tail charged | Low signed, safe / physical | Total payment, safe / physical |
|---:|---:|---:|---:|---:|
| 2048, old \(2^{26}\) cut | 2618767959 / 2612952226 | 2620000000 | 112160557 / 72300716 | 1239235463 / 1016160723 |
| 2048, new \(2^{28}\) cut | 2618767959 / 2612952226 | 2620000000 | 141307973 / 91088933 | 1068668446 / 873035956 |
| 1850, new \(2^{28}\) cut | 3004924012 / 2998153993 | 3020000000 | 150690910 / 97137310 | 1169646615 / 962320317 |

The final numerator is \(224201585006408+\text{total payment}+2\) over \(10^{18}\). The two scalers agree on the individually rounded rows as well as the once-rounded total.


## Independent replay

Use Python 3.10+ and the pinned Wave 309 source archive, at index commit `3e6806bbb1e4439e00f007d05ef9d2c1d31435e4`, with W309 pointing to its `analysis/research-index/wave-309` directory.
```sh
python3 -I -B low_degree.py
python3 -I -B guards_1850.py
python3 -I -B invoice.py "$W309"
```
The two complete directed tail calculations at the earlier modulus are labelled `2048` by the inherited small-clock branch argument, not because they use the later `Z`: the earlier call uses the actual `Z=28*2**54`, `H_3=27554**2`, `H_5=12000**2`. In the earlier window the exact scalers agree on every outward row and on 1,169,646,615 and 962,320,317 once-rounded payment ticks. The low calculation uses the conservative larger s=61 value of c_star; the actual earlier c_star is 2501617/500000. The separate guard includes exact lower logarithms, true inflated modulus cap, original axis floor and original AP/lattice reserves. The numerical estimates do not imply pointwise universality.
