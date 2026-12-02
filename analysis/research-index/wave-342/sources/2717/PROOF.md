# First moment of the ordinary A303656 witness count

Write \(a(n)\) for the number of original nonnegative quadruples \((u,v,c,d)\) with \(u\le v\) and \(u^2+v^2+3^c+5^d=n\). For real \(X\ge2\), put \(W(X)=\sum_{1\le n\le X}a(n)\). Define the finite weights
\[
S(X)=\sum_{c,d\ge0}(X-3^c-5^d)_+,\qquad
H(X)=\sum_{c,d\ge0}\sqrt{(X-3^c-5^d)_+}.
\]
Each pair \((c,d)\) is counted separately, including equal numerical shifts. Then
\[
\boxed{W(X)=\frac{\pi}{8}S(X)
 +\frac{1+1/\sqrt2}{2}H(X)
 +O\!\left(X^{1/3}(1+\log X)^2\right).}
\]
In particular the first-moment constant in \(W(X)\sim C X(\log X)^2\) is \(C=\pi/(8\log3\log5)\). The power-saving remainder is for the displayed formula retaining both exact weight sums. [Public OEIS definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq)

## Axis and diagonal corrections

For \(t\ge0\) let \(D(t)\) be the number of integer lattice points in the closed disk \(x^2+y^2\le t\). Let \(B(t)\) count the canonical pairs \(0\le u\le v\) with \(u^2+v^2\le t\). The signs and coordinate swap give an orbit of size eight if \(0<u<v\), of size four on a nonzero axis or the positive diagonal, and of size one at the origin. The canonical axis and diagonal have respectively \(\lfloor\sqrt t\rfloor\) and \(\lfloor\sqrt{t/2}\rfloor\) nonzero points. Subtract their overcount from \(8B(t)\) to get
\[
D(t)=8B(t)-4\lfloor\sqrt t\rfloor-4\lfloor\sqrt{t/2}\rfloor-7.
\]
This holds at \(t=0\) as well. The exact moment identity is
\[
W(X)=\sum_{3^c+5^d\le X} B(X-3^c-5^d).
\]
The sum is over exponent labels, since for each label the residual disk is exactly the set of its admissible square coordinates. At \(X=28\), for example, the labels \((3,0)\) and \((1,2)\) each contribute their own origin.

## A disk estimate with an elementary smoothing proof

We use \(D(t)=\pi t+O((1+t)^{1/3})\). The following argument fixes the circle-error exponent and supplies a proof.

Use the Fourier transform with exponential \(e^{-2\pi i\xi\cdot x}\). For a disk of radius \(R\) and \(R|\xi|\ge1\), the divergence theorem writes its transform as a constant of modulus \(R/(2\pi|\xi|)\) times
\[
\int_0^{2\pi}\cos\theta\,e^{-i\lambda\cos\theta}\,d\theta,
\qquad \lambda=2\pi R|\xi|.
\]
To bound the integral, remove intervals of radius \(\eta=\lambda^{-1/2}\) about the stationary points \(0,\pi,2\pi\). Their contribution is \(O(\eta)\). On the remaining two arcs integrate by parts using the phase derivative \(\lambda\sin\theta\). The endpoint bound on \(\cot\theta\), and its total variation there, are \(O(1/\eta)\), so the remaining integral is \(O(1/(\lambda\eta))\). Hence
\[
\left|\widehat{\mathbf 1}_{B_R}(\xi)\right|
 \ll R^{1/2}|\xi|^{-3/2}.
\]
Here \(B_R\) denotes the plane disk, distinguished from the canonical lattice count \(B(t)\).

Take a fixed nonnegative smooth unit-integral bump supported inside the unit disk and scale it to radius \(\delta\), writing \(\rho_\delta\) for the result. If \(R\ge2\) and \(0<\delta\le1\), the disk indicator is sandwiched by its lower and upper smoothed versions,
\[
\mathbf 1_{B_{R-\delta}}*\rho_\delta
\ \le\ \mathbf 1_{B_R}\
\le\ \mathbf 1_{B_{R+\delta}}*\rho_\delta.
\]
The triangle inequality gives the sandwich, including on the boundary. For a compactly supported smooth function its integer lattice sum equals the sum of its Fourier transform over the integer lattice. Indeed periodize the function, identify its Fourier coefficients by integrating over unit squares, and evaluate the absolutely convergent Fourier series at zero. The main terms for the two smoothed versions are their integrals \(\pi(R\pm\delta)^2\). Three integrations by parts give \(|\widehat\rho_\delta(m)|\ll(1+\delta|m|)^{-3}\). The number of lattice points in the shell \(j\le |m|<j+1\) is \(O(j)\) for \(j\ge1\), by enclosing their disjoint unit squares in a slightly enlarged annulus. The nonzero frequencies therefore contribute at most
\[
O\!\left(R^{1/2}\sum_{j\ge1} j^{-1/2}(1+\delta j)^{-3}\right)
 =O\!\left(R^{1/2}\delta^{-1/2}\right),
\]
by splitting at \(\delta^{-1}\). Choosing \(\delta=R^{-1/3}\) balances this with the area error \(O(R\delta)\). The result is \(O(R^{2/3})\), hence \(O(t^{1/3})\) for \(t=R^2\). Bounded \(t\) is absorbed by the added \(1\) in the estimate.

Substitute this into the exact orbit calculation. For each residual,
\[
B(t)=\frac{\pi}{8}t+\frac{1+1/\sqrt2}{2}\sqrt t
     +O((1+t)^{1/3}).
\]
The floor errors and the origin have bounded size. There are \(O((1+\log X)^2)\) feasible exponent labels and each residual is at most \(X\). Summing proves the first-moment formula.

## Exact linear weight and the first two logarithmic orders

Let \(m_3=1+\lfloor\log_3 X\rfloor\) and \(m_5=1+\lfloor\log_5 X\rfloor\). Put \(P=3^{m_3-1}\) and \(Q=5^{m_5-1}\). Begin with the full rectangle of possible individual powers. The pairs having \(3^c+5^d>X\) can occur only in its top row or top column, since a pair below both gives at most \(X/3+X/5<X\). For \(b\in\{3,5\}\), define
\[
T_b(m,\Delta)=\sum_{j=0}^{m-1}(b^j-\Delta)_+.
\]
It is one geometric tail. If \(j_0\) is the first index with \(b^{j_0}>\Delta\), using \(j_0=m\) for an empty tail, it equals
\[
\frac{b^m-b^{j_0}}{b-1}-(m-j_0)\Delta.
\]
The exact formula, correcting the top-row and top-column overlap, is
\[
\begin{split}
S(X)={}&Xm_3m_5-m_5\frac{3^{m_3}-1}{2}
                  -m_3\frac{5^{m_5}-1}{4}\\
       &+T_5(m_5,X-P)+T_3(m_3,X-Q)-(P+Q-X)_+.
\end{split}
\]
It preserves all labels and also handles \(X\) at or immediately next to exact powers. The correction on the final line is \(O(X)\), since every row or column excess is bounded by the other summand in that row or column.

Write \(L=\log X\), \(\ell_b=\log b\), and \(\theta_b=\{\log_b X\}\). Expanding the formula gives the explicit order-\(X\log X\) term:
\[
\begin{split}
W(X)={}&\frac{\pi X L^2}{8\ell_3\ell_5}\\
 &+\frac{\pi X L}{8}\left[
 \frac{1-\theta_3-3^{1-\theta_3}/2}{\ell_5}
 +\frac{1-\theta_5-5^{1-\theta_5}/4}{\ell_3}
 \right]+O(X).
\end{split}
\]
Indeed \(m_b=L/\ell_b+1-\theta_b\) and \(H(X)=O(\sqrt X(1+L)^2)\). The boundary weight itself satisfies
\[
H(X)=\frac{\sqrt X L^2}{\ell_3\ell_5}+O(\sqrt X(1+L)).
\]
For this, compare each term in the full individual-power rectangle to \(\sqrt X\). Its loss is at most \(\sqrt{3^c+5^d}\le\sqrt{3^c}+\sqrt{5^d}\), by the square-root inequality, even for a forbidden pair. Summing the geometric square-root tails gives the estimate.

## Short-interval first moment and scope

For \(1\le Y\le X\), let \(J(t)\) count the exponent labels \(3^c+5^d\le t\). The top-row and top-column observation gives
\[
J(t)=\frac{(\log t)^2}{\ell_3\ell_5}+O(1+\log t).
\]
Since \(S(X+Y)-S(X)=\int_X^{X+Y}J(t)\,dt\), its main term is \(Y L^2/(\ell_3\ell_5)\) and its error is \(O(Y(1+L))\). In \(H\), the change of each term is bounded by \(\sqrt Y\), again by the square-root inequality after taking positive parts. There are \(O((1+L)^2)\) relevant labels. Therefore
\[
\sum_{X<n\le X+Y}a(n)=
 \frac{\pi}{8\ell_3\ell_5}Y L^2+
 O\!\left(Y(1+L)+(\sqrt Y+X^{1/3})(1+L)^2\right).
\]
The expected average thus holds uniformly for \(X^{1/3+\varepsilon}\le Y\le X\) for each fixed \(\varepsilon>0\) in the nonempty range. This is an average of witness counts. Almost-everywhere positivity would concern the proportion of inputs with a nonzero count, and pointwise positivity would concern every input. Neither follows from a first moment without further information about how witnesses are distributed across inputs.

## Standalone replay

The standard-library script cross-checks the exact orbit identity at 80 radius-squared cutoffs, compares every cumulative count through 256 with a direct four-label histogram, and checks the geometric-tail correction near large exact powers. It verifies explicitly that deduplicating the two labels for the shift \(28\) would lose one cumulative witness at \(X=28\) and two at \(X=29\).

    python3 -B verify.py

The analytic power saving is proved above. The replay checks the literal counting identities and the boundary cases with exact integer arithmetic.
