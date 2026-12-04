# Gap-24: two-coordinate exact norm Gram estimate at the original starts

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Original fixed-13 residual geometric quantity from the preceding [native fan proof #3650](https://github.com/Samsen879/a303656/blob/b88a34878b5fbab25bfd061cd838531fcfccc759/analysis/gap24-growing-edge-fan-aperture/README.md). Every new estimate here is a normalized RMS across starts, not a pointwise bound.

Grouping both primitive row coordinates by their **exact squared norm** gives a power-saving start RMS for the signed nonzero Fejér guard on a fixed angular block at \(B=X^{2/5}\). It also pays the full geometric contribution of that block at \(B=X^{39/100}\), in start RMS. These estimates average over the original real starts \(Z\in[X/3,X]\). They give no bound at an individual start.

Take \(1/2\le c/q\le3/4\) and \(B\le\sqrt{c^2+q^2}\le2B\). One may require \(q\) to be squarefree. For either original phase, with guard degree \(K=\lfloor X^{1/4}\rfloor\), the results are
\[
\begin{array}{c|l|l}
B & \text{quantity} & \text{normalized start RMS}\\ \hline
X^{2/5} & \text{signed nonzero guard harmonics at either endpoint}
        & O_{C,\epsilon,\xi}(X^{53/80+\xi})\\
X^{39/100} & \text{original fixed-\(13\) residual geometric contribution}
           & O_{C,\epsilon,\xi}(Ha_vX^{-1/40+\xi}).
\end{array}
\]
The first line saves \(X^{1/240}\) against \(H\), before the \(X^\xi\) allowance. Both estimates retain the literal endpoints and original four-disk kernel.

### Joint norm sum and full composite modulus

For primitive \(r=(c,q)\), write \(Q=c^2+q^2\). Let \(A=(a,b)\) be the top row, \(d r\) the bottom row, \(k=24/d\), and \(D=A\cdot r\). Then
\[
 D^2+k^2=Q\|A\|^2,\qquad D\equiv-kq\bar c\pmod Q.
\]
Here the inverse is modulo the **full** \(Q\), since \((c,Q)=1\). The CRT sheet needs the full residue modulo \(MQ\), with \(M=216\cdot13^2\). For top residues \((a_0,b_0)\bmod M\), choose \(u c+v q=1\). The exact residue is
\[
 D_*\equiv u(Qa_0-kq)+v(Qb_0+kc)\pmod{MQ}.
\]
The two dot-coordinate congruences verify this formula even at primes shared by \(M\) and \(Q\). The determinant solutions in the sheet are a translate of \(M\mathbb Zr\).

At a literal physical level \(m\), the normalized endpoint phases are
\[
 -\frac{D_*}{MQ}\ \pm\
 \frac{1}{M\sqrt Q}\sqrt{4m+48-d^2Q-k^2/Q}.
\]
Sum the inverse character \(e(-hD_*/MQ)\) over **both** row coordinates and the compatible phase sheets at each \(Q\), before taking any modulus. The resulting coefficient \(A_{h,Q}\) is independent of \(m\) and satisfies \(|A_{h,Q}|\ll_\xi X^\xi\) by the sum-of-two-squares representation bound. The estimate below uses cancellation from the start integral across different \((h,Q)\); it does not assume equidistribution of the inverse residues.

### Start second moment

Put \(Y=\sqrt X\), \(u=\sqrt{4m+48}/Y\), and \(h\asymp F\). The remaining phase has the form
\[
 \omega\sqrt{u^2-\beta_Q},\qquad
 \omega=\frac{Yh}{M\sqrt Q},\qquad
 \beta_Q=\frac{d^2Q+k^2/Q}{Y^2}.
\]
For two terms, the first-derivative test applies when \(|\Delta\omega|\) dominates \((FY/B)|\Delta\beta|\). Summing its bound over the possible second terms costs \(O_\xi(X^\xi(F+B^3/Y))\) per first term.

In the complementary region the phase difference has second derivative of size \((FY/B)|\Delta\beta|\). On \(|Q-Q'|\asymp D\), there are \(O(1+FD/B^2)\) possible \(h'\) and \(O(1+B^2D/Y^2)\) possible \(Q'\) per \(h'\). The second-derivative integral contributes
\[
 O\!\left(\min\{1,(FD/(BY))^{-1/2}\}\right).
\]
Summing the dyads and applying the Gram row-sum bound gives, for coefficients of size \(O(1/F)\), normalized RMS
\[
 \ll_\xi X^\xi\left[
 B+\frac{B^{5/2}}{\sqrt{FY}}+
 \frac{B^3}{Y}\min\{1,(FB/Y)^{-1/4}\}
 \right].
\]
This controls the exact square root, including near-crossings of its derivatives. [Graham–Kolesnik, elementary derivative estimates](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=6)

The Fejér guard coefficients are \(O(1/K)\), so the summation over \(F\le K\) gives the first row of the table with \(F=K\). Its zero mode costs \(O(B^2/K)\). The guard equals \(1\) at an integer and includes the literal endpoint atoms. On each smoothing ray, the physical level as a function of the start has derivative comparable to one. Changing variables in the start integral and applying Minkowski therefore preserves the RMS estimate for the original smoothing. [Vaaler’s endpoint approximation](https://doi.org/10.1090/S0273-0979-1985-15349-2)

For the principal modes, the literal endpoint difference supplies the separate factor \(\min(1,FW/B)\), with \(W=H/Y\). Differentiation in \(m\) introduces only a uniformly bounded-variation amplitude after extracting that factor, so the same Gram estimate applies. Its largest scale is \(F\asymp B/W\). At \(B=X^{39/100}\) this gives the second row after the physical zero mode and the original Brun coefficient envelope are included. At \(B=X^{2/5}\) the principal estimate reaches the \(H\) scale and gives no power saving for the full geometric sum.


### Details of the Gram summation

Work with one fixed gcd fibre and branch at a time. For two terms write \(A=\omega-\omega'\) and \(D_\beta=|\beta_Q-\beta_{Q'}|\). Since \(\beta_Q=o(1)\), if \(|A|\gg FYD_\beta/B\), the exact first derivative has size \(\gg |A|\), and its variation is \(O(|A|)\). The first-derivative integral bound follows by integration by parts. For each \(h'\), adjacent \(Q'\) change \(\omega'\) by \(\asymp FY/B^3\); summing \(\min(1,1/|A|)\) gives \(O(1+B^3\log X/(FY))\) per \(h'\). This proves the far row sum. In the complementary derivative region the \(\omega(\beta_Q-\beta_{Q'})\) part of the second derivative dominates its \(A\beta_{Q'}\) part, since \(\beta_{Q'}=o(1)\). For \(Q'\ne Q\) its magnitude is therefore \(\asymp FD/(BY)\). The index closeness forces \(|h'-h|=O(FD/B^2)\); for each such \(h'\) it leaves a \(Q'\) strip of width \(O(B^2D/Y^2)\). The near diagonal \(Q'=Q\) has \(h'=h\). In the dyadic row sums expand \((1+FD/B^2)(1+B^2D/Y^2)\); the constant costs at most a logarithm, and every term with a positive \(D\)-power is dominated at \(D\asymp B^2\) even after the \(D^{-1/2}\) factor. There are \(O(FB^2)\) first terms; the coefficient size \(O(1/F)\) then gives the claimed RMS via the maximum row sum. For paired endpoint levels on one smoothing ray, use the integral of the difference derivative between the levels and apply Minkowski with the bounded derivative amplitude.


### Native checks

I verified both phases and both radial branches with
\[
 q=12049\!\!\prod_{\substack{17\le p\le229\\p\ {\rm prime}}}p,
 \qquad n=\lfloor(q/4)^{1/12}\rfloor,\qquad
 X=27n^{30},\quad H=9n^{20}.
\]
Choose \(c\) at or above \(3q/5\) with \(c\equiv1\bmod M\), \(c\equiv7q\bmod25\), and \((c,q)=1\). For phases \(73,181\), use top residue seeds \((223,199)\), \((61,37)\), respectively. Solve \(bc\equiv-24\bmod q\) with the seed residue for \(b\bmod M\), and take its first representatives at or above \(\pm7n^{15}\). With \(a=(24+bc)/q\), the checks give the original phase, \(v_{13}(4m)=1\), and \(X/3\le m-H\le m\le X\). Thus \(m-H\) and \(m\) realize the two literal atoms. The replay has squarefree \(q\), \(25\mid Q\), and \(2\mid(M,Q)\), and verifies the lifted \(D_*\) congruence modulo \(MQ\).

Run `set -o pipefail; python3 -I -B replay.py | cmp - replay.out`. The finite identities do not replace the analytic estimate.

