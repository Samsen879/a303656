# Q4 d=65. Averaging the isolated boundary against the actual complete-frequency kernels

Use the original simultaneous shifts of [#2667](https://github.com/Samsen879/a303656/pull/2667) and the complete-coefficient branch profiles already proved in [TWO-ATOMS.md](../q4-two-atom-average-increment/TWO-ATOMS.md). This increment only changes the averaging of the slanted boundary. It uses no new local prime-power estimate.

Keep \(m,m'\asymp X^{3/8}\), \(Q=mn,\ Q'=m'n'\), \(n,n'\asymp T\asymp X^{4/5}\), and \((m,n)=(m',n')=1\). As in the base result \(P\asymp X^{47/80}\), \(B=|J|\), \(P\ll B\le L_*\asymp X^{57/80}\). Write \(H_0=T/m\), \(L_0=B/m\); the corresponding right scales are comparable. These are displacement scales. The physical width stays \(H=CX^{2/3}\).

A Fourier branch on the left has a generic divisor \(D\mid h\), a frequency-class modulus \(q\mid n\), distinct from the physical prefix variable, and coefficient weight \(w=\sqrt D\,u\), where \(u\le\sqrt q\). For fixed \(h\) it restricts the complete index \(a\) to a bounded number of classes mod \(q\); for fixed \(a\) it restricts \(h\) to a bounded number of classes mod \(q\). Assume \((D,q)=1\). Use \(D',q',w'=\sqrt{D'}u'\) on the right with the identical requirements. Empty exceptional branches have \(q=1,u=1\). These are exactly the properties of the existing profiles: exceptional classes impose congruences \(b(a)h^2=\kappa\) at the selected depths, with zero or two local roots on units, and the common CRT twist \(b(a)\) has unit slope. The branch weights have \(u\le W_L^{1/4}\), \(u'\le W_R^{1/4}\), where \(W_L,W_R\) are the respective squareful parts already under consideration. The odd-exponent normalization is included in \(u,u'\).

The new estimate recovers the original signed full-width saving \(X^{-3/160+\epsilon}\) throughout these profiles, even in the abstract case \(W_L,W_R\ll T\). In particular it removes the previous same-side \(1/64\) loss when the product is \(O(T)\). This is conditional on the original split and complete-coefficient profiles. It asserts no existence of large atoms. The two signed endpoint weights, the literal selector, both phase classes, both unequal shared layers and the original \(53/77\) windows all remain in the exact sum.

## Hard Fourier kernel on a progression

Put \(E_D(t)=\min(CD,\|t\|^{-1})\) with fixed \(C>0\) covering the original interval lengths. Use the continuous value \(CD\) when \(t\) is integral. For a literal consecutive integer interval \(I\) write \(\mathscr D_I(t)=\sum_{x\in I}e(xt)\). The exact finite geometric sum gives \(|\mathscr D_I(t)|\ll E_D(t)\) if \(|I|\ll D\), uniformly in both endpoints.

For \(q\mid n\) and any class \(\eta\bmod q\), let
\[
 F_{n,q,\eta}(\theta)=\frac1n
       \sum_{\substack{a\bmod n\\a\equiv\eta\bmod q}} E_T(\theta+a/n).
\]
It is bounded by \(O(\log(2T))\) pointwise, since it is at most the full grid sum and \(n\asymp T\). Also
\[
 \int_{\mathbb R/\mathbb Z} E_B(\theta)F_{n,q,\eta}(\theta)\,d\theta
       \ll \log^2(2T)\left(\frac1q+\frac BT\right). \tag{1}
\]
Indeed
\(\int E_B(t)E_T(t+x)\,dt\ll\log(2T) E_B(x)\).
For \(\|x\|\le B^{-1}\) this follows using the supremum \(O(B)\) on the first factor. Otherwise at least one of \(\|t\|\), \(\|t+x\|\) is at least \(\|x\|/2\). Use the corresponding bound \(O(\|x\|^{-1})\) and integrate the other factor. The \(a\)-progression is a translate of the grid of spacing \(q/n\), so
\[
 \frac1n\sum_{a\equiv\eta(q)}E_B(a/n)
     \ll \frac{\log(2T)}q+\frac Bn .
\]
This counts a nearest point or two separately and uses the harmonic sum on the rest. There is no restriction on \(\eta\). Using the pointwise bound on the other grid in (1), and choosing the larger class modulus, gives
\[
 \int E_B(\theta)F_{n,q,\eta}(\theta) F_{n',q',\eta'}(-\theta)\,d\theta
 \ll \log^3(2T)\left(\frac1{\max(q,q')}+\frac BT\right). \tag{2}
\]
The progression translates and the unit phases from interval starts can be arbitrary in this kernel estimate. In the joint displacement lemma the completed grid centers \(\theta+a/n\) and \(-\theta+b/n'\) are common across the displacements, as ensured by the exact linear-phase difference in #2667. The \(B/T\) term cannot be dropped uniformly: even singleton aligned Fourier classes have a common central interval of length comparable to \(1/T\) where the three normalized kernel factors have product of order \(B\). No cancellation or separation of the two grids is assumed in (2). The lower bound for this kernel term also holds for broad residue progressions that contain aligned nonzero frequencies: take \(a=1,b=-1\), \(n,n'\asymp T\), intervals of length \(cT\) for a sufficiently small fixed \(c\), and \(|\theta|\le c/T\). Dephase by the literal starting integers. Both normalized Dirichlet factors then have magnitude \(\gg1\), while the selector has magnitude \(\gg B\). Thus a gap between the two grids or deletion of exceptional near-zero modes would be an extra hypothesis. This is a lower bound for the positive kernel budget.

## Joint frequency and displacement average

Use the true nonzero difference support
\[
 \mathcal S=\{(h,k):0<|h|,|k|\ll H_0,\ |hm-km'|\ll B\}.
\]
The original shift-set cardinality is comparable to \(H_0L_0\). For one fixed branch pair define its normalized majorant as the integral against \(E_B(\theta)\) of the two grids in (2) summed over \((h,k)\in\mathcal S\) with \(D\mid h,D'\mid k\), with weight \(ww'\) and normalization \(1/(H_0L_0)\). Grids may depend on \(h,k\) by their eligible classes; missing classes contribute zero. The proof gives the following bound for that majorant, up to logarithmic factors:
\[
 O\left(1+\frac{u+u'}{\sqrt{H_0}}+\frac{uu'}{H_0}
       +\frac{uu'}{\sqrt{H_0L_0\max(q,q')}}+\frac1{L_0}\right). \tag{3}
\]
The saving is in the last isolated contribution of the former bound \(uu'/L_0\): its large-grid portion now costs \(uu'/H_0\).

First count at fixed \(a,b\). The CRT classes for \(h,k\) have moduli \(r=Dq,\ r'=D'q'\). The old two-order count is
\[
 N_{a,b}\ll \frac{H_0L_0}{rr'}+\frac{H_0}{\max(r,r')}
             +\frac{L_0}{\min(r,r')}+1.
\]
Since \(D,D'\ll H_0\) on the nonzero support, multiplying by \(ww'\), dividing by \(H_0L_0\), integrating and summing the full grids yields
\[
 O(\log^3(2T))\left[1+(u+u')/\sqrt{H_0}+U\right],
 \qquad U=\frac{\sqrt{DD'}\,uu'}{H_0L_0},
\]
where \(U\) is the isolated-pair term. This uses \(w\le\sqrt r\), \(w'\le\sqrt{r'}\); for the L-term charge only the weight on the larger modulus.

Alternatively count the displacements first, with their exact generic divisibilities and the slanted cut. After discarding their exceptional *frequency* restrictions for the purpose of counting the displacement pairs, the count is
\[
 N_{D,D'}\ll \frac{H_0 L_0}{DD'}+\frac{H_0}{\max(D,D')}.
\]
Here it matters that the first enumerated variable is a centered nonzero multiple. Counting \(h\) first gives \(O(H_0/D)\) rows, with \(O(L_0/D'+1)\) columns in each translated interval. Counting \(k\) first gives the other bound. There is no additive row \(+1\) in this count. Use (2) separately for each such pair, with its actual eligible frequency classes. After weighting and dividing, this gives, apart from logarithms,
\[
 V\ll uu'\left(\frac1{\sqrt{DD'}}
         +\frac1{L_0}\sqrt{\frac{\min(D,D')}{\max(D,D')}}\right)
         \left(\frac{L_0}{H_0}+\frac1{\max(q,q')}\right).
\]
As the majorant is bounded in both ways, keep the three non-isolated terms from the first bound and take the minimum of \(U\) with the four positive terms in \(V\). Here \(\min(U,\sum_j V_j)\le\sum_j\min(U,V_j)\). For the density terms use \(\min(U,V_j)\le\sqrt{UV_j}\). The product with the \(L_0/H_0\) density term gives \(uu'/H_0\), and the product with the \(1/\max(q,q')\) density term gives \(uu'/\sqrt{H_0L_0\max(q,q')}\). The two remaining boundary terms are bounded directly by \(uu'/H_0\) and \(1/L_0\), respectively. For the latter use \(uu'\le\sqrt{qq'}\le\max(q,q')\). This proves (3).

The same interchange improves a single axis. For \(k=0,h\ne0\), the actual \(v\)-interval at each fixed \(r\) has length \(O(B)\). The original real linear factors in the autocorrelation subtract to constants, so it has no additional linear twist. Complete it with \(E_B(a/n)\). At fixed \(a\), the normalized displacement count supplies an isolated term \(U_1=\sqrt D u/L_0\) in addition to the \(O(1)\) density part. At fixed \(h\), the progression bound for \(E_B\), and the centered count of \(O(L_0/D)\) nonzero multiples, give the alternative
\[
 V_1\ll \frac u{\sqrt D}\left(\frac{\log(2T)}q+\frac BT\right).
\]
Taking the two geometric means with \(U_1\) bounds the normalized axis by
\[
 O(\log(2T))\bigl(1+u/\sqrt{H_0}+1/\sqrt{L_0}\bigr). \tag{4}
\]
The mirror applies on the other axis. In particular the original shorter \(B\)-length on the axis is essential to this improvement.

## Return to the exact signed stripe

For a fixed true \(z\), near pair and shared classes, the exact difference correlation has
\[
 r\in I\cap(I-km'),\qquad j=v-r\in J\cap(J-(hm-km')).
\]
The two arguments in the original sum are \(z-v=z-r-j\) and \(z-r\). The shift difference cancels the real and shared linear phases in the variable and multiplies by their exact signed constant. Apply circle orthogonality to the literal selector in \(v-r\). It gives its actual translated Dirichlet factor and opposite linear twists on the two variables. Complete those exact intervals on \(n,n'\), including the original starting phases and all unit gates. When bounding this expression use the \(E_B,E_T\) envelopes above, which are valid independently of the literal endpoints. Thus (3) bounds the actual nonzero double-displacement contribution in the simultaneous Cauchy step after summing the branch weights and multiplying by \(\sqrt{nn'}X^\epsilon\). The axes use (4), followed by the literal sum over \(O(T)\) values of the inactive variable. The zero-displacement term still contributes \(O(mm')\) to the bracket. No physical weight \(G(z)\) is translated or replaced.

At the original scales \(H_0\asymp X^{17/40}\), \(L_0\gg X^{17/80}\) and \(u\le W_L^{1/4}\ll X^{1/5}\), \(u'\le W_R^{1/4}\ll X^{1/5}\). In particular \(uu'/H_0\ll X^{-1/40}\) and \(uu'/\sqrt{H_0L_0\max(q,q')}\le\min(u,u')/\sqrt{H_0L_0}\ll1\). All terms in (3), (4) are bounded up to logarithms. Therefore the Cauchy bracket is \(O_\epsilon(X^\epsilon T)\) and the signed estimate is
\[
 |\mathcal C_i(J)|\ll_{s,\epsilon}
  X^\epsilon T\sqrt B\, \mathcal V_i
                 \sum_{z\ {\rm hard}}|G(z)|.
\]
The last sum is over the original physical \(q\) prefix with \(X/32<q\le X/16\), and both signed endpoint weights in \(G(z)\) are evaluated at the true \(z\). At full width \(B\asymp X^{57/80}\) the saving is \(X^{-3/160+\epsilon}\). This is the specified stripe and Fourier branch interface only.

## Exact replay

Run `python3 -IB check_joint_frequency.py --local-only`. The standalone checker includes a translated hard-cut Fourier identity with opposite twists, a literal slanted overlap with isolated weighted classes, and exact coverage of the central grid term. Run without flags for opposite sides and with `--same-side` for the same-side fixture. Its native replay uses the existing two-atom fixtures, keeps their signed full residue phases and both physical ends, and checks the short-axis and joint complete-frequency reassembly on the actual lattice. The proof of the uniform continuum inequality is (1)–(4); the finite controls do not replace it.
