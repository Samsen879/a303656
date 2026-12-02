# One shared signed Fricke certificate for two named affine stock fibres

Only the literal assigned trace is certified. No wider stock rank or catalogue completeness is claimed.

**One shared word family excludes a positive-dimensional affine cell in both literal blocks, in every original ninth phase and at every lift depth.** The excluded cells are
\[
\begin{array}{ll}
m=5:&15a+b\equiv1\pmod{d/13},\\
m=25:&3a+b\equiv1\pmod{d/13}.
\end{array}
\]
At every retained stock prime these are primitive affine lines with \(q-2\) points. Both coordinates at \(13\) are free. The whole-stock ranks remain open.

### Shared signed certificate

Use \(X=\alpha^{25}\) and \(W=(H^{-1}X^3y)^{13}\) on the assigned trace. In the original address variables, \(X=x^5\) for \(m=5\) and \(X=x\) for \(m=25\). This gives the two different coefficients of \(a\) above.

On the respective cell, \(W\) has ninth order \(1\) for \(b_9=4\) in \(m=5\), or \(b_9=7\) in \(m=25\). It has exact order \(3\) on the other two labels. Each original phase contains one order-one label and two order-three labels.

The controller computes the linear Fricke factor and the primitive cubic factor from the same three traces. Their quadratic norms have **157,156** and **314,312** bits, and both have exact gcd **1** with the frozen signed \(V\). At a putative assigned-root hit, a single relative sign flip changes the stock reading by \(2(3\cdot25/m)a\) or \(2b\). A double flip changes it by \(2\). These are units at the retained stock coordinates. The designated constituent therefore reads the original signed word through the full \(p^k\) cap.


The checker runs `g++ -O3 controller.cpp -lgmpxx -lgmp -o controller && ./controller | diff -u ROOT_REPLAY.txt -`. For the independent nine-address check run `python3 -IB phases.py`. The linear factor and the primitive cubic quotient are exact polynomial factors, so the order-3 constituent must vanish at a true root for which the order-one identity is excluded by stock signs and the literal signed phase.
