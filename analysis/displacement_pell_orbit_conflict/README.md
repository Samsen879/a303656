**Two infinite product families are excluded for simultaneous shifts \(9\) and \(25\) on the literal progression.** They include the entire squarefree kernels \(145\) and \(13\), both of which pass the negative Pell existence test. The obstruction uses the exponent in the global Pell orbit. For kernel \(13\), the same assigned displacement and complement kernels pass locally at \(2,3,7,17\), but their global exponent conditions at \(7\) and \(17\) conflict.

### The two exclusions

Write \(T=t+17\) and \(C=T-4q\). A simultaneous pair requires
\[
J^2+4=qC,\qquad T^2-16qC=(T-8q)^2.
\]
On the unchanged literal progression the replay gives
\[
T\equiv4\pmod7,\qquad T\equiv14\pmod{17}.
\]

1. **Products \((a^2+1)h^2\)** are excluded whenever \(a>0\), \(4\mid a\), and \(a\equiv\pm5\bmod17\).
2. **Products \((a^2+4)h^2\)** are excluded whenever \(a>0\) is odd and \(a\equiv\pm3\) modulo both \(7\) and \(17\).

Neither statement needs \(a^2+1\) or \(a^2+4\) to be squarefree. Examples of infinite parameter progressions are \(12+204j\) and \(3+714j\), respectively. Both have \(3\mid a\), so they pass the earlier product condition modulo \(3\).

For the first family set \(D=a^2+1\) and \(\epsilon=a+\sqrt D\). In \(J^2-Dh^2=-4\), both \(J,h\) are even. Indeed, opposite parities fail modulo \(2\), and the odd–odd case fails modulo \(8\) since \(D\equiv1\bmod8\). Thus \(\alpha=(J+h\sqrt D)/2\) is an integer-coefficient norm-\(-1\) element.

For the second family set \(D=a^2+4\) and \(\epsilon=(a+\sqrt D)/2\). Now \(\alpha\) belongs to \(\mathbb Z[(1+\sqrt D)/2]\), since \(J,h\) have the same parity. Both cases admit the same elementary reduction. Multiply the positive \(\alpha\) by a power of \(\epsilon^2\) into \([\epsilon^{-1},\epsilon)\). Its coefficient then satisfies
\[
0<h=\frac{\alpha+\alpha^{-1}}{\sqrt D}
\le\frac{\epsilon+\epsilon^{-1}}{\sqrt D}.
\]
The bound is \(2\) in the first family and \(1\) in the second. The allowed parity forces equality, which occurs at the lower endpoint. Consequently every solution with \(J\ge0,\ h>0\) comes from \(\alpha=\epsilon^{2n+1}\), \(n\ge0\).

In family 1 the orbit modulo \(17\) has \(h\equiv\pm2\), so \(T^2-16Dh^2\equiv11\bmod17\), a nonsquare. In family 2 both orbit periods are eight, but the square tests allow
\[
n\bmod8\in\{0,3,4,7\}\quad\text{at }7,\qquad
n\bmod8\in\{1,2,5,6\}\quad\text{at }17.
\]
The lists are disjoint for either allowed sign of \(a\) at each prime. This is a finite test for an unbounded family, with no enumeration of displacement values or literal indices.

### Controls and scope

For the kernel-\(13\) control take \(q=193x^2\), \(C=2509y^2\). On the literal target residues the local values \((q,C,J^2)\) can be \((2,3,2)\bmod7\) and \((6,7,4)\bmod17\). All needed square tests are on units, so they lift. At \(2\) and \(3\) use \(q=1\), \(C=t+13\), \(J^2=t+9\), with the stated square classes. These are exact local controls on the literal targets. They do not give integer witnesses.

Off the literal CRT, \(a=1635\) gives \(t=2673216\), \(q=1\), \(C=a^2+4\), and true simultaneous coordinates \((a,0)\) and \((a,4)\). This confirms that the second exclusion uses the fixed target residues. The literal \(R,M\), all eight positives, 47 negatives, and \(e=73\) remain unchanged. Other product classes and the unrestricted scalar norm questions remain open.

### Replay

Run `python displacement_pell_orbits.py`. Both exclusions concern joint representations, not individual scalar norms or arbitrary product kernels.
