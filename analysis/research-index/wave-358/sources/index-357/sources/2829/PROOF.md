# Finite-window interface for the frozen class-8 mixed score

The scope is \(8\bmod60\) and the one nonconstant rational weight vector published in the two-dimensional certificate. The replay recovers that vector from its pinned stationary-point equations. All arithmetic errors below have explicit finite bounds on each original cut. The unequal-shift estimate retains the uniform pair theorem's undirected analytic constant as a parameter.

## Physical counts and the frozen score

For real \(X\) set \((L,U)=(0,\lfloor X\rfloor)\) or \((\lfloor X\rfloor,\lfloor2X\rfloor)\) and \(W=U-L>0\). Let \(\Lambda=\{(c,d)\ge0:s_{c,d}=3^c+5^d\le U\}\), \(N=|\Lambda|\), and \(J=8\bmod60\). Let \(r(k)\) count \(0\le a\le b\) with \(a^2+b^2=k\), taking \(r(0)=1,r(k)=0\) for \(k<0\). Tags are assigned by the original \(c\bmod4,d\bmod2\), with names given by the eight eventual shift residues modulo \(120\). In particular the two labels of shift \(28\) retain tags \(28,52\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

Write \(A(n)=N^{-1}\sum_\lambda r(n-s_\lambda)\) and \(A_v(n)=N^{-1}\sum_\lambda v_{x(\lambda)}r(n-s_\lambda)\), where \(v\) is the frozen score. It is the stationary point of the exact quadratic branch at seed \((-3/20,9/20)\) of the pinned certificate, with the two centered directions from that proof. This defines the rational weights exactly. The minimum weight is positive and the limiting weighted first moment is \(m=7\pi/(480\cdot8)\). The old directed square-drop lower bound \(d\) belongs to \([0.000031255556441,0.000031255556442]\). The old directed unweighted second cap is \(U_J=0.002315202\). See the source pins and bundled proof.

For a rational score matrix \(S\) on tags, define its finite second contraction
\[
 Q_I(S)=\frac1{WN^2}
 \sum_{\lambda,\nu}S_{x(\lambda),x(\nu)}
       \sum_{\substack{L<n\le U\\n\in J}} r(n-s_\lambda)r(n-s_\nu).
\]
Use \(S_D={\boldsymbol1}{\boldsymbol1}^{\!\top}-vv^\top\) for the square drop \(D_I=Q_I(S_D)\), and \(S_Z=-{\boldsymbol1}{\boldsymbol1}^{\!\top}\) for \(-Z_I=-\mathbb E_J A^2\). All averages here use \(W\). Define \(B_S=\max_{x,y}|S_{xy}|\).

## Terminal strips, first moment and collisions

Put \(C=\lfloor\log_3 U\rfloor,D=\lfloor\log_5 U\rfloor\), calculated by integer powers. The full exponent rectangle has \(R_0=(C+1)(D+1)\) addresses. Its interior with both coordinates below their maxima is eligible, since the two powers are at most \(U/3,U/5\). Thus \(R_0-N\le C+D+1\). The exact total variation distance between the uniform address laws before and after deletion is \((R_0-N)/R_0\). Let \(S_1=\sum_{\lambda\in\Lambda}s_\lambda\). The replay computes \(N,S_1\) by one pass over the two power lists and their cumulative sums. The elementary explicit upper bound
\[
 S_1\le (D+1)\frac{3^{C+1}-1}{2}+(C+1)\frac{5^{D+1}-1}{4}
\]
implies \(S_1/(WN)=O(1/\log U)\), since \(W\ge U/2\) on both cuts. The exact unequal-pair availability is
\[
 {\cal A}_I(q)=(U-q+1)_+-(L-q+1)_+,\qquad q=\max(s_\lambda,s_\nu).
\]
The zero atom is included. Its deficiency satisfies \(0\le W-{\cal A}_I(q)\le s_\lambda+s_\nu\). Averaged over all ordered labels and divided by \(W\), the deficiency is at most \(a_I=\min(1,2S_1/(WN))\).

For clarity the weighted first moment also has an explicit error. In one residue pair of vector coordinates modulo \(60\), center \(60\)-squares on the points of the lattice coset. The area error in counting a canonical wedge of radius \(R\) is covered by a \(60\)-neighborhood of the wedge boundary. The two segment tubes and the entire circle annulus give a bound \(20\cdot60R+12\cdot60^2\). After dividing by \(60^2\) this is \(R/3+12\) per coset. It also covers the origin at zero radius. For negative cut \(k\), use the empty count. Write
\[
 \rho_{\max}=\max_{j\bmod60}60^{-2}\#\{(a,b)\bmod60:a^2+b^2\equiv j\}.
\]
The boundary error for any one shifted norm class on an initial endpoint is at most \(C_U=60^2\rho_{\max}(\lceil\sqrt U\rceil/3+12)\). For two endpoints it is at most \(2C_U\). For the main lengths use \((U-s)_+-(L-s)_+\) and bound the deficiency by \(s\). With \(V=\max_x v_x\), \(\mu=\pi/8\), and the phase discrepancy \(\tau_1\) defined below, the result is
\[
 \left|\mathbb E_J A_v-m\right|
 \le V\left\{\frac{2C_U}{W}
       +\mu\rho_{\max}\left(\frac{S_1}{WN}+\tau_1\right)\right\}.
\]
Indeed \(v_x\rho(8-s)\) has range in \([0,V\rho_{\max}]\) before and after passing to the limiting augmented phase law. The numerical error uses a rational upper bound for \(\mu\).

Write \(M_s=\#\{\lambda:s_\lambda=s\}\). There is the explicit coincidence bound
\[
 Q_{\mathrm{eq}}=\sum_s M_s^2\le N+D(D+1).
\]
For any distinct equal-shift labels order them by \(c<c'\), so \(d>d'\). The identity \(3^c(3^{c'-c}-1)=5^{d'}(5^{d-d'}-1)\) determines \(c=v_3(5^{d-d'}-1)\) from \(d,d'\). The remaining \(c'\) is unique if it exists. There are at most \(\binom{D+1}{2}\) unordered coincidences. This improves the count by using the exact valuation rather than a range of possible \(c\)'s.

For the equal-shift correlation itself, let \(R=\lfloor\sqrt U\rfloor\). The following bound is elementary:
\[
 B_2(U)=(R+1)^2+8U(2+\lceil\log_2R\rceil),\qquad
 \sum_{0\le k\le U} r(k)^2\le B_2(U).
\]
Indeed equal canonical vectors contribute at most \((R+1)^2\). For distinct vectors write their difference as \(g e\), \(g\ge1\), \(e\) primitive signed. The wedge inside radius \(\sqrt U\) has diameter at most \(\sqrt U\), because its angle is at most \(\pi/4\). Hence there are at most \(\sqrt U/\|e\|\) choices of \(g\). Their vector sum lies on the perpendicular line within a wedge of diameter \(2\sqrt U\), with its parity fixed by the difference. Integer steps on the line have length \(\|e\|\), and the parity constraint doubles the step. Thus there are at most \(1+\sqrt U/\|e\|\) sums. The sup-norm shell \(j\) has \(8j\) integer vectors and \(\|e\|\ge j\). Summing gives \(8U+8U\sum_{j\le R}1/j\). The harmonic bound \(1+\lceil\log_2 R\rceil\) follows from dyadic blocks. The signed repeated-shift cost in \(Q_I(S)\) is therefore at most
\[
 E_{\rm eq}(S)=\frac{B_S(N+D(D+1))B_2(U)}{WN^2}.
\]
This tends to zero as \(O(1/\log U)\) on either cut.

## Explicit fixed-modulus prefix discrepancy

For a divisor modulus \(r\), lift to \(M=\operatorname{lcm}(r,120)\). Each augmented axis consists of \(b^c\bmod M\) with the original exponent class mod \(4\) for \(b=3\) or mod \(2\) for \(b=5\). Its head length is \(h=v_b(M)\) and eventual period \(p=\operatorname{ord}_{M/b^h}(b)\), using period \(1\) at modulus \(1\). These periods already record the tag phases because \(M\) includes \(5\) for the base-\(3\) order, and \(3\) for the base-\(5\) order. The distinct head states have disjoint support from the cycle. If the exponent interval has length \(n\), write \((n-h)_+=qp+j\), \(0\le j<p\). Its exact distance from the uniform cycle law is
\[
 1-j\min((q+1)/n,1/p)-(p-j)\min(q/n,1/p).
\]
This is the overlap of the two measures, including the case \(n<h\). Let these distances be \(\tau_{3,r},\tau_{5,r}\) for the two rectangle axes. Product coupling, deletion of the terminal strip and pushforward give the one-label bound
\[
 \tau_r=\min\left(1,(R_0-N)/R_0+\tau_{3,r}+\tau_{5,r}-\tau_{3,r}\tau_{5,r}\right).
\]
The pushforward records the actual shift modulo \(r\), actual shift modulo \(120\), and original tag jointly. Actual residue and tag can differ on a transient axis. The limiting augmented law is supported on equality of these two coordinates. Two ordered independent draws of labels have total variation at most \(2\tau_r-\tau_r^2\) from the corresponding limiting product law.

Use \(T_0=4096\) for the published prefix cutoff. In the pinned positive expansion an allowed divisor \(r\) has weight \(a_r\le3/(8r)\), and the coefficient kernel \(K_r\) is bounded by \(2\). The latter follows from the dyadic factor at most \(2\) and both odd factors at most \(1\). The signed collision integrand \(S_{xy}K_r\) times the collision indicator has absolute value at most \(2B_S\) and oscillation at most \(4B_S\). Moving from the limit to the finite phase law thus pays \(4B_S(2\tau_r-\tau_r^2)\). Removing equal numerical shifts from the prefix pays at most \(2B_S Q_{\rm eq}/N^2\), and inserting the exact availability pays \(2B_S a_I\). These are differences in the main term. The physical equal-shift correlation was accounted for separately above. A total explicit prefix error is
\[
 E_{\rm pre}(S)=2B_S\sum_{\substack{r\le T_0\\r\ {\rm allowed}}}a_r
     \left(a_I+\frac{N+D(D+1)}{N^2}+2(2\tau_r-\tau_r^2)\right).
\]
For fixed \(T_0\) all these terms tend to zero. The formula preserves the joint phase law throughout.

## Finite signed tail and its harmonic cost

Let \(E\) be the sum of the four pinned order envelope caps for \(r>T_0\), which bound the corresponding sums of \(a_r/\ell_r\) with \(\ell_r=\operatorname{ord}_{r/3^{v_3(r)}}(3)\). Let \(\mathcal L_{\rm pin}(S)\) be the published directed tail loss, computed with the same four type multipliers, top two nonnegative adverse weights per row, and maximum over the two \(5\)-types. Use
\[
 e=(D+1)/N,\qquad b=\#\{\lambda:c=0\ {\rm or}\ d=0\}/N,\qquad
 \delta=\sum_x(f_x-1/8)_+ ,
\]
where \(f_x\) is the mass of eligible nontransient labels of tag \(x\), divided by \(N\). All are exact finite quantities. In any collision residue, the mass of all labels is at most \(1/\ell_r+e\): for each \(d\) the admissible \(c\)'s form an interval, and a collision restricts \(c\) to at most one class modulo \(\ell_r\). Intersecting with a tag restricts this interval to a mod-\(4\) progression. Thus the nontransient mass in one tag and residue is at most
\[
 \frac{1}{2\ell_r}+\frac{4(f_x-1/8)_+}{\ell_r}+\frac{D_x}{N},
\]
where \(D_x\) counts the possible \(d\)'s for that tag. Indeed its period among the progression is \(\ell_r/\gcd(4,\ell_r)\). The sum of \(D_x\) over tags is at most \(4(D+1)\).

For a given collision residue and second tag, clip the first-tag masses to \(1/(2\ell_r)\) and then, if necessary, remove mass until their sum is at most \(1/\ell_r\). The total removed is at most \(4\delta/\ell_r+5e\), using the preceding bounds. The remainder permits exactly the previous top-two-row bound. In averaging over the second tag, replacing \(f_y\) by \(1/8\) costs at most an extra \(2B_S\delta/\ell_r\), because the row contribution is bounded by \(2B_S/\ell_r\). For pairs with either label transient, fix that label and use the all-label residue bound for the other. Their total adverse cost is at most \(2B_S\cdot 2b(1/\ell_r+e)\) per modulus. The adverse terms can discard the availability factor because it is in \([0,1]\). These estimates bound the finite negative tail up to a secondary cutoff \(T\ge T_0\) by its pinned loss plus
\[
 2B_S\left((5\delta+2b)E+
           (5+2b)e\,\frac38\lceil\log_2(T/T_0)\rceil\right).
\]
Here the harmonic sum is bounded by consecutive dyadic blocks starting at \(T_0\).

For \(r>T\), the nonzero gap \(h\le U\) has at most \(A_k U^{1/k}\) divisors, with \(k\ge2,\ A_k=(2k)^{2^k}\). To verify this, for \(p\ge2^k\) use \(j+1\le2^j\le p^{j/k}\). At any smaller prime,
\((j+1)p^{-j/k}\le (1-p^{-1/k})^{-2}\le (2k)^2\) by the geometric derivative series and \((1-1/(2k))^k\ge1/2\). There are at most \(2^{k-1}\) smaller primes. Thus the high tail charged absolutely contributes at most \(2B_S\cdot3A_k\lceil U^{1/k}\rceil/(8T)\), or zero when \(T\ge U\). Call the two explicit surcharges together \(E_{\rm tail}(S;T,k)\).

This identifies the finite cost of using the asymptotic signed envelope. The harmonic term is the uniform cost of incomplete exponent periods. Simply inserting the limiting envelope at fixed finite \(U\) would omit this term. For example, with \(T=\max(T_0,\lceil U^{2/k}\rceil)\) and fixed \(k\), the large-divisor term vanishes as \(U\to\infty\), while the limiting upper bound for \(e\lceil\log_2(T/T_0)\rceil\) is \(2\log_2 3/k\). Taking larger fixed \(k\) then makes this correction arbitrarily small. These explicit estimates are conservative at finite \(U\).

## The remaining analytic parameter and the support inequality

Let \(P\) be the exact limiting joint prefix matrix. For either physical cut, the interface is
\[
 Q_I(S)\ \ge\ \langle S,P\rangle-\mathcal L_{\rm pin}(S)
  -E_{\rm pre}(S)-E_{\rm eq}(S)-E_{\rm tail}(S;T,k)
  -B_S C_\epsilon \frac{(1+U)^{15/16+\epsilon}}{W}.
\]
Here only \(C_\epsilon\) comes from the pinned uniform unequal-shift pair estimate. The theorem uses \(O_\epsilon((1+(U-q)_++|s-t|)^{15/16+\epsilon})\), which is at most the indicated power of \(1+U\) for eligible shifts. Its integer availability formulation is used directly. Summing over at most \(N^2\) unequal labeled pairs supplies the displayed normalization. The source proves uniformity and the saving exponent, with no numerical value for this constant. Pricing the completed-sum, geometric approximation and divisor-summation constants in that analytic estimate remains necessary for this interface to supply a concrete onset. The arithmetic tail costs and their decay are explicit independently of it.

For the frozen score, take errors \(E_D,E_Z\) from this interface for \(S_D,S_Z\), respectively. Then \(D_I\ge d-E_D,\ Z_I\le U_J+E_Z\). If \(m_{\rm low}>0\) is a verified lower bound for the finite first moment \(\mathbb E_J A_v\), Cauchy–Schwarz gives the deterministic perturbation bound
\[
 p_I\ge \frac{m_{\rm low}^2}{U_J-d+E_D+E_Z}.
\]
All quantities measure the same physical window. The denominator bounds the positive second moment of \(A_v\). The synthetic three-atom example in the replay has unweighted heights \(0,1,3\) and masses \(1/2,1/4,1/4\), with the positive heights reweighted to \(2,2\). Mean \(1\), second \(5/2\), drop \(1/2\), first lower bound \(39/40\), and each second error \(1/20\) give a certified \(507/1120>2/5\), the coarse floor.

At the actual two cuts of \(X=2^{2048}+3/4\), the replay obtains weighted first-moment errors below \(0.000202\) on both. The label TV from the terminal strip is below \(0.000003503490\) on the initial cut and zero on the dyadic cut, and the joint mod-\(25\) label TV is below \(0.006282\) on both. This address computation needs only the power lists, without an integer or norm scan. The explicit fixed-prefix, repeat and tail errors are also printed. Their combined bound at this example does not reach the small published square-drop margin. This calculation certifies individual real error terms without asserting a finite support onset.

## Replay

The standard-library replay reconstructs the frozen rational weights and the earlier directed drop. On the native cuts at \(X=301/4\) it checks the signed finite prefix directly for several moduli using actual residues and original tags, tests the single-modulus directed tail correction, and checks the repeated label counts and first-moment lattice bound.

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    python3 -B verify.py --recheck-order | diff -u ORDER_REPLAY.txt -
    sha256sum -c SHA256SUMS
