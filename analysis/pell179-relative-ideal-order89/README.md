# An exact relative conductor-ideal test for the missing Pell order

**The order-89 question for \([10]P\) remains open.** It reduces to principality of one explicit invertible ideal whose class has order either \(1\) or \(89\). Its norm equation is soluble at every local place, so deeper congruence tests cannot settle it. A bounded exact continued-fraction computation also shows that every positive nontrivial unit greater than 1 has size \(>2^{1\,252\,286}\). [Starting chart and gate criterion](https://github.com/Samsen879/a303656/pull/569)

### The exact ideal to test

Put
\[
m=613590458955180371844510249,\quad
n=97878267571257928334499190,\quad
D=90m^2n^2-m^4-1525n^4.
\]
The replay reconstructs \(x([10]P)=(m/n)^2\) and verifies that this is the literal 355-bit Pell radicand \(D=(2mn)^2\lambda\). Set \(p=179\), \(B=\mathbb Z[\sqrt D]\), and \(A=\mathbb Z+pB\). No squarefree-factor or maximal-order assumption is needed.

Since \(D\equiv3\pmod p\) and \(19^2\equiv3\pmod p\), evaluate the two split coordinates at \(\sqrt D=\pm19\). The line \(x\equiv y\pmod p\) for \(x+y\sqrt D\) has split-coordinate ratio
\[
g=\frac{1+19}{1-19}\equiv158\pmod p,\qquad \operatorname{ord}(g)=89.
\]
Let \(I=pB+\mathbb Z(1+\sqrt D)\). Then
\[
\boxed{\quad 89\mid\operatorname{ord}_{179}(\epsilon)
\ \Longleftrightarrow\ I\text{ is principal over }A
\ \Longleftrightarrow\ (179u+v)^2-Dv^2=1
\text{ has an integer solution}.\quad}
\]

To see this, the lattices obtained by lifting split lines of nonzero ratio multiply by multiplying their ratios. Each product contains \(pB\): it contains \(p^2B\) and \(pB\) times an element invertible modulo \(pB\). The ratio-one lattice is \(A\). Thus \(I\) is invertible and \(I^{89}=A\). A generator of \(I\) extends to a unit in \(B\), since \(IB=B\). Its norm is \(+1\), as \(D\equiv3\bmod4\) excludes norm \(-1\). Conversely, for a norm-one unit the split ratio is the square of its first split coordinate. If the reduction has an order-89 component, a suitable power has ratio \(g\) and generates \(I\). This also gives a regulator test: the regulator of \(A\) divided by that of \(B\) is \(89\) if the gate can be reached and \(1\) otherwise.

The norm equation has a local solution at every prime other than 179 by taking \(u=1/179,\ v=0\). At 179 use \(u=0,\ v\equiv39\bmod179\). The identity \((1-D)39^2\equiv1\bmod179\) and the unit derivative lift to every depth. The remaining arithmetic is therefore global: a compact generator of \(I\), or an exact class-group or regulator certificate separating the two possibilities.

### Bounded computation and controls

I stopped after **1,000,000 exact continued-fraction steps**. The computation retained only complete quotients and convergent coordinates modulo 179. If \(a_j\) are the partial quotients and \(b_{j+1}\) the next complete-quotient denominator, the signed norm of convergent \(j\) is \((-1)^{j+1}b_{j+1}\), with indexing starting at zero. Every positive Pell solution is a convergent by the \(1/(2y^2)\) approximation criterion. No \(b_{j+1}=1\) occurred in the budget, and
\[
\sum_{j=1}^{10^6}\lfloor\log_2 a_j\rfloor=1\,252\,286.
\]
The denominator recurrence gives the stated unit-size bound. One actual warning against a modular return test occurs at convergent \(27956\). Its reduced coordinates are \((39,39)\) with norm \(1\bmod179\) and split ratio 158, while its exact norm is
\[
-183372368584551932577532079258055866509376647716221390.
\]

A compact positive certificate may give successive lattice bases \(J_0=A,\ldots,J_s=I\) and multipliers \(\alpha_j\in\mathbb Q(\sqrt D)\) with \(J_{j+1}=\alpha_jJ_j\). Each step needs only two exact basis-inclusion checks and equality of absolute determinants. The product need never be expanded. The positive control is \(D=3\), where \((2+\sqrt3)^{45}\equiv(140,140)\bmod179\). A matched negative control is \(D_-=265331703=(91\cdot179)^2+182\). Its fundamental positive unit is \(2915732+179\sqrt{D_-}\), which reduces to \(1\). For \(1\le y<179\), \(D_-y^2+1\) lies strictly between \((91\cdot179\,y)^2\) and \((91\cdot179\,y+1)^2\); at \(y=179\) the upper endpoint is attained. This proves fundamentalness and hence failure of the order-89 condition. Both controls have \(D\equiv3\bmod179\) and \(D\equiv3\bmod4\).

Run `python3 verify.py`. This independently checks the actual chart, exact bounded continued fraction, and the matched small-field controls. The ideal's principality for [10]P remains undecided.
