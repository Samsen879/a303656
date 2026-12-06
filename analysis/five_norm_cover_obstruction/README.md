**On the fixed five-positive family, no quadratic polynomial cover with 5-adically integral vertex can add an offset in \(0,\ldots,29\).** The obstruction works over rational functions, before the integer CRT test. A fractional-vertex cover can preserve the entire certified progression and evade the obstruction at 5. I give an exact control of that escape, including an odd valuation at 211 that rules out offset 13 on the control.

### The obstruction at 5

Write the certified octic as
\[
z=\frac{b^2+D^2+1}{2D},\qquad t=20z^2(z^2-1),
\]
with the fixed denominator \(D\) and the certified progression \(b\equiv B\bmod S\). The replay gives \(D\equiv2\bmod5\). For \(5\nmid o\), set
\[
F_o(b)=(b^2+D^2+1)^4-4D^2(b^2+D^2+1)^2+\frac{4D^4o}{5}.
\]
Then \(t+o=\frac5{4D^4}F_o(b)\). The reciprocal of \(5F_o\) is Eisenstein at 5. Thus \(F_o\) is irreducible over \(\mathbb Q_5\), and every root \(\theta\) has \(v_5(\theta)=-1/8\). In particular it is irreducible over \(\mathbb Q(i)\), which embeds in \(\mathbb Q_5\).

Now let \(b=q(x)=\alpha(x-r)^2+c\), with rational coefficients and \(\alpha\ne0\). If \(v_5(c)\ge0\), any root \(\xi\) of \(F_o(q(x))\) satisfies
\[
v_5(\xi-r)=-\frac{1+8v_5(\alpha)}{16}.
\]
The reduced denominator is 16. The root therefore has degree at least 16 over \(\mathbb Q_5\), proving irreducibility of the degree-16 composition. Its single irreducible factor has multiplicity one over \(\mathbb Q(i)\), which excludes a rational-function two-square identity. This includes every integer-coefficient quadratic with leading coefficient prime to 5. More generally, an integer-coefficient quadratic \(\alpha x^2+\beta x+\gamma\) can escape this proof only if \(v_5(\alpha)>2v_5(\beta)\).

The same argument works for a polynomial of any degree \(d\) with 5-integral coefficients and unit leading coefficient: a root of the composition has valuation \(-1/(8d)\). There is also an independent odd-degree obstruction for arbitrary rational coefficients. Over \(\mathbb Q(\theta)\), an odd-degree \(q(x)-\theta\) has an odd-degree factor of odd multiplicity. Its root field still excludes \(i\), so that factor gives an odd Gaussian valuation in the composition.

The only multiple of 5 in the window outside the five existing offsets is 15. Every point in the certified CRT class has \(81\mid t\), hence \(v_3(t+15)=1\). This rules out offset 15 as an **actual integer norm** on that class, even for covers beyond the vertex obstruction.

### Exact remaining gate and strict control

For a quadratic cover and \(5\nmid o\), the remaining global square-class test is
\[
\frac{\theta-c}{\alpha}\in-\mathbb Q(\theta)^{\times2}.
\]
Indeed, adjoining a root of \(q(x)-\theta\) must adjoin \(i\) for the simple factor above \(\theta\) to become a Gaussian norm. Since \(i\notin\mathbb Q(\theta)\), the displayed criterion is also sufficient for a rational-function identity. The scalar \(5/(4D^4)\) and the leading factor \(\alpha^8\) are themselves Gaussian norms.

The integer gate is separate. For \(q=P/m\) with \(P\in\mathbb Z[x]\), some integer input lies in the old class exactly when
\[
P(x)\equiv mB\pmod{mS}
\]
has a solution. A solution gives an entire input progression.

The explicit escaping cover is \(q(x)=B+Sx+5S^2x^2\). It preserves \(b\equiv B\bmod S\) for every integer \(x\), and its vertex \(c=B-1/20\) has valuation \(-1\). Over \(\mathbb Q_5(\theta)\), \((\theta-c)/\alpha\) is a square: \(-c/\alpha=(1-20B)/(100S^2)\) is a square in \(\mathbb Q_5\), and \(1-\theta/c\) is a principal unit. Thus the composition splits at 5. Yet at \(x\equiv15\bmod211^2\), the replay gives \(t+13\equiv211\cdot135\bmod211^2\). Those are actual targets retaining the five identities, all 47 negative witnesses, and the exact \(e=73\) residue, with offset 13 failing.

No sixth identity is certified here. The fractional-vertex global square-class test remains open, and none of these targets provides a frozen Pell gain.


### Replay

Run `python replay.py`. Irrational substitution, arbitrary fractional-vertex quadratic covers, additional isolated two-square values and a sixth global identity are not excluded by the integral-vertex obstruction. The explicit escape splits at 5 only, and the 211 calculation is a strict countercontrol on an actual subprogression.
