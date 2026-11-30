# Native symmetric anchor line with norm 25C

Use the two signed anchors \(u=2370,\ z=-2370\) from the original ternary witness. Now
\[
\delta=-4740=-4\cdot3\cdot5\cdot79,\qquad M_0=C-2370^2.
\]
The literal residues are \(M_0\equiv2\bmod3,\ M_0\equiv48\bmod79,\ M_0\equiv19\bmod25\). Both \(3\) and \(79\) are inert in this auxiliary real order and in the Gaussian field, so the same argument gives \(v_3(V)=v_{79}(V)=1\). The dyadic square test gives \(v_2(V)\in\{1,2\}\). In the first dyadic branch, \(L=M_0V-u\delta\) and \(B\) both have valuation one. In the second, both are divisible by four. Thus the exact normalized test is
\[
\eta=\frac{L+B\sqrt{M_0}}{948}
=a+b\sqrt{M_0}\in\mathbb Z[(1+\sqrt{M_0})/2],
\qquad N(\eta)=25C,\qquad a\equiv11850\bmod M_0 .
\]
Conversely, such an element recovers \(V=948(a-11850)/M_0\) and \(B=948b\).

The only correction at \(5\) is \((5),\mathfrak q_5^2\), or \(\overline{\mathfrak q}_5^{\,2}\), where \(\mathfrak q_5=(5,\sqrt{M_0}-2)\). The two roots modulo \(25\) are \(12,13\). The rational correction occurs exactly when \(5\mid V\). This reduces the auxiliary norm to **837 bits**, leaving the ideal of norm \(C\) and its trace orientation unresolved.

Two actual positive controls with these same signed anchors and inertness at \(79\) show that both types of correction at \(5\) can occur:

| Target | Primitive two-square coordinates | \((V,B)\) | Correction type |
|---:|---:|---:|---|
| \(5622041\) | \((2371,20)\) | \((-4740,-94800)\) | Rational at \(5\) |
| \(5640641\) | \((2375,4)\) | \((-948,-3792)\) | One-sided at \(5\) |

Run `python3 -I -S -B verify.py`. The result is an equivalent exact test on this symmetric line, not a solution or obstruction to all representations of C. The unresolved part is the class of the ideal of norm C and its actual residue.
