# Shorter gaps between favorable critical Gap-24 starts

Use the original anchor-hit base pool in either phase \(73,181\bmod216\), with primitive high top \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\) and \(Qw-uz=6\). Keep the residues \(r=0,1,3\bmod5\), the actual split anchors \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), and the original positive Brun weight \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\) on its true anchor hit. All interval atoms are
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),\qquad
 a_{0,i}=A_i+36/A_i-12,\quad J=[U,V]\subset[X/3,X].
\]
Take \(H=CX^{2/3}\), \(L=1+\log X\), \(G=\log\log X\), \(B=H/G\). The window has width \(H\) throughout. Only the interval in which its real start may vary is shortened here.

**Gap bound.** Put \(\Delta_*=X^{5/6+b}L^{30}\). For every real \(J\subset[X/3,X]\) with \(\Delta=V-U\ge\Delta_*\), a fixed positive proportion of starts have
\[
 S_h(Z)-4S_m(Z)\gg H^2/L^4,
 \qquad
 \sum_{\substack{Z<m\le Z+H\\m\equiv\alpha\bmod216}}
                b(m)b(m+24)\gg_\eta H/L^{1+2\log2+\eta}
 \quad(\eta>0\ \text{fixed}).
 \tag{1}
\]
Here \(\alpha\) is the chosen phase, \(b(n)\) is the Boolean indicator of representability by two integer squares, and \(S_h,S_m\) use the original middle band and the exact positive residue-zero profiles defined below. In particular no interval of length \(\Delta_*\) contained in the allowed start range is free of such starts. Uniformly for all the permitted \(b\), \(X^{169/200}\) is also a valid gap bound for sufficiently large \(X\): \(169/200-(5/6+1/87)=1/5800\). This improves the earlier \(GX^{17/20}\) scale. The uniform assertion is over interval locations and gives a positive fraction in each interval; an every-start bound and the stronger distinct Boolean order \(H/\log v\) remain open.

The new estimates are a log-explicit pivot average of the joint anchor completion, its extension to squared weights and all three residues, and a short-start error ledger for the two middle-band edges.

## 1. A thick norm count at the shorter scale

Let \(M^{(k)}_{r,q}(I)\), \(k=1,2\), count the actual anchor-\(q\) norm addresses in the real half-open interval \(I\subset[X/4,2X]\), at residue \(r\bmod5\), with weight \(w_q(A)^k\). There are common nonnegative continuous densities \(\lambda_{k,q}(y)\), independent of \(r\), such that
\[
 \begin{split}
 M^{(k)}_{r,q}(I)&=n_r\int_I\lambda_{k,q}(y)\,dy+
                              O(X^{5/6}L^{24}),\\
 n_0=n_1=2,\quad n_3&=1,\qquad
 \lambda_{1,q}\asymp(qL)^{-1},\quad
 \lambda_{2,q}\ll(qL^2)^{-1}.
 \tag{2}
 \end{split}
\]
The original positive densities are
\[
 \lambda_{k,q}(y)=\sum_{\rho}
 \frac{c_\alpha(\rho)R_q(A)w_q(A)^k}
              {1080 q\sqrt A\sqrt{y-a_0}} .
\]
The sum is over actual tops; \(c_\alpha(\rho)\) counts the true phase marks modulo 216, and \(R_q(A)\) counts actual anchor roots with coincidences counted once. The fixed \(5\)-residue branches add precisely \(n_r\), as \(m=3+2x^2\bmod5\) on this top class in a translated determinant parameter. This gives the original \(2,2,1\) counts without any assumption about the placement of their endpoints. The positive top counts and the \(w_q\gg 1/L\) bound give the lower bound for \(\lambda_{1,q}\). The top-envelope sum gives the upper bounds for both \(k\). [Original first densities](../a303656-gap24-residue-zero-ratio-obstruction/PROOF.md) · [Pinned joint anchor completion](../a303656-gap24-native-f3-variance/PROOF.md)

Here are the log bounds and shared-pivot details needed for the uniform error in (2).

* At fixed \(Q\), the normalized additive Fourier norm of \(R_p(Q^2+u^2)\) is less than \(8\), from the split root formula and the three disjoint quadratic tests at \(A=0,6,-6\). The original single-mark extraction \(P_q\) has coefficients of magnitude at most one in its squarefree variables. Hence its Fourier norm is at most \(\prod_{p\le v}(1+8/p)\ll L^8\); using all primes in this last upper bound suffices. The local factor \(1-R_q/q\) has bounded norm. Thus the Fourier norm of \(w_q^k\) is \(O(L^{8k})\), by submultiplicativity. A fixed \(5\)-residue takes only a bounded number of native branches, with the same Fourier bounds. [Original Fourier extraction and real affine atom control](../a303656-gap24-graded-affine-mean/PROOF.md)
* At \(q\nmid Q\) the literal anchor is the union of the four rational branches from the joint anchor completion, with their pole classes excluded and their \(A=\pm6\) collisions subtracted. For a real affine bottom cut the inverse factor modulo \(Q\) is bounded by the Weil–Estermann factor \(O(\tau(Q)\sqrt{Q(h,Q)})\). The completed \(q\)-factor is \(O(\sqrt{q(h,q)})\); the collision correction with \(u\) fixed modulo \(q\) satisfies the same upper bound. This is one complete prime factor, rather than a separate charge at each \(u\bmod q\).
* At \(q\mid Q\) the native companion digit is retained. Since \((Q,1080)=1\), using a fixed \(z_*\bmod1080\), \(w_*\bmod q\) and \(z=z_*+1080z'\) gives
\[
 z'\equiv \overline{1080}\big((Qw_*-6)\bar u-z_*\big)\pmod{qQ}.
\]
Here \((u,qQ)=1\) by primitivity. The inverse coefficient has gcd bounded by \(6\): modulo \(Q\) it is a unit multiple of \(-6\), and at the extra \(q\)-digit it remains a unit because \(q\mid Q\) and \(q\nmid6\). There are \(O(q)\) actual branches, since each \(u\bmod q\) allows a bounded number of companion roots. This is the same exact shared-digit branch at \(r=0,1,3\).
* In modulus \(P=qQ\) the real affine interval completion costs \(O(L)\). The sawtooth and Fejér frequencies satisfy
\(\sum_{1\le h\le P}\sqrt{(h,P)}/h\le \tau(P)(1+\log P)\). For the Fejér atom bounds this also follows from \(1/P\le1/h\); the constant term is smaller. Thus even with arbitrary real twists and either endpoint convention, an affine piece costs
\[
 O\!\left(L^{8k+2}\tau(Q)^2\sqrt{qQ}\right)
 \quad(q\nmid Q),
\]
and \(O(L^{8k+2}\tau(qQ)^2\,q\sqrt{qQ})\) at a shared pivot, including all its branches. The weights multiply these errors through their Fourier norm. At a strip majorization the weight remains the actual nonnegative \(w_q^k\).

The divisor factors can now be averaged **over the actual pivots**, instead of using \(X^\epsilon\) on each pivot. Since \(\tau(n)^2\le d_4(n)\) and \(\sum_{n\le Y} d_4(n)\ll Y(1+\log Y)^3\), one has
\[
 \sum_{Q\ll\sqrt X}\tau(Q)^2\sqrt Q\ll X^{3/4}L^3,\qquad
 \sum_{\substack{Q\ll\sqrt X\\q\mid Q}}\tau(qQ)^2\sqrt Q
               \ll X^{3/4}L^3/q.
\]
For the second bound write \(Q=qn\) and use \(\tau(q^2 n)\le3\tau(n)\). Thus the extra shared-branch \(q\) is paid by its actual pivot census, even with the arithmetic log cost included. The total for one affine piece is \(O(X^{3/4}\sqrt q\,L^{8k+5})\).

The high-top disk endpoints have second derivative \(O(\sqrt X)\) in \(u/Q\) for all norm levels tested. Use \(K=\lceil X^{1/12}q^{-1/2}\rceil\) affine pieces at both cuts, with positive strips of width \(O(\sqrt X/K^2)\). The strip zero mass is \(O(X/(qL^k K^2))\). Indeed each top contributes the width times its actual bounded root count divided by \(1080qQ\); the positive \(k\)-th top envelope has total \(O(X/L^k)\). For the square envelope this follows from the squarefree expansion of the exceptional product truncated at \(\sqrt L\), with local excess \(O(1/p)\) on \(O(1)\) residue classes, just as for the first envelope. Alternatively one can use \(O(XW^k/L^k)\) for the strips alone, with the same stated error. Both strip edges use the same completed bound and retain both time atoms. Since \(K\ll X^{1/12}q^{-1/2}\), this proves (2), with \(L^{24}\) allowing slack beyond \(8k+5\). The positive top-envelope and short-count inputs are those for the true native chart. [Original square envelope](../a303656-gap24-local-second-moment/PROOF.md) · [Shared-digit inverse branch](../a303656-gap24-graded-affine-mean/PROOF.md) · [Fixed-divisor pivot averaging](../a303656-gap24-critical-common-pivot-tail/PROOF.md)

## 2. Means, second moments, and the original middle-band pruning

Let \(F_r^{(k)}(Z)=\sum_{i:m_i\equiv r(5)}w_i^k{\bf1}_{I_i}(Z)\) and \(F_r=F_r^{(1)}\). The bulk atom is automatic on these high tops for the indicated start range. Fubini in the actual window \(Z<m\le Z+H\) gives
\[
 \mathbb E_J F_r^{(k)}
   =\frac1\Delta\int_0^H\sum_q M^{(k)}_{r,q}((U+s,V+s])\,ds .
 \tag{3}
\]
This also retains the \(J\)-end clipping of each hit. Define the common first normalization without replacing its drift,
\[
 \mu_J=\frac1\Delta\int_0^H\int_U^V
                       \sum_q\lambda_{1,q}(Z+s)\,dZ\,ds\asymp H/L^2 .
\]
For \(\Delta\ge\Delta_*\), the total error in (3) is \(O(H/L^6)\) even using \(O(X^b)\) anchor choices. Thus \(\mathbb E F_r=n_r\mu_J+O(H/L^6)\) and \(\mathbb E F_r^{(2)}\ll H/L^3\), uniformly in the interval location. The actual unweighted short count is \(O(H/q)\) at one anchor and every real start, hence \(O(H/L)\) altogether. Pointwise Cauchy–Schwarz gives \(F_r^2\ll (H/L)F_r^{(2)}\) and consequently \(\mathbb E F_r^2\ll \mu_J^2\). Neither this mean-square step nor the mean used the old \(X^{17/20}\) local start cutoff.

At each \(Z\) let \(S_r(Z)\) count the ordered positive same-residue pair overlaps in the original middle band \(B<|m_i-m_j|<H-B\), with different physical top rows and different anchors. Write \(S_h=S_0+S_1,\ S_m=S_3\), and \(E_r=F_r^2-S_r\ge0\). The pruning at the shorter scale follows directly from the original short survivor count on lengths \(B=H/G\) and (3). At either separation edge, fixing the first actual hit leaves the second norm in at most two intervals of combined length \(O(B)\). Its unweighted anchored count after summing anchors is \(O(B/L)\). In the symmetric pair sum apply \(2w_iw_j\le w_i^2+w_j^2\), then charge using the averaged \(F_r^{(2)}\) bound. These two edges together cost \(O(HB/L^4)=O(\mu_J^2/G)\). For equal anchors use \(\sup_Z F_{q}(Z)\ll HW/(qL)\) and the first mean. For an equal top row there are at most two physical shifts in any one \(H\)-window: the positive and negative quadratic projections each have length \(O(H/X)\) on this chart. Each physical norm has \(O_b(1)\) true anchors. Thus the maximal weight from one row is \(O(W/L)\) and its total pair contribution is at most \(O(\mu_J W/L)\). This count concerns one live window at a time and allows a top to have several shifts across \(J\). Overall
\[
                \mathbb E_J\sum_r E_r\ll\mu_J^2/G.
 \tag{4}
\]
[Fixed-resultant short count for the literal separation edges](../a303656-gap24-local-second-moment/PROOF.md) · [Actual residue-zero comparison and labels](../a303656-gap24-residue-zero-ratio-obstruction/PROOF.md)

## 3. A bounded gap of real starts, with the same Boolean distinction

Set \(D=F_0+F_1-3F_3\). The three actual means give \(\mathbb E D=(1+o(1))\mu_J\) and the second-moment estimate gives \(\mathbb E D^2\ll\mu_J^2\). Since on \(D<\mu_J/2\) its contribution is at most \(\mu_J/2\), Cauchy–Schwarz gives a fixed positive fraction on which \(D\ge\mu_J/2\). The positive identity
\[
 F_0^2+F_1^2-4F_3^2
      \ge \tfrac12(D+3F_3)^2-4F_3^2\ge D^2/2
 \quad(D\ge0)
\]
gives \(\mu_J^2/8\) there. By (4), only \(O(1/G)\) of all starts have \(E_0+E_1>\mu_J^2/16\). On the surviving fixed fraction,
\[
                 S_h-4S_m\ge\mu_J^2/16,
                 \qquad F_0+F_1\ge\mu_J/2 .
\]
All quantities are at the same real start. Since \(\mu_J\asymp H/L^2\) uniformly over the interval location, this defines location-independent lower thresholds and gives the asserted gap bound.

For distinct values use the pinned pointwise weight moment for \(U_Z(m)\), the true sum of active \(r=0,1\) weights at a given \(m\):
\[
       \sum_m U_Z(m)^t\ll_t H W^t L^{2^t-3-t}\quad(t>1).
\]
That moment is on the literal \(H\)-window and has no averaging-length hypothesis. The actual weighted sum is \(F_0+F_1\); Hölder projects it to distinct witnessed \(m\)'s at the same start and gives the exponent \(1+(2^t-2)/(t-1)\), with the fixed \(W\) power absorbed by any positive margin over \(1+2\log 2\). Every retained \(m\) and \(m+24\) has its two genuine representations. Thus the Boolean count in (1) is for actual distinct integers, while the comparison \(S_h-4S_m\) is on the native weighted pair pool. [Pinned pointwise moment and distinct projection](../a303656-gap24-native-boolean-good-starts/PROOF.md#2-distinct-boolean-values-at-the-same-starts)

## Replay and pins

Run `python3 -I -B verify.py` for the exact finite checks. They retain both native phases, all three \(5\)-residues and true anchor labels, verify the actual shared companion digit and divisor-average budget, and check the two literal endpoints and Fubini identity on a shorter real start interval with actual first and square Brun weights. The uniform shortest-gap bound follows from the analytic estimates above.

- [Original good-start and distinct Boolean theorem](../a303656-gap24-native-boolean-good-starts/PROOF.md) · 754bad8ba64cc5eb8017e0816663b926606d5a92085e4bd1e310f74c748c1932
- [Pinned single-anchor complete inverse sum](../a303656-gap24-native-f3-variance/PROOF.md) · bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a
- [Original residue-zero first densities](../a303656-gap24-residue-zero-ratio-obstruction/PROOF.md) · fa64607657200243a9c4629a994d85fed53aee8ca4faeb6f7813f91ae4569af5
