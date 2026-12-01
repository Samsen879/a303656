# A303656 independent audit, Wave 281

**The exact signed Brun low-conductor estimate passes on the fixed smooth bulk cutoff, including rows sharing primes with \(108d\).** For each fixed \(C>0\), \(H=CX^{2/3}\), \(Z\in[X/3,X]\), and each original phase, the absolute contribution of \(0<|h|\le qK\) with \(f=d/(d,h)\le F\) is
\[
O_{\varepsilon}\!\left(HX^{-1/4+\varepsilon}(FK)^{3/2}\right),\qquad q=108d .
\]
The constant depends on \(C\), uniform cutoff bounds and fixed polynomial size bounds for the parameters. The estimate applies to the phase sum and difference as well. Taking \(F=K=X^{1/14}\), or \(f=1\) and \(K=X^{1/7}\), saves \(X^{1/28-\varepsilon}\). It is compatible with \(v=X^{1/100}\) and uses the original coefficients. The signed remainder at higher frequencies and on the complement of the cutoff remains open.

The pinned #2341 input was checked for the signed polynomial, normalization, true two-endpoint zero mode and the convolution-minorant countercontrols. Pinned #2346 and its independent rational replay give a strictly negative paired term above the chamber, with actual phase-181 witness \(m=34179236461\). That is one pair \(h,-h\) in the phase difference. Its existence gives no aggregate sign or every-window Boolean conclusion. [#2341](https://github.com/Samsen879/a303656/tree/02375213fdf29c98b6a377e68ec123abc017d367/analysis/r5-p4-actual-brun-critical-window-obstruction) · [#2346](https://github.com/Samsen879/a303656/tree/89f5c7c5b79757626c8f3c776db6534e0119f6dd/analysis/r6-native-negative-critical-paired-mode)

## Native phases and physical endpoints

For \(m\equiv1\bmod4\), order the odd coordinate first in both squared representations, and put
\[
N=\begin{pmatrix}(x+u)/2&(y+v)/2\\(v-y)/2&(x-u)/2\end{pmatrix}.
\]
This chooses a quarter of both ordered orientation counts together. Exactly half of those choices make the first entry odd. Because \(m,m+24\) agree modulo 8, the two even coordinates \(v,y\) agree modulo 4, and the two off-diagonal entries are even. Thus the original multiplicity is eight times the canonical matrix count; \(\det N=6\) and \(m=\|N\|^2-12\). Writing the top row as \((gs,gt)\) gives \(g=1,3\), \(n=6/g\), \((s,t)=1\), \(s\) odd and \(t\) even. The determinant forces \(e=2\bmod4\), and the phase sign is \((-1)^{(gt+c)/2}\). The odd gates are \(\|N\|^2=4\bmod27\) and \((\|N\|^2)^2=144\bmod d\).

In the coordinate \(x_c=c/s\), completing the square gives
\[
\|N\|^2=g^2A+A(x_c+\xi)^2+n^2/A,\quad A=s^2+t^2,\quad \xi=nt/(sA).
\]
The two intervals for the signed displacement \(x_c+\xi\) have radii \(F_Y=\sqrt{(Y+12-g^2A)/A-n^2/A^2}\) at \(Y=Z,Z+H\). The center of \(x_c\) is \(-\xi\). With the convention \(e_q(u)=e^{2\pi i u/q}\), Poisson summation on the progression of step \(q\) therefore gives the positive prefactor \(e_q(h\xi)\) multiplying the two endpoint sines in the candidate. Symmetric Fourier summation gives each atom weight \(1/2\). For the original half-open interval \((Z,Z+H]\) subtract half the lower atom and add half the upper one. At either real endpoint at most one integer value is involved. Summing its true Brun divisor coefficients in absolute value costs \(O_\varepsilon(X^\varepsilon)\) by \(r_2(m)\le4\tau(m)\), \(|a_d|\le1\) and the divisor bound. The same applies with a bounded row cutoff. This is a separate correction to the full Fourier expression.

The cutoff is uniformly bounded, with \(t\)-derivative \(O(X^{-1/2})\), supported on \(s\asymp\sqrt X,\ |t|\ll\sqrt X,\ A\asymp X,\ Z-g^2A\gg X\). In particular both radicands are positive for large \(X\); sign symmetry handles negative \(s\). Uniformly on its support, \(F_Y,\partial_t F_Y,\partial_Y F_Y,\partial_t\partial_Y F_Y\) have bounds \(O(1),O(X^{-1/2}),O(X^{-1}),O(X^{-3/2})\), respectively. For \(h\ne0\), integrate the difference of the sines in \(Y\) before taking absolute values. It gives \(A_0=H/(Xq)\) for the multiplier and \(A_0B/s\) for its \(t\)-derivative, \(B=1+|h|/q\). Differentiating the two unpaired endpoints would lose this estimate.

## CRT, parity and split graph norm

Let \(q=q_1q_2\) with \(q_1=bu,\ b\in\{1,27\},\ u=(s,d)\), where \(q_1\) contains the entire prime-power factors of \(q\) at primes dividing \(s\). Set \(M=sq_1\). The prerequisite \(\gcd(t,s)=1\) gives \(\gcd(t,M)=1\); no inverse of \(t\) at a nonunit is taken. For each \(e_*\bmod q_1\), \(c\equiv(se_*-n)\bar t\bmod M\) sets the literal bottom-right entry mod \(q_1\). This is a bijection onto the \(q_1\) lifts of \(-n\bar t\bmod s\), including when \(v_p(s)>1\). The other congruence \(c=c_*\bmod q_2\) is coprime to \(M\). CRT gives
\[
e_{sq}(hc_0)= e_{q_2}(hc_*\bar M)\,
 e_{q_1}(he_*\bar t\,\bar q_2)\,e_M(-hn\bar q_2\bar t).
\]
When \(q_1=1\), this is the coprime row formula. For fixed \(s,h,d\), the local factor outside the inverse sum is periodic in \(t\bmod q\). It has a bounded extension to all \(t\bmod q\), setting undefined local terms at shared nonunits to zero. The completion still imposes the full \(\gcd(t,M)=1\).

The modulus \(4\) is in \(q_2\) and its CRT multiplier is odd. With \(t,c\in\{0,2\}\bmod4\), summing over \(c\) gives \(1+(-1)^h\) for the phase sum and \((-1)^{gt/2}(1-(-1)^h)\) for the difference. The mod-4 Fourier transform in \(t\) has the same support parity as \(h\) in each sector. An individual phase is a linear combination of these sectors.

At a split \(p\mid d\), factor the condition \((\|N\|^2)^2=(2gn)^2\) using either
\((gs+e)^2+(gt-c)^2\) or \((gs-e)^2+(gt+c)^2\). Both \(g,n\) are units. For \(s\ne0\bmod p\) the four graphs in the candidate result. Each of the two poles drops two graphs. Away from the poles, a collision cannot occur between graphs with the same \(\epsilon\); for opposite \(\epsilon\) it requires \(A=\pm n/g\), with at most four \(t\) values and one duplicate each. For \(s=0\bmod p\), \(c=-n/t\) and the graphs are \(e=\eta i_p gt+\epsilon i_pc\). Here \(t=0\) is excluded and the overlaps require \(t^2=\pm n/g\), again at most four single duplicates. Hence at \(p\mid h\) the counting coefficient is the constant 4 minus an integer defect with total mass at most 8 in either case. With Fourier coefficients normalized by \(1/p\), the defect has Fourier \(\ell^1\) at most its mass, giving the bound 12 including the constant. At \(p\nmid h\), the local weight is a sum of at most four unit complex numbers, so Parseval and Cauchy–Schwarz give \(4\sqrt p\). The mod-4 and mod-27 factors cost a constant. Multiplying the local norms by CRT gives \(O(12^{\omega(d)}\sqrt f)\).

## Completion and frequency resonance

For each frequency \(a/q\) in the periodic \(t\)-weight choose a nearest \(j_0/M\), and absorb \(\exp(2\pi i(a/q-j_0/M)t)\) into the smooth weight on the integers. Its derivative contributes \(O(A_0/M)\). Periodize this product after the modulation. Its support before periodization has length \(O(s)\), so each residue gets only \(O(1)\) summands, including the case \(q_1=1\). With the normalized Fourier coefficients and centered indices \(j\bmod M\), discrete Parseval applied before and after a one-step difference gives
\[
\|\widehat w\|_2\ll A_0q_1^{-1/2},
\qquad
\big\||j|\widehat w(j)\big\|_2\ll A_0 Bq_1^{1/2}.
\]
The second inequality uses \(|e_M(j)-1|\gg |j|/M\) and squared difference sum \(O(s(A_0B/s)^2)\). Cauchy–Schwarz below and above \(q_1B\) proves \(\|\widehat w\|_1\ll A_0\sqrt B\). If the split falls beyond the centered index range, Cauchy–Schwarz on the full group gives the same bound. Completion therefore has no extra \(q_1^{1/2}\) loss in the weight. The complete inverse sum still has modulus \(M\) and Weil–Estermann bound \(\tau(M)\sqrt M\sqrt{(hn,M)}\) after weakening the two-coefficient gcd. [Integer Weil–Estermann bound, Bag, Mérai and Shparlinski](https://doi.org/10.1016/j.ffa.2023.102356)

For fixed \(u,b\), put \(s=us_1\), so \(M=bu^2s_1\). Enlarge the \(s_1\) sum to \(1\le s_1\ll\sqrt X/u\); this preserves the bound without an unsupported floor error. Indeed
\(\sum_{j\le L}\sqrt{(hn,j)}\le L\sum_{k\mid hn}k^{-1/2}\). The inverse-sum estimate costs altogether
\[
\ll_\varepsilon X^{3/4+\varepsilon}\sqrt{(h,u^2)/u}.
\]
Here \((n,u)=1\) and \(b\le27\). The coprime case is \(u=b=1\). In the shared case the displayed gcd factor is essential, and a fully resonant \(h\) can make it \(\sqrt u\).

Because \(d\) is squarefree, \(h=(d/f)r\) with \((r,f)=1\). Set \(u_1=(u,f)\). Then \((h,u^2)/u=(r,u/u_1)/u_1\), checked prime by prime, including \(p^2\mid h\) and all common primes of \(u,f\). Discarding the coprimality restriction only increases the bound for the sum over \(r\). For \(R=108fK\) and \(j\mid u/u_1\), \(\lfloor R/j\rfloor\le R/j\) bounds the nonzero positive frequencies divisible by \(j\); negative ones double the total. This gives \(O(R\prod_{p\mid u/u_1}(1+p^{-1/2}))\). Together with \(\sqrt B=O(\sqrt K)\), the local Fourier norm and \(q=108d\), and summing \(u\mid d\) and the two \(b\)'s, the bound per \(d,f\) is
\[
\ll_\varepsilon HX^{-1/4+\varepsilon}
          \frac{C_1^{\omega(d)}}d f^{3/2}K^{3/2}.
\]
Summing \(d=fe\) uses reciprocal divisor sums in \(e\) and \(\sum_{f\le F}f^{1/2}\ll F^{3/2}\) with \(C_1^{\omega(f)}\) absorbed into \(X^\varepsilon\). All gcd/divisor estimates are effective for polynomial \(d,h,F,K\). No numeric threshold is claimed for the choice of cutoff.

## Signed coefficients and published controls

The disjoint Brun boxes in #2341 have top degrees \(12+2j\) in the \(U_j\)'s and one possible degree \(13+2j\) from \(-V_j\). There is at most one exceptional box per monomial, so \(\rho_v(d)\in\{0,\pm1\}\), \(\rho_v(1)=1\), and squarefree support gives \(d\le v^{29}\) since \(\sum_{j\ge0}(12+2j)2^{-j}+1=29\). The chamber takes absolute values only **after** inserting the exact coefficients \(a_d=\rho_v(d)y(d)\), where \(0<y_p=(p+1)/(2p-1)<1\). It also works when frequency weights of absolute value at most one depend only on \(d,h\), as in a common Fejér convention.

For #2341's zero mode, the complete determinant-six residue count modulo 27 is 972 in either content class, and the mod-4 count is four per phase. Across nonzero top rows modulo a split \(p\) the graph count is \((p-1)(4p-2)\). This follows by starting with \(4(p^2-1)\) and removing \(4(p-1)\) at isotropic top rows and \(2(p-1)\) at the two nonzero collision norms. Thus \(G_p=(4p-2)/(p(p+1))\) and \(y_pG_p=2/p\). For the radial weight in the zero mode the integral of \(F_Y\) over \(A>0\), using its positive support, is \(\pi Y/(2g)\). This follows by integrating \(\sqrt{(A-a)(b-A)}/A\) between the roots \(a,b\), and using \(gn=6\). The primitive lattice factor off 2 and 3 is \(9/\pi^2\). With the two-interval length and the factor eight, this gives the coefficient \(72\sum_{g=1,3}4\cdot972/(108^3g)=8/27\) in each phase.

For the zero-mode error, let \(L(A)=Y+12-g^2A-n^2/A\) at the lower endpoint \(Y=Z\). The difference of the two nonnegative square roots at \(L(A)+H,L(A)\) is bounded by \(\sqrt H\) and has total variation \(\le4\sqrt H\), since \(L\) rises then falls and the one-variable root difference peaks once. For a nonnegative periodic local weight \(\kappa\bmod q\), the primitive disk count has the lattice error \(O(\|\kappa\|_\infty q\sqrt A\log(2A))\). Split Möbius at \(\sqrt A/q\), count residue classes below and use the whole nonzero disk above. Partial summation against the endpoint difference divided by \(\sqrt A\) now bounds the error by \(O(4^{\omega(d)}\sqrt H\log^2(2X))\) for each \(d\), including the lower \(A\) cutoff. Summing the exact signed support gives \(o(H/\log v)\) for \(v=X^\beta\), fixed \(0<\beta<1/87\). This independently checks the needed zero-mode estimate at the stated cutoff scale. The candidate's proposed remaining budget \(H/(60\log v)\) is smaller than #2341's \(H/(54\log v)\), so the chamber saving and endpoint atoms fit inside the difference for sufficiently large \(X\), conditional on that remainder bound.

The #2341 replay reproduces the two native negative Brun weights, the two actual \(v=17\) convolution-power countercontrols, and the finite window's Boolean counts \((15,8)\). Its every-window minorant counterexample uses the actual determinant-24 seed in each phase: a top-row shear with \(216t\) preserves determinant and phase, and the two split Gaussian linear factors cannot both have zero slope at a split prime since the bottom row is nonzero. Forcing the primes through \(\log v\) produces a CRT period \(v^{1/2+o(1)}=o(X^{1/6})\) when \(\beta<1/3\). The seed's quadratic parametrization supplies an interval of length \(\asymp_C X^{1/6}\) at every original start. This verifies the window construction under the published contraction premise. Other old spectral claims of #2341 are outside this audit.

For #2346, the exact finite check puts the lower sine at \(3/8\) of a turn, the upper one between \(13/16\) and \(15/16\), and the remaining phase in \((1/12,1/6)\). The exact signed local coefficient is \(+4\), so the pair is negative. At \(s\equiv1\bmod216\) growing, \(F_{Z+H}-F_Z\asymp_C X^{-1/3}\), rounding \(h\) in its class leaves an \(o(1)\) turn error, and the secondary phase tends to \(1/8\); this gives the same sign on the claimed asymptotic family. The independent coordinate search also reconstructs both shared-\(5\) controls in their actual phases. These are finite controls for the formulas, with the estimates proved above. [Receipts](receipts/)

Replay the sealed bundle with `python3 -I -B verify.py --full`. Historical priorities #367, #356, #693 and #765–774 are retained. Wave 279's #2342 strict cap and \(s=66\) onset, later #2342 and #2219 caps, #2060's asymptotic record, and the open literal \(C/T\) and H91 tenth retain their prior scopes.

