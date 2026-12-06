# Filtered quotient criteria and a sharp nonlinear countercontrol

A quadratic restriction of the native index‑76 fibre gives a sharp failure of the ordinary degree filtration. At cutoff one, the scalar quotient has a **three-point** obstruction, but the physical problem needs **four points**. The first fitting degree is **three** in the scalar coordinate and **two** in the actual digit coordinates. The correction is to transport the multiplier *functions* through the section.

### Filtered section criterion

Let \(\pi:S\to T\) be a surjection of finite physical residue sets, with a section \(\sigma\). Suppose the selected row values and the target factor through \(\pi\). Write \(\Phi_D\) for the allowed multiplier functions on \(S\), and \(\Psi_D\) for the proposed quotient multiplier functions on \(T\).

Two different conditions govern the two directions:
\[
\begin{array}{ll}
\pi^*\Psi_D\subseteq\Phi_D & \text{permits pushing dual weights to the quotient},\\
\sigma^*\Phi_D\subseteq\Psi_D & \text{permits lifting dual weights on the section}.
\end{array}
\]
Each operation preserves the target pairing. Pushforward sums weights over a fibre and can only decrease support. Lifting places each weight at its section point and preserves support. These conditions are necessary for the respective operations to work **universally** with the stated filtrations. A single unit row reduces necessity to the double-annihilator property over \(\mathbb Z/p^k\mathbb Z\), which follows from Smith form.

For a nonlinear section, use the induced quotient filtration \(\Psi_D=\sigma^*\Phi_D\). Exact support and pairing are recovered if
\[
\boxed{(\sigma\circ\pi)^*\Phi_D\subseteq\Phi_D.}
\]
This closure is also necessary for universal fit equivalence with the induced filtration. With a unit row, every induced quotient function fits on \(T\), so its pullback must belong to \(\Phi_D\) for the same target to fit on \(S\).

### Four-label native control

Use the native \(\alpha=4\) ninth-digit fibre at \(p=11\), with raw digits
\[
d=(3,1,\ 8+3u_0+10u_1+7u_2+u_3,\ u_0,u_1,u_2,u_3).
\]
On its regular graph, the original rows satisfy \(F_{27}=11^9t\) and \(F_{29}=11^9\bmod11^{10}\), where \(t=6+u_0+3u_1+7u_2+3u_3\). Impose the extra residue restriction
\[
t\in\{1,2,3,4\},\qquad u_1=t^2 .
\]
This selects \(4\cdot11^2=484\) digit points above genuine ninth-layer roots. The quadratic restriction is imposed for this test. The native equations supply the underlying fibre and original row values. [Frozen original evaluator](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero/frozen) · [Native chart](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)

There is no affine section over these four labels, since its \(u_1\)-coordinate would have to agree with \(t^2\) at four distinct points. Use the quadratic section
\[
u=(t-6-3t^2,t^2,0,0).
\]
The induced degree-\(D\) multiplier space is exactly the restrictions of polynomials in \(t\) of degree at most \(2D\). Substituting the section gives the upper inclusion. Conversely, \(t^j\) pulls back as \(t^{j\bmod2}u_1^{\lfloor j/2\rfloor}\), which has physical degree at most \(D\) for \(j\le2D\). This also proves the retraction closure.

For the fit \(F_{27}P=F_{29}\bmod11^{10}\), the exact outcomes are

| Test | First fitting degree | Minimum dual support at cutoff one |
|---|---:|---:|
| Ordinary degree in \(t\) | 3 | 3 |
| Degree in the raw digits \(d\) | 2 | 4 |

The inverse of \(t\) on the four labels is the unique cubic \(3+10t+5t^2+5t^3\) over \(\mathbf F_{11}\). It pulls back to \(3+10t+5u_1+5tu_1\), of degree two in the digits. Any three physical points admit a fit at cutoff one by quadratic interpolation on their distinct labels. The four section weights \((10,7,10,3)\) annihilate the physical degree-one columns and pair with the target to give \(8\cdot11^9\).

The ordinary quotient witness \((1,10,4)\) on \(t=1,2,3\) annihilates its two columns and pairs with the target to give \(4\cdot11^9\). Its lift fails on the actual multiplier column \(u_1F_{27}\), where the pairing is \(2\cdot11^9\). This identifies the missing column explicitly.


This is not the affine reduction in #280: ordinary degree loses one physical multiplier column. The extra quadratic restriction is an explicit test, not a consequence of the original equations. Run `python nonlinear_dual.py` for all 484 native restricted points and the separate quotient controls.
