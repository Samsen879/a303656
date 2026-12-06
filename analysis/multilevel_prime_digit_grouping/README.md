**The squarefree-core method extends exactly to every prime-power depth.** The extra digits are uniform above the deepest prefix fixed by both exponent axes. That depth can be three or higher, even when every outer prime enters the core only at its first power. The replay gives two active labels at the same genuine target where extending the square-level affine rule to \(7^3\) misses a hit and invents one.

For actual endpoint-legal random rows, depth three contributes a further subtlety. Its legal set is the pullback of depth two. **Depth four is the first depth with a positive cube coefficient**, and it also contributes a fourth-power coefficient.

## Exact multilevel grouping

Fix one tuple of deterministic rows, with joint survivor indicator \(g(h)\) and eventual exponent periods \(L_3,L_5\). Let an outer prime \(p\) have divisibility weights \(\gamma_{p,j}\) at levels \(1\le j\le E_p\). For a squarefree support \(r\), use the core periods
\[
N_b(r)=\operatorname{lcm}(L_b,\operatorname{ord}^{\rm ev}_r b),
\qquad b=3,5.
\]
On a core cell write \(c=c_0+N_3X,\ d=d_0+N_5Y\) and \(h_0=3^{c_0}+5^{d_0}\). For \(p\mid r\), let
\[
s_{p,b}=\min(E_p,v_p(b^{N_b}-1)),\qquad
t_p=\min(s_{p,3},s_{p,5}).
\]
On the nonunit 3-axis at \(p=3\), start after the transient and set \(s_{3,3}=E_3\).

The exact conditional probability of a level-\(j\) hit is
\[
\boxed{\displaystyle
\rho_{p,j}=\mathbf1_{p^{\min(j,t_p)}\mid H-h_0}
             p^{-(j-t_p)_+}.}
\]
Thus the entire \(r\)-group on this cell contributes
\[
g(h_0)\prod_{p\mid r}\left(\sum_{j=1}^{E_p}\gamma_{p,j}\rho_{p,j}\right).
\]
Each local sum can be precomputed by the valuation of \(H-h_0\) clipped at \(t_p\). The same deterministic row tuple stays attached to every cell and group. The minimization comes after the group sums.

**Proof.** For a unit base on an odd-prime axis, binomial lifting gives
\(\operatorname{ord}_{p^E}(b^{N_b})=p^{(E-s_{p,b})_+}\). Its powers therefore fill the entire subgroup \(1+p^{s_{p,b}}\mathbb Z/p^E\). Multiplying by the starting power makes that axis uniform on an additive coset. The sum of the two independent axis values is uniform on the coset with the smaller fixed depth \(t_p\). A settled nonunit axis contributes a constant. After conditioning on the core, the lift periods at distinct primes are powers of those respective primes, so exponent CRT gives the product formula. This argument handles higher levels directly through the principal-unit subgroup.

## Weights for actual endpoint-legal rows

Let \(f_E(x)\) indicate even valuation below \(E\), with zero allowed modulo \(p^E\). At odd \(E\), this is a pullback from \(E-1\), including the zero lift. For even \(E\ge2\), put
\[
G_0=\frac{p+p^{-E}}{p+1},\qquad
G_k=\frac{(-1)^k p^{1-k}+p^{-E}}{p+1}\quad(1\le k\le E),
\qquad G_{E+1}=0 .
\]
If the target row is uniform among endpoint-legal residues, its survival probability at \(h\), divided by the survival probability for a unit difference \(H-h\), is
\[
1+\sum_{j=1}^{E}\gamma_{p,j}\mathbf1_{p^j\mid H-h},
\qquad
\gamma_{p,j}
=\frac{p^j(G_j^2-G_{j+1}^2)}{G_0^2-G_1^2}.
\]

To verify this, use the normalized Fourier transform of \(f_E\). At a character of conductor \(p^k\), levels below \(k-1\) sum to zero, the level \(k-1\) contributes \(-p^{-k}\) when allowed, and levels at or above \(k\) contribute their allowed mass. Summing the geometric series gives \(G_k\). The autocorrelation is the sum of \(G_k^2\) times the character sums at each conductor. As the difference valuation rises from \(j-1\) to \(j\), only conductors \(p^j,p^{j+1}\) change, by \(+p^j,-p^j\) respectively. The unit-difference autocorrelation is \(G_0^2-G_1^2\), which gives the normalization.

All coefficients at an effective even depth are positive. The displayed \(G_k\) have strictly decreasing absolute values for \(1\le k\le E\), and the unit-difference denominator is at least \(1-2/p\). In particular \(\gamma_{p,j}\le3p^{-j}\), uniformly in depth. At \(p=7\), depth four gives
\[
(\gamma_1,\gamma_2,\gamma_3,\gamma_4)=(257,37,5,1)/1801.
\]
Depth three gives \((5,1,0)/37\).

## Uniform cutoff for growing outer depths

Write \(u=\prod p^{j_p}\), \(r=\operatorname{rad}u\), \(v=u/r\), and \(\gamma(u)=\prod\gamma_{p,j_p}\). For any fixed \(0<\theta<1\), the tilted weights \(\gamma(u)v^\theta\) satisfy the same \(O_\theta(\sqrt{\log(2x)})\) summatory bound with either \(u\le x\) or \(r\le x\), uniformly over all finite outer panels and depths. Indeed the first-level coefficient is at most \(1/p+O(p^{-2})\), and the higher tilted coefficients sum to \(O_\theta(p^{-2+\theta})\). The Euler-product bound then uses prime Mertens in the inert class. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)

This gives a joint cutoff with explicit physical periods. Let \(C',D\) be the exponent box lengths after the nonunit segment, and let
\[
Q=\min(C'/L_3,D/L_5).
\]
Compare the true normalized mass to the grouped periodic sum through radicals \(r\le T\), retaining **all levels** in those periodic groups. For the finite-box comparison insert the auxiliary cutoff \(v\le V\), with \(TV\le Q\).

- For fixed \(c\), \(u\mid H-3^c-5^d\) gives at most one \(d\)-class modulo \(\operatorname{ord}_u5\). Since \(\operatorname{ord}_u5\gg\log(2u)\), partial summation bounds the omitted radical tail by \(O((\log(2T))^{-1/2})\) and the omitted excess tail by \(O_\theta(V^{-\theta})\). The integer window adds \(O((\log(2H))^{-1/2})\) from the interval count’s \(+1\).
- For retained flags the physical axis periods are at most \(L_brv\). Only a fraction at most \(1/\operatorname{ord}_u5\) of core cells can hit \(u\). The resulting relative box error is
  \[
  \ll_\theta
  \left(L_3/C'+L_5/D\right)
  \frac{T V^{1-\theta}}{\sqrt{\log(2T)}}.
  \]
  Indeed, weight each clipped period ratio by \(\gamma(u)/\operatorname{ord}_u5\), absorb \(v\) into \(V^{1-\theta}v^\theta\), and split the radical sum at \(\sqrt T\).

One may take \(\theta=1/2,\ V=\log(2T)\) and \(T\log(2T)\le Q\). The radical-tail scale remains \(1/\sqrt{\log(2T)}\), independent of the maximum outer depth. On the finite-window side, even an arbitrarily deep outer 3-row needs only \(1+\lfloor\log_3 V\rfloor\) initial powers omitted after this cutoff. The deterministic depth cap and the distinct-shift and upper-boundary corrections apply separately. These estimates are uniform in the deterministic tuple, so they also hold after minimization.

## Native checks

- **Weighted mixed panel.** Use a deterministic row modulo \(121\), with outer rows modulo \(81\) and \(49\). The mixed core is \(30\times330\), with fixed depths \(t_3=2,\ t_7=1\). Literal \(210\times20790\) enumeration agrees with the grouped histogram in every residue modulo 121, hence for every legal deterministic row. At \(H=106=3^4+5^2\), the exact optimum is \(2414279/2252745\), attained at row \(2\bmod121\). Prematurely replacing \(t_3=2\) by \(1\) understates it by \(343/2252745\). The phase \(H=82\) is an exact neutral control for this mutation.
- **Sharp shared-cube control.** At \(H=3^{58}+5^{54}\), the core cells \((4,0),(9,6),(13,12)\) all match the endpoint modulo 19 and 9. On their stride-18 continuations the cube probabilities at 3 are \(1,0,0\). The corresponding fourth-power probabilities are \(1/3,0,0\). The literal continuations checked below are strictly below \(H\).
- **Finite affine failure in both directions.** At \(H=3^{310}+5^{294}\), the shifts \(3^{4+6t}+1\) for \(t=2,44\) are both below \(H\) and both match modulo 49. Modulo 343, the true residues are \(222,75\), whereas the square-level affine extension \(82+7\cdot45t\) gives \(26,222\). The target residue is \(222\).

These are divisibility and normalized local-survivor results. They leave true normhood and the existence of a witness at a prescribed target open.


## Replay

Run `python multi98.py`. The native examples include both signs of the erroneous affine prediction at the cube level, and an exact neutral control for a separate premature-depth mutation. The theorem concerns normalized local costs.
