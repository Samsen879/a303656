# A303656 independent audit, Wave 284

**Verified the separate parity refinement.** The strict whole-window exception cap is **224.202270627260 ppm** for every real \(X\ge2^{2^{66}}\), with the integer denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). The new payment is **685,620,850 ticks**, saving **9,838,371** against Wave 283 and **69,502,299** against the frozen #2342 \(s=66\) payment. Both outward arithmetic paths pass. The \(8D_3\) proof uses the **old band upper envelope**; it would be false with the literal unlifted discrepancy in its place. The proof of the first split-five variant retains Wave 283's correction about actual versus bounded orders. [Wave 283](https://github.com/Samsen879/a303656/pull/2368) · [#2342](https://github.com/Samsen879/a303656/tree/44805280456228a4caa32824da7bd8452514b7ab) · [#2219](https://github.com/Samsen879/a303656/tree/829974319f71a3ece53c681ed93c103d74a78942)

## Whole-period projection and finite zero column

Freeze the true winning phase \(\phi\), \(F=ag\), and its low-history sign \(\epsilon=(-1)^{c_0}\); \(g\) is the same head score as in the old certificate. Write \(D=Q_I\) and \(q=5D\mid Q\). With \(\chi\) the quadratic character modulo 5, extended by zero at zero, the frozen multiplier is
\[
 b_\phi(y)=\frac56+\frac16 1_{y=0}-\frac{\epsilon}{6}\chi(y).
\]
Its value is \(2/3\) on exactly the two marked target classes and one otherwise. In the finite profile the shared label law is the literal rectangle, with the same \(c,d\) in every residue read. In the eventual profile at full \(Q\), the 5-axis is zero mod 5 at every post-transient exponent, and the whole base-3 eventual period is divisible by 4 from mod 5. Thus it includes exponent parity. Reducing the full law to \((3^c\bmod D,c\bmod2)\) gives the uniform law of its actual joint orbit, since projection commutes with the native step and each fibre of a cycle has equal size. The 5-axis projected to \(D\) gives its uniform eventual orbit. The finite-law projection is termwise, including repeated shifts. This proves identities on \(q\) by projecting the full profiles \(J_Q,H_Q\) rather than treating parity as an independent coordinate.

The normalized actual norm density at 5 is \(\nu_5(x)=4/5+1_{x=0}\), so for every literal residue \(\ell\)
\[
 \mathbb E_y b_\phi(y)\nu_5(y-\ell)
 =\frac{43}{50}+\frac{1_{\ell=0}}{30}-\frac{\epsilon\chi(\ell)}{30}.
\]
For \(\ell=3^c+5^d\) and \(d\ge1\), \(\ell\not\equiv0\bmod5\) and \(\chi(\ell)=(-1)^c\). For \(d=0\), compare \(\ell=3^c+1\) to that rule. The corrections for \(c\bmod4=0,1,2,3\) are \(\epsilon/15,-\epsilon/15,(1+\epsilon)/30,0\), respectively. In particular \(c=2\bmod4,d=0\) tests the zero-residue term and cannot be covered just by defining \(\chi(0)=0\). This correction occurs only in the finite profile.

For \(\Delta=J_D-H_D\) and \(\Delta_\chi\) the same difference with base-3 exponent weight \((-1)^c\), the exact Haar identity is therefore
\[
 \langle F b_\phi,J_q-H_q\rangle
  = \frac{43}{50}\langle F,\Delta\rangle
    - \frac1{30}\langle\epsilon F,\Delta_\chi\rangle+E_0 .
\]
The correction on the old target is pointwise bounded in absolute value by \(1/(15L_5)\) times the **positive** one-column profile of the finite \(3^c+1\) labels. In fact its individual coefficient can depend on the target phase, so the positive bound is applied before the norm estimate. The column is a Gaussian convolution with a probability law whose Fourier coefficients have modulus at most one. At primitive denominator \(d\mid D\), the squared Gaussian coefficient is \(w(d)/d^2\); there are at most \(d\) such frequencies. Consequently the column has squared Haar norm at most \(W_I\), giving \(|E_0|\le\sqrt{D_{\rm test}W_I}/(15L_5)\). [Frozen Gaussian band normalization](sources/THREE_HALVES_BAND_INTERFACE.md)

## Parity-weighted band norms

Lift a whole conductor \(d\) to \(\mathbb Z/d\times\mathbb Z/2\) with the second coordinate equal to the **actual** exponent parity. This keeps the base-3 preperiod \(e=v_3(d)\) and at most doubles its eventual cycle size. For any such cycle of size \(k\) and length \(L>e\), the squared counting-norm discrepancy is
\[
 \frac{e+e^2/k+r(k-r)/k}{L^2},
 \qquad r=(L-e)\bmod k.
\]
In an old positive band row, the normalized cyclic term is bounded by \(h(k/(L-e))/L\). This retains its \(1/L\) prefactor even after splitting the transient, since \((L-e)/L^2\le1/L\). The nondecreasing frozen \(h\) satisfies \(h(2v)\le4h(v)\). To check it, on \(v\le4u\) use \(h(2v)\le v/2\), with \(u=171573/10^6\). On \(4u\le v\le1/(1-u)\), \(h(2v)\le(1+u)/2\le4u\). Above \(1/(1-u)\) the ratio on the last branch decreases. The old transient envelope \( (e+e^2)/L^2\) is still valid on the lift. Taking the difference of the two parity rows has squared operator norm two. Thus the **bound** for the twisted axis is at most eight times the old positive base-3 axis envelope, and all weight and transient terms in the existing rows are still paid. The terminal all-order bound \(1/L+e^2/L^2\) works for either cycle length, followed by the same parity-row inequality.

Two countercontrols check the exact scope. At \(d=11,L_3=5\), the old untwisted prefix has completed its cycle and its discrepancy is zero. The twisted discrepancy has square \(1/5\) because the signed eventual law vanishes there and the five literal signs occur on distinct states. Thus a multiple of the literal unlifted discrepancy cannot pay the twisted one. Also the twisted constant Fourier mode can be nonzero at \(d=1\) when the literal length is odd. The first frozen positive band includes the empty core and all allowed low factors, so this mode has a payment. At \(s=66\), \(L_3\) is far larger than the at-most-three-step 3-preperiod on \(Q_I\).

For signed axis measures \(A_f,A_\infty\) and ordinary 5-axis measures \(B_f,B_\infty\), expand
\[
 A_f*B_f-A_\infty*B_\infty
 = (A_f-A_\infty)*B_f+A_\infty*(B_f-B_\infty).
\]
Both signed axis laws have \(\ell^1\le1\). Via Young, the weighted band bound is at most \(\sqrt{8D_3}+\sqrt{D_5}\le 3\sqrt{D_3+D_5}\), where \(D_j\) denotes the corresponding old weighted positive envelopes. The comparison is in the ordinary weighted direct sum on primitive denominators after upper-bounding each Fourier energy by full counting Parseval. The old three-halves squared invoice is at least \(3(D_3+D_5)/2\). For the terminal band use the generic \(D_3+D_5\le W_I[(25/9)c^{-1}+(25/27)c^{-2}]\), no larger than half the old pre-three-halves terminal bound. Thus multiplying each old band squared bound by six covers the parity profile. The exact same nested low-history filtrations contain \(\epsilon\). They commute with multiplication by that actual target-dependent sign and preserve each test norm and tail cap. Reusing the certified positive pooling bound, or equivalently rescaling the dual, costs at most \(\sqrt6\,S_{\rm old}\) for the doubled twisted pairing. Combining with the coefficient \(1/30\) and the finite-column error gives
\[
 \left(\frac{43}{50}+\frac{\sqrt6}{30}\right)S_{\rm old}
   + \frac{2\sqrt{D_{\rm test}W_I}}{15(3/5)c}.
\]
[Band caps and pooling](sources/PROOF.md) · [Frozen signed rows and terminal](sources/THREE_HALVES_BAND_INTERFACE.md)

## Physical endpoints, exact controls and scope

Apply the shaped-lattice comparison once to the **actual** positive test \(Fb_\phi\), of period \(q\), on the original label multiset fixed at \(X\). For each label \(\ell\) subtract the closed disks at radii \(\sqrt{2X-\ell}\) and \(\sqrt{X-\ell}\). The Haar error at scale \(1/X\) is at most \(5q/(t\sqrt X)\) since the full positive \(J_q\) has mean one and \(Fb_\phi\le1/t\). The periodic \(H_Q\) comparison costs at most \(Q/(tX)\) because the exact counts differ from \(X/Q\) by less than one and \(H_Q\) has mean one. Multiply by \(X/N\), \(N=\lfloor2X\rfloor-\lfloor X\rfloor\). Only then insert the parity decomposition on the Haar term. An endpoint estimate for a separately signed physical count is unnecessary. The raw bridge has the same \(5m_0\)-period weight as Wave 283 and still uses both endpoints \(X-t,2X-t\) for each distinct-valued pair, span exactly \(X\), with literal multiplicities and the inherited diagonal. The full \(Q\) size, fixed head, physical floor factors, and two reserve ticks are unchanged. All new terms decrease on the half-line, or use the frozen endpoint-valid signed-band bounds. [Shaped-lattice comparison](sources/SHAPED_LATTICE_PROOF.md) · [Shifted pair endpoint range](sources/EPSTEIN_HEIGHT_AP_AUDIT.md)

The independent square-coordinate computation at \(X=5000003/4,D=216,q=1080\) fixes \(L_3=12,L_5=8\) at the lower end, using exact comparisons of rational powers. Recomputing them at \(2X\) would give \(13,9\). The physical denominator is \(1,250,001\), and both copies of the shift 28 are included among all 96 labels. For each label and all ten tested CRT residues, direct enumeration agrees with subtracting the two progression disk counts. The test is the indicator of each old residue with the specified eligible phase, rather than an assertion that it is the frozen chooser winner at this small example.

| Old target and eligible phase | Counts in mod-5 order | \(\epsilon\Delta_\chi\) | Local \(E_0\) | \(216\) times Haar mixed term | Physical minus scaled Haar, in \(10^{-12}\) units |
|---|---|---:|---:|---:|---:|
| \(0,(0,1)\) | 1157, 1157, 1157, 1158, 1158 | \(-1/12\) | \(-1/360\) | \(-43/600\) | \((-134733,-134732)\) |
| \(1,(1,1)\) | 1158, 1157, 1157, 1157, 1158 | \(1/72\) | \(1/1080\) | \(67/5400\) | \((-901491,-901490)\) |

Both Machin-rational intervals pass, with the stated exact numerators \(1407133/(72\pi)-33179/5\) and \(76477/(6\pi)-35879/9\). The smaller native \(D=216,L_3=5,L_5=4\) controls reproduce both stated signs and corrections. Thus these identities provide no fixed sign for the remaining twisted covariance. [Physical receipt](receipts/physical.txt)

The split-five raw charges, profile bound and period enlarge-as-before arguments are inherited from Wave 283. The retained 5-depth is independently checked to be 27 at \(Z=37\cdot2^{59},H_3=59000^2,H_5=10^6\), so the omitted tower starts at \(5^{28}\). The two parity ledger paths give component ceilings \((3690276,393385300,1,12919120,7573752,268052403,1)\) and the single sum ceiling 685620850. The column error costs less than one tick. The strict ratio uses \(224201585006408+685620850+2=224202270627260\) at scale \(10^{-18}\). Run `python3 -I -B verify.py --full` to verify all seals and replay both checks. [Scalar receipt](receipts/scalar.txt)

At \(s=65\) the provided subtraction has been checked exactly: \(529265118439/675-755123149=19556992864/675>28973322\). The separate underlying lower invoice is absent from the pinned \(s=66\) proofs and remains uncertified here. No bound at \(s=65\) follows. The stronger later #2219 \(s=69\) cap and prior #2060 asymptotic record retain their scopes. The #367, #356, #693 and #765–774 priority chains, literal \(C/T\), H91 tenth and the global conjecture retain their prior status.

