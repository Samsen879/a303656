# Give the complete 7-adic branch word for integral septics

**The three corrected \(7\)-adic character bits now cover all monic separable integral septics with an ordinate**, including repeated \(q\), repeated \(g_2\), and arbitrary multiplicity at \(X-2\). The multiple \(X-2\) cluster adds no parity condition. This follows from six depth cases for the literal polynomial, including the three tie depths.

The replay gives two irreducible septics with repeated \(g_2\), both with ordinates and square sextic resultants at \(7\). They differ in the corrected \(g_2\) bit alone. A third irreducible control passes all three bits with a **nonsplit** double cluster at \(X-2\). These are local statements. **The original \(T\) and \(C\) remain UNKNOWN.**

### Repeated simple branches

Let \(S\in\mathbb Z_7[X]\) be monic, separable, and coprime to \(H=(t-X)G(X)J(X-t)\), and assume \(H\) is square in \(\mathbb Q_7[X]/S\). Let \(f\) be any simple irreducible factor of \(\bar H\), with \(m=v_f(\bar S)\). Write
\[
U_f=\bar S/f^m,\qquad D_f=\bar H/f.
\]
At the unramified branch field \(E=\mathbb Q_7(\beta)\) associated to \(f\), \(S(\beta)\) has even valuation. Its unit square class is the class of
\[
(-1)^m U_f(\bar\beta)/D_f(\bar\beta)^m.
\]

For each support root \(\alpha\) reducing to \(\bar\beta\), simplicity of the branch and the ordinate give \([\beta-\alpha]=[-H'(\beta)^{-1}]\) in \(E(\alpha)\). Taking norms to \(E\) over those support factors gives exponent \(m\), including when those factors are ramified. The other roots over \(f\) contribute the residue \(f'(\bar\beta)^m\), and all roots away from \(f\) contribute \(U_f(\bar\beta)\). The equality \(H'(\beta)\bmod7=f'(\bar\beta)D_f(\bar\beta)\) cancels the derivative. This proves the formula at arbitrary multiplicity.

### Why the multiple branch adds no parity bit

Write \(d=\alpha-t\) for a support root reducing to \(2\), and \(a=v_7(d)>0\), using \(v_7(7)=1\). The literal small branch roots, measured from \(t\), consist of one \(G\)-root of depth \(2\), three sextic roots of depth \(8/3\), and one sextic root of depth \(8\). The corresponding fields have residue field \(\mathbb F_7\).

Let \(F=\mathbb Q_7(\alpha)\) and let \(v_F\) be integer-normalized. The ordinate gives the following exhaustive restrictions.

| Depth \(a\) | Consequence |
|---|---|
| \(0<a<2\) | The unit \(H(\alpha)/d^6\) has residue \(-25\), so the residue degree of \(F\) is even. |
| \(a=2,\ 8/3,\ 8\) | \(v_F(d)\) is even from the value group and the displayed depths. |
| \(2<a<8/3\) | \(v_F(H(\alpha))=2e(F)+5v_F(d)\), so \(v_F(d)\) is even. |
| \(8/3<a<8\) | The unit \(H(\alpha)/(7^{10}d^2)\) has residue \(-4\), so the residue degree is even. |
| \(a>8\) | \(v_F(H(\alpha))=18e(F)+v_F(d)\), so \(v_F(d)\) is even. |

Thus the norm of \(d\) from every support component has even valuation. In particular \(v_7(S(t))\) is even, whatever the multiplicity at \(2\).

To evaluate at a small branch root \(\beta\), compare its depth \(b\) with \(a\) after extending to \(\mathbb Q_7(\beta,\alpha)\). If \(a<b\), the distance has the valuation of \(d\), and the same norm-parity argument applies. If \(a>b\), the distance has depth \(b\), which is even in the integer normalization of the branch field. At equal depths:

- At \(2\) and \(8\), the ordinate forces the distance to the tied branch root to have even valuation. At \(2\), the other contributions to \(v_7(H(\alpha))\) are \(2+8\). At \(8\), they are \(8+2+8\), with the last \(8\) from the three cubic roots.
- At \(8/3\), the three cubic roots have pairwise distance exactly \(8/3\). In fact \(J'(\beta-t)\) has valuation \(8\), since its leading terms there reduce to \(-3J_1\). The depth-eight root contributes \(8/3\) to this derivative valuation, so both remaining distances are exactly \(8/3\). A support root can be closer to at most one of the cubic roots. At any such closer root, the ordinate forces even valuation of the distance, since all other contributions are even in the integer normalization.

Taking norms over the support factors gives even valuation of \(S(\beta)\) at each small branch field. Its residue field is \(\mathbb F_7\), so adjoining \(i\) makes every unit square. Hence all these ratios \(S(\beta)/S(t)\) are automatically square after adjoining \(i\).

**Exact consequence.** Under the ordinate hypothesis, for any degree-seven \(\bar S\), all branch ratios away from \(t\) are square over the respective \(7\)-adic fields with \(i\) adjoined exactly when
\[
\chi_f\!\left(U_f/D_f^{m}\right)=+1
\qquad(f=q,g_2,g_{20}).
\]
Here \(m=v_f(\bar S)\) is taken separately in each row. Odd-degree simple branches contribute no bit, and \(m=0\) at \(g_{20}\). These local ratio tests are necessary for the designated global word.


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. Under a genuine local ordinate, all multiplicities at both simple and multiple branch residues are allowed in the exact three-bit criterion. Derivative cancellation handles repeated simple branches, and depth plus norm parity handles the multiple X-2 cluster. Exact repeated-g2 and nonsplit X-2 local fixtures passed. No global original T or C resolution.
