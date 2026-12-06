**The rank-one \((x,Z,s)=(5,4,7)\) parent first fails at \(11^{10}\).** Each of its \(11^{18}\) ninth-layer roots has raw original row-31 carry \(10\). Original Jacobian row 31 is zero mod \(11\), so no tenth digit can remove the obstruction. The exact tenth-layer count is **zero**.

### Exact carry in the literal #426 section

Set \(p=11\). Use the pinned index-7 seed, twist \(1\), gauge \(x_1=1\), and zero-based original rows. The original rank-27 graph has free coordinates \(27,\ldots,31\) and residual rows \(14,15,28,29,30,31\). In this parent its free coordinates are \(y_{\rm free}+p(45,4,85,7,0)+p^2h\). [Ninth-layer section #426](https://github.com/Samsen879/a303656/pull/426) · [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

The calculation keeps the literal \(B=796\) and \(\kappa=525\) at \(s=7\). The earlier displayed reduced sections require a translation of the normal digits \(b,d\) before their higher carries can be reused. Here the integer section is
\[
\begin{aligned}
z&=53+pa,\qquad w=256+5v+pc,\\
t&=-v-5(3z+525)+pb,\\
h&=(5\cdot796-t+4v-3w+5z+pd,\ t,\ v,\ w,\ z).
\end{aligned}
\]
Write the ninth-layer leading conditions as the exact sections
\[
(a,b,d)=(-232-7v,\,-1509-6v,\,2742+32v)+p(A,H,D),\qquad
c=-1020-39v+pe.
\]
For the regular graph put
\[
E=F_{29}-9p^3F_{14}-5p^2F_{15}-52pF_{28}.
\]
The divided rows \(F_{14}/p^5,F_{15}/p^6,F_{28}/p^7\) have triangular coefficient Jacobian in \((D,H,A)\) mod \(p\), with diagonal \(10,5,2\). Their leading zero conditions fix
\[
D=-v^2-5v-4,\qquad H=3v^2+4v-1,\qquad A=3v^2+5v-1\pmod p.
\]
On this leading normal locus the exact projected tenth-layer carry is
\[
\boxed{\frac{(E,F_{30},F_{31})}{p^9}
   \equiv (4v^2+3v-e,\;5v-2,\;10)\pmod p.}
\]
In fact \(F_{31}/p^9\equiv 10\) holds coefficientwise on the entire stated section, before imposing the three leading normal equations.

The section has weights \((2,4,4,4,4)\) on \((v,e,A,H,D)\). The integral unit graph gives weighted degree at most nine mod \(p^{10}\). The **27 lower Newton nodes** have unit factorials, so their raw divisibilities and normalized comparisons certify the tenth-layer identities coefficientwise. Every ninth-layer root is covered by the checked entry conditions. Moving from the graph to any other representative changes the original coordinates by a multiple of \(p^9\), and the zero original Jacobian row 31 preserves the carry.

### Matched original controls

With \(v=7\), the replay constructs two genuine ninth-layer roots that share their original residue mod \(p^4\). For \(e=8\), the tenth-layer representative satisfies every original equation except \(F_{31}=10p^9\bmod p^{10}\). For \(e=9\), it also fails \(F_{29}=10p^9\bmod p^{10}\). The original digit solve verifies both exclusions. The previously exhibited ninth-layer root has raw row-31 carry \(10\) as well.

If row 31 alone is omitted at level ten, while all level-nine equations are retained, the exact relaxed count is \(p^{18}\). The two remaining projected conditions fix \(v,e\bmod p\), and the unit solves fix \(A,H,D\) to precisions \(p^3,p^4,p^5\). With \(v\bmod p^8\) and \(e,A,H,D\bmod p^6\), this gives \(p^{7+5+3+2+1}\). This relaxed count is also a check that row 31 is essential to the exclusion.


### Replay

Run `python -B index7_rank_one_tenth.py path/to/frozen`. The frozen files are in [the pinned evaluator directory](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero/frozen); both SHA-256 digests are checked before importing. The script uses unit-factorial weighted Newton interpolation on the regular implicit graph (Taylor terms of weight at least 10 vanish modulo 11^10) and matched same-parent controls in all original coordinates. This is one index-7 rank-one parent only; the rank-zero line is not excluded by this result.
