# Reduce rank-7 factoring to two fourth-root targets at conductor 65

Identifies the image of the split-conductor ambiguity map in kernel fourth powers. Either of two independently checked kernel-square targets, if it has a certified fourth root, yields a proper saturated divisor of literal C. Fourth-root membership and both literal decisions remain unknown. Exact true/false controls replayed.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** There is now a factoring criterion with two explicit targets in the order of conductor \(65\). A certified fourth root of **either** target yields a proper saturated divisor of \(C\) by one projection and one class square. I verified that both literal targets are kernel squares. Their fourth-power membership remains open.

### Fourth-root criterion

Let \(G_f\to G\) be extension from the order of odd split conductor \(f\) to the original order, and let \(K\) be its kernel. Write \(V=G[2]\cap G^2\). For \(a\in V\), choose an ambiguous lift \(t\). At each conductor prime \(p\equiv1\bmod4\), the conductor character of \(t\) is independent of the chosen ambiguous lift. Denote the vector of these signs by \(\Lambda(a)\). Then
\[
\frac{K\cap G_f^4}{K^4}\subseteq\frac{K^2}{K^4}
\quad\text{is exactly the image of }\Lambda,
\]
where a square in the \(p\)-component of \(K^2/K^4\) is labelled by the quadratic character of its root in \(K\).

To prove this, take \(W\) with \(W^4\in K\). The projection \(a\) of \(W^2\) belongs to \(V\). Write \(W^2=tk\), with \(k\in K\). The conductor characters of \(W^2\) are positive, so those of \(k\) equal those of \(t\). Since \(t^2=1\), we have \(W^4=k^2\). The split kernel component at \(p^e\) is cyclic of order \(p^{e-1}(p-1)\), giving one coordinate in \(K^2/K^4\) precisely when \(p\equiv1\bmod4\). Conversely, for any \(a\in V\), lift a square root of \(a\) from \(G\) and run the same argument. Multiplication by a fourth power in \(K\) permits every representative of the resulting coset.

For the literal \(C\), take \(f=65\) and \(D=65^2C\). The two targets, written as forms with half-middle coefficient, are
\[
\kappa_5=(25,0,D/25),\qquad
\kappa_{13}=(169,0,D/169).
\]
Their vectors in \(K^2/K^4\) are \((-,+)\) and \((+,-)\). The identity and original dyadic class have vectors \((+,+)\) and \((-,-)\), respectively, if they lie in \(V\). A fourth root of a single target therefore projects after squaring to an ambiguous form outside those two classes. Its reduced boundary gives a proper saturated factor of \(C\). Among the original five auxiliary primes, **both \(5\) and \(13\) are needed** for this distinction. The other three contribute no coordinate to \(K^2/K^4\), and either of the two alone identifies the nonzero sign with the dyadic sign.

There is a limit to the certificate. Since the projected ambiguous class is a square, the original mod-\(4\) genus character is positive. For \(C\equiv1\bmod8\), that character is positive on the dyadic class and equals \((-1/d)\) on the class of a saturated factor \(d\). Thus the extracted blocks are both \(1\bmod4\). **A proper split alone does not decide the two-square question.**

The verifier checks exact fourth-root witnesses on three controls. It extracts \(5\cdot29\) from the true norm \(145\), gets a trivial split from \(73\) when the projected class is dyadic, and extracts \(21\cdot37\) from \(777\), where the recovered block \(21\) has \(v_3=1\). It also checks why the class must be read in \(K^2/K^4\): at conductor \(17\), the order-two kernel element itself has a fourth root with trivial projected square.

### Standalone Python replay

Run `python3 -I -B check.py` in this directory.
