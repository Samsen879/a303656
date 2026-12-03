# Finite-library endpoint reflection for Gap‑24

**Result.** At a prescribed central lag \(B_0\), exact endpoint reflection within the native pencil menu below matches at most an
\[
O_\varepsilon\!\left(X^{-1/24+2b+\varepsilon}\right)
\]
fraction of its selected pair weight. The bound allows arbitrary row pairings and one fixed real time translation per ordered chart pair. It concerns the nonnegative pair-weight normalization defined below. The full-pool signed edge sum is outside its scope.

The row count uses every allowed residue for the assigned true anchor: it is of order \(X^{1/12-b}\) per chart.

## 1. Prescribed lag and chart menu

Fix \(0<\beta<1/87\), \(\beta/2<b<\beta\), and \(H=C_HX^{2/3}\) with fixed \(C_H>0\). Let \(h=H/X\) and \(L=1+\log X\). Use the original real start interval \(J=[U,V]\subset[X/3,X]\), with \(\Delta=V-U\gg X^{5/6+b}L^{46/3}\). All constants may depend on the fixed data and the finite direction library.

Prescribe an integer \(B_0\asymp X^{1/6}\), with fixed upper and lower comparison constants. It is held fixed throughout. Choose distinct split primes \(p,q\in[X^b,2X^b)\). Let \(d_*>0\) solve
\[
\frac{1080^2}{h\,d_*(d_*+1080)}=B_0.
\]
Choose \(d_0\equiv1\bmod1080\) in \([d_*,d_*+1080pq)\) so that \(p,q\) divide neither \(a\) nor \(C\) at \(d_0,d_0+1080\), where
\[
a=7d+1080,\qquad c=216a+2d,\qquad C=a^2+c^2.
\]
Each prime excludes only boundedly many residues, so this choice exists for sufficiently large \(X\). For fixed \(0<\lambda_-<\lambda_+\), the menu is
\[
j\in pq\mathbb Z\cap[\lambda_-X^{1/24},\lambda_+X^{1/24}],
\qquad d_R=d_0-1080j,\quad d_L=d_R+1080.
\]
Its size is \(T\asymp X^{1/24-2b}\).

Work in phase \(73\) or \(181\bmod216\) separately. A chart has a fixed primitive direction \(v\), with an orientation placing it inside \(0<u<Q\), and equations
\[
as=d\rho+v,\qquad \det(\rho,s)=3,\qquad
\rho\equiv R,\quad s\equiv S+kR\pmod{1080},
\]
where \(R=(659,656)\), \(S=(1,1)\), and \(v\equiv7S+(7k-1)R\bmod1080\). Use \(k\in27\mathbb Z\) with \(k/27\) odd in phase \(73\) and even in phase \(181\). The left and right residue marks are respectively \(0\) and \(3\bmod5\), as given by \(m\equiv3k(k+1)\bmod5\). Their Brun coefficients are \(1,-3\). The concrete directions in the replay form such a library.

For each \(j\), take left labels at true anchor \(p\), missing the midpoint test at \(q\), and right labels at true anchor \(q\), missing the midpoint test at \(p\). For a common real start \(Z\in J\), use norm slabs of width \(H/120\) beginning at \(Z+H/3\) and \(Z+2H/3\), respectively. Keep the original support
\[
I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty).
\]
The original bulk gate is automatic for these high tops. Both intervals have length \(\gg H\), including when \(Z\) is at an endpoint of \(J\).

The congruences for \(\rho\) are \(R\bmod1080\) and \(-d^{-1}v\bmod a\). They permit the determinant equation because \(\det(\rho,v)\equiv3a\bmod1080a\) and \(v\) is primitive. The chart progression then steps by \(1080av\) in \(\rho\) and \(1080dv\) in \(s\). On its selected arm, the slabs have parameter length \(\asymp H/(d\sqrt X)=X^{1/12}\). Here \(a_0+H<U\), the top remains in the original high-top range, and \(\rho\cdot s/\|\rho\|^2=1/7+o(1)\) gives the canonical half-origin. The exact anchor count is proved below.

For any fixed grid origin \(\theta_0\), put
\[
n_i=\left\lfloor\frac{\theta_i-\theta_0}{h}\right\rfloor,
\qquad \theta_i=\frac{\rho_i\cdot s_i}{\|s_i\|^2}.
\]
Since \(\theta_i=a/d+O(X^{-7/12})\), same-menu-index left and right labels satisfy
\[
n_R-n_L=B_0+r,\qquad r\asymp X^{1/8}.
\]
Indeed the lag is \(1080^2/[h\,d_R(d_R+1080)]+O(1)\). Moving \(d_R\) from \(d_*\) by order \(X^{1/24}\) changes this by order \(X^{1/8}\), whereas the base adjustment \(O(pq)\) gives a smaller change.

## 2. Reflection and collision bound

For a fixed source label \(l\), a right label \(i\) at lag \(B_0+r\) is **matchable** if a target \(i'\) from the same finite chart menu and phase has lag \(B_0-r\), with its two original physical atoms transported by the prescribed chart-pair shift:
\[
m_{i'}-H=m_i-H+\kappa,\qquad m_{i'}=m_i+\kappa.
\]
The shift \(\kappa\) is fixed per ordered chart pair. Both labels must have positive-length support in the original \(J\). Any additional requirement of equality after clipping only reduces the match set. On a nonempty match set, \(\kappa\) is automatically an integer and \(|\kappa|\le\Delta+H\), since both norms lie in \((U,V+H)\). No separate polynomial-height assumption on time shifts is needed.

Write \(D=\|v\|^2\), \(x=\rho\cdot v\), and
\[
Y=Cx+2cD,\qquad K=a^2DC,\qquad s_0=\frac{9C}{D}+\frac{4D}{C}.
\]
Expansion of the actual bottom \((c\rho+2v)/a\), using \(D\|\rho\|^2=x^2+9a^2\), gives
\[
m+12=Y^2/K+s_0.
\]
At the assigned split anchor, \(m=0,-24\) give \(Y^2=-a^2(3C-2D)^2,-a^2(3C+2D)^2\). The parameter step in \(Y\) is a unit at both primes. Thus at least one and at most four residues give a true hit, while the other prime’s midpoint test removes at most two residues there. Counting the full assigned-anchor, midpoint-miss set gives \(\asymp X^{1/12-b}\) labels per chart.

For different chart ratios \(C/D\), \(s'_0-s_0\) is nonintegral for sufficiently large \(X\). The difference of the \(9C/D\) terms has denominator dividing \(DD'\); the difference of the \(4D/C\) terms is nonzero and smaller than \(1/(DD')\). A match therefore gives a **nonzero** integral norm equation
\[
(K'Y)^2-KK'(Y')^2=K(K')^2(s'_0-s_0-\kappa).
\]
All quantities have polynomial height. If the coefficient of \((Y')^2\) is square, factor the equation. Otherwise reduce it to squarefree form in a real quadratic field. The principal ideal of a solution divides the ideal of the nonzero right-hand side, giving at most the square of its divisor count many ideals. Generators of a fixed ideal differ by units; distinct absolute values are separated multiplicatively by at least the golden ratio. The polynomial bounds on both embeddings allow \(O(\log X)\) generators per ideal. Thus there are \(O_\varepsilon(X^\varepsilon)\) matches per ordered chart pair.

For equal ratios use
\[
G C(d)=(Gd+L_0)^2+2160^2,\qquad
G=7^2+1514^2,\quad L_0=7\cdot1080+1514\cdot233280.
\]
If \(D\ne D'\), ratio equality is another nonzero norm equation, giving \(O_\varepsilon(X^\varepsilon)\) exceptional denominator pairs per fixed direction pair. If \(D=D'\), monotonicity gives \(d=d'\). **For this remaining case**, both partner quotients lie within \(O(X^{-7/12})=o(h)\) of the same \(a/d\), so their cell indices differ by at most one with the same grid origin. The reflection requires a change of exactly \(2r\) in the partner’s cell index, with the source fixed. Hence this case contributes no matches.

## 3. Weight normalization

On the selected pairs define
\[
W(l,i)=\frac{|a_l a_i|}{\Delta}
       \int_{I_l}\!\int_{I_i}
       \frac{\sin(\pi(z-z')/(2H))}{\pi(z-z')}\,dz'\,dz ,
\]
with the continuous value at zero and with \(a_l,a_i\) the original signed Brun weights. This is the absolute pair weight from the literal temporal band \(|Ht|\le1/4\), before multiplying by any oscillating spatial edge kernel. It is positive and comparable to \(H|a_l a_i|/\Delta\): the intervals have lengths \(\gg H\), and their time differences have magnitude less than \(3H/2\).

Normalize by the sum of \(W\) over all selected same-menu-index left/right pairs. The numerator uses exactly that weight on matchable pairs. For a nonexceptional right chart, at most \(O_\varepsilon(TX^\varepsilon)\) right labels can match, uniformly in the left source. The exceptional charts are an \(O_\varepsilon(X^\varepsilon/T)\) fraction of the menu. With the original Brun weight bounds, these give
\[
O_\varepsilon\!\left(
  X^{-1/24-b+\varepsilon}+X^{-1/24+2b+\varepsilon}
\right)
=O_\varepsilon(X^{-1/24+2b+\varepsilon}).
\]
This is a relative bound in the stated positive normalization. It makes no comparison to a potentially cancelling signed spatial sum. [Pinned physical norm and Brun bounds](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md)

## Offline replay

Stage the exact immutable files from `INPUTS.txt`, keeping their listed paths, into a local input directory. From that directory run `python3 -I -B /path/to/replay.py`. Expected outputs are PASS phase 73, PASS phase 181, and PASS equal ratio, same denominator. This checks finite exact controls, while the stated asymptotic claim uses the argument above.
