# Exact actual local trace and difference tests at 7

**At 7, both \(T\) and \(T+\tau\) are actual local differences over \(\mathbb Q_7(i)\). The rational class \(\tau\) is a local difference, but it is not a local trace.** The regular-model calculation gives exact criteria for both images and a quotient \((\mathbb Z/2)^2\) for each. The dyadic case was left open. Literal \(C\) and global \(T\) remain **UNKNOWN**.

### The semistable fiber at 7

Put \(z=X-t\), \(g(z)=G(t+z)\), and \(h(z)=-zg(z)J(z)\). Work first over \(K'=\mathbb Q_7(\varpi)\), with \(\varpi^3=7\), and normalize \(v(\varpi)=1\). The successive clusters at zero have sizes \(6,5,2\) and depths \(6,8,24\). The first contains the near rational \(G\)-root, the second contains the three cubic \(J\)-roots, and the innermost pair is \(B\) and the deep rational \(J\)-root.

The three scaled reductions of \(h\) are as follows. The last column removes the square factor from the reduction.

| Depth | Valuation removed | Normalized component equation |
|---:|---:|---|
| 6 | 36 | \(Y^2=-5w(2+5w)\) |
| 8 | 46 | \(Y^2=-2(2+5w^3)\) |
| 24 | 78 | \(Y^2=-2w(4+2w)\) |

The outer component is the double cover defined by \(h(z)/z^6\bmod7\), which is squarefree of degree 28. The cubic residual equation at depth 8 has three distinct nonzero roots. Thus there are no additional branch collisions on these charts.

The graph consists of a cycle of length 12 between the outer and depth-6 vertices, a bridge of length 1 to the depth-8 vertex, and a cycle of length 32 with the depth-24 vertex at its midpoint. The even cluster separations give two paths of lengths 6 and 16, respectively. The odd separation of length \(8-6=2\) gives the bridge of length 1. On both cycles the two paths are exchanged by Frobenius: the relevant residual square classes are \(-25\) and \(-4\), both \(3\bmod7\). These charts give semistable reduction over \(K'\) and the component group
\[
\Phi=\mathbb Z/12\oplus\mathbb Z/32,\qquad \sigma|_\Phi=-1.
\]
The graph rules are those of the semistable cluster theorem. [Dokchitser–Dokchitser–Maistret–Morgan, Theorem 8.6](https://link.springer.com/article/10.1007/s00208-021-02319-y)

### Exact trace and difference tests

Let \(L=\mathbb Q_7(i)\), \(L'=K'(i)\), and let \(c'\) denote specialization to \(\Phi\) after base change to \(L'\). Then
\[
\begin{aligned}
(1-\sigma)\operatorname{Jac}(H_-)(L)
&=\{Y:\ \sigma Y=-Y,\ c'(Y)\in 2\Phi\},\\
(1+\sigma)\operatorname{Jac}(H_-)(L)
&=\{Y:\ \sigma Y=Y,\ c'(Y)=0\}.
\end{aligned}
\]

Over \(L'\), the component maps of \(1-\sigma\) and \(1+\sigma\) are multiplication by 2 and zero. In the difference calculation, choose a lift of a component preimage over \(\mathbb F_{49}\), which exists by Lang’s theorem on the connected special fiber. The residual error is then in the identity component. On that component, \(1-\mathrm{Frob}\) and \(1+\mathrm{Frob}\) solve their respective equations over \(\mathbb F_{49}\): a geometric preimage of a target with the required sign is fixed by \(\mathrm{Frob}^2\). Smooth lifting followed by halving the error in the formal kernel gives the exact equation over \(L'\). Finally, corestriction to \(L\) sends a solution for a target \(Y\) to one for \(3Y\). Subtracting \(Y\) from the preimage removes \(2Y\), since \(Y\) has the required sign. This proves both criteria over the original local field.

Taking the outer vertex as origin, the depth-6, depth-8 and depth-24 vertices give the classes \((6,0),(6,0),(6,16)\). Therefore:

| Literal class | Component class | Actual difference? | Actual trace? |
|---|---:|---|---|
| \(T=[B-I_+]\) | \((6,16)\) | Yes | |
| \(T+\tau\) | \((6,0)\) | Yes | |
| \(\tau\) | \((0,16)\) | Yes | No |

For \(\tau\), the six \(J\)-sections specialize as two on the outer component, three at depth 8 and one at depth 24, with \(6B\) subtracted. The blank trace entries are anti-invariant targets for the difference question.

The difference quotient has all four parity classes. Over \(L'\), any component class admits an anti-invariant lift: take a lift and subtract an identity-component preimage of its trace. The cubic Galois action fixes the two cycles on components, so corestriction multiplies component classes by 3 and preserves both parities. For the rational trace quotient, the branch differences from \(B\) to the near \(G\)-root and to the simple outer \(G\)-root at \(z\equiv1\bmod7\) give \((0,16)\) and \((6,16)\). They generate \(\Phi[2]\), proving the second quotient also has order four.


### Independent replay

Run `python3 -I -B verify.py` with SymPy for the literal scaled charts and specialization coordinates. Over the cubic tame extension, all roots are unramified over its maximal unramified completion, by the distinct residual roots in the stated charts. The principal depths and removed valuations satisfy the published semistability criterion. The cubic extension is Galois since Q7 contains the third roots of unity; its group acts trivially on the two component cycles (alternatively the automorphism group of Z/12⊕Z/32 is a 2-group). The descent back to Q7(i) uses commuting corestriction and the stated odd degree, not an inference from the ambient Kummer word. Neither C nor global T is decided.
