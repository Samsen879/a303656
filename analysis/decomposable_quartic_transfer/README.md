**A decomposable quartic can add a sixth norm only if a derived quadratic gives the norm identity while missing the literal CRT class locally.** This rules out aligned vertices, including pure centered fourth powers. For 21 of the 24 offsets prime to 5 in \(0,\ldots,29\), the derived vertex must also have a pole at an assigned inert prime. I verified a two-step control for offset 17 that passes at both 5 and 139 and retains all five norms and 47 negatives, but fails at 211.

### Transfer from two steps to one

Write the two quadratics as
\[
f(y)=c+a(y-r)^2,\qquad g(x)=s+h(x-w)^2,\qquad
d=s-r,\qquad C=f(s)=c+ad^2.
\]
Suppose \(b_*=f(g(x_0))\in B+S\mathbb Z\) for a rational input \(x_0\), where \(B+S\mathbb Z\) is the certified octic class. Let \(\theta\) be a root of \(F_o\) for \(5\nmid o\), and \(K=\mathbb Q(\theta)\).

The outer preimage is \(r\pm\sqrt{\delta}\), where \(\delta=(\theta-c)/a\). Its root field excludes \(i\): otherwise the outer quadratic alone would supply a norm identity and would meet the CRT class at \(g(x_0)\), contrary to the one-step theorem. Consequently a norm identity after the second step requires \((d-\sqrt\delta)/h\) to be square in the outer root field. If \(\delta\) is already square in \(K\), both signs must pass. Taking a norm down to \(K\), or multiplying the two tests in the split case, gives
\[
d^2-\delta=\frac{C-\theta}{a}\in K^{\times2}.
\]
Thus \(b=C+ay^2\) itself supplies the rational-function norm identity.

This is only a transfer of the **identity**. At the prime assigned to \(o\) in the replay, the derived quadratic cannot hit \(b_*\) even with a \(p\)-adic input, by the previous character-and-CRT test. Therefore
\[
\frac{b_*-C}{a}=(g(x_0)-r)^2-d^2
\]
must be nonsquare in \(\mathbb Q_p\), with zero also excluded. In particular the vertices cannot be aligned (\(d=0\)), and \(v_p(g(x_0)-r)<v_p(d)\) is impossible whenever the two quantities are nonzero. The first term would dominate and the difference would be a square.

The derived vertex \(C\) must have a pole at 5, since \(v_5(\theta)=-1/8\) would otherwise give an odd normalized valuation of \((C-\theta)/a\) in the degree-eight root field. At the assigned inert prime the field-square rows alone also exclude integral \(C\) for all offsets in the table except \(6,17,22\). Offset 15 still fails the inherited 3-adic guard.

### Strict two-step control

Use
\[
g(x)=1+x^2,\qquad
f(g(x))=B+\frac{264}{5}\bigl((1+x^2)^2-(1+422^2)^2\bigr).
\]
Every \(x=422+5Sk\) gives an integer \(b\equiv B\bmod S\).

At 5 the outer vertex is integral and its slope has valuation \(-1\). Over \(\mathbb Q_5(\theta)\) the outer radicand has valuation \(7/8\); its square root has positive valuation \(7/16\). Both inner radicands are therefore \(-1\) times principal units, hence squares since \(i\in\mathbb Q_5\). At 139 the replay verifies that the full degree-32 composition for offset 17 has eight distinct irreducible quadratic factors and four distinct irreducible quartic factors. They lift to even-degree unramified factors, giving a local Gaussian norm identity. But its derived vertex is \(83\bmod139\), and \((B-C)/a\) is a nonsquare there. The CRT row does not transfer.

At \(k\equiv17\bmod211^2\), one has \(t+17\equiv211\cdot140\bmod211^2\). This is an actual failure of offset 17 on the control, with the five existing norms, all 47 negatives and exact \(e=73\) intact. The transfer theorem leaves nonaligned decomposable quartics open and gives no frozen Pell inference.


### Replay

Run `python -B decomposable_cover.py`. This does not exclude all nonaligned quartics.
