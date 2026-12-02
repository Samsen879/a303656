**The two native label rectangles have simultaneous support on a positive proportion of each short-window slice**, using the two-label lower bound from #1819. On those targets, each rectangle contributes \(\gg(\log X)^{3/2}\) distinct true two-square hits. The new input is an all-fixed-moment upper bound for the actual Boolean count. It also gives a signed covariance truncation bound uniform over **arbitrary moving partitions of the physical window**. It does not determine the sign of the covariance left after truncation.

## True Boolean moments and their square-divisor tail

Fix \(A>0\) and \(0<\theta<1\). Put \(L=\log X\) and \(I_r=(x,x+Y]\cap(r\bmod216)\), with \((x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\), and \(r=71\) or \(179\). Let \(\mathcal S,\mathcal T\) be the native rectangles of #1819. Both use \(c\equiv0\bmod8\) and \(\log_X5^d\in[\theta/12,\theta/6]\). For \(\mathcal S\) use \(d\equiv8\bmod216\), \(\log_X3^c\in[\theta/4,\theta/3]\). For \(\mathcal T\) use \(d\equiv80\bmod216\), \(\log_X3^c\in[\theta/2,2\theta/3]\). Each has \(\asymp L^2\) distinct labels \(s=3^c+5^d\). The gap between consecutive allowed \(3^c\) exceeds the entire \(5^d\) range, and the height bands separate the two rectangles. [Native rectangles and pair lower bound, #1819](https://github.com/Samsen879/a303656/pull/1819/files)

Write \(U,V\) for the sums of \(b_2(n-s)\) over the two rectangles, and let \(\mathbb E\) denote the literal uniform average on \(I_r\). For a true hit, define
\[
 d_*(m)=\prod_{p\equiv3(4)}p^{v_p(m)/2}.
\]
Let \(U_Z,V_Z\) count only true hits with \(d_*(n-s)\le Z\). For every fixed integer \(j\ge1\) and \(0<\xi<1\), there is \(c_j>0\) such that, uniformly in \(Z\ge1\),
\[
\begin{aligned}
 \mathbb E(U+V)^j&\ll_j L^{3j/2},\\
 \mathbb E\!\left[((U-U_Z)+(V-V_Z))(U+V)^{j-1}\right]
 &\ll_{j,\xi}L^{3j/2}Z^{-1+\xi}+X^{-c_j}.
 \tag{1}
\end{aligned}
\]
The constants may also depend on \(A,\theta\). Both estimates hold for arbitrary subfamilies of the two rectangles.

### Proof

**Shared exponent collisions.** For every fixed \(C>0\), the mean over distinct native label pairs of
\[
 F_C(s-t)=\prod_{p\mid s-t}(1+C/p)
\]
is \(O_C(1)\), using \(L^4\) as the normalization. Here and below fixed factors at \(2,3,5\) can be absorbed into constants.

To see this, for \(0<|h|\le X\), one may bound \(F_C(h)\) by a constant times its squarefree divisor expansion restricted to \(e\le L^{1/10}\). Indeed, omit primes above \(L^\gamma\) for a sufficiently small fixed \(\gamma>0\). The omitted reciprocal sum through \(L^2\) is bounded by Mertens, and the part above \(L^2\) is \(o(1)\) by the size of \(h\). In the retained Euler product, the mean log divisor under normalized weights is at most \(C\sum_{p\le L^\gamma}(\log p)/p\). Choose \(\gamma\) to make this less than \((\log L)/20\). Markov retains at least half the product below \(L^{1/10}\).

For fixed other exponents, the test \(e\mid s-t\) fixes at most one residue class for \(c/8\) modulo \(\operatorname{ord}_e(3^8)\). Thus its normalized count is
\[
 O\!\left(\frac1{\operatorname{ord}_e(3^8)}+\frac1L\right).
\]
The \(1/L\) term sums to \(o(1)\) with the truncated weights \(C^{\omega(e)}/e\). The order term is summable even without truncation. On a dyadic order shell \([B,2B)\), every supporting prime divides \(\prod_{m\le2B}((3^8)^m-1)\), whose logarithm is \(O(B^2)\). Splitting the reciprocal prime sum at \((4B)^4\) bounds the shell Euler product by a fixed power of \(\log(4B)\). Division by \(B\) and summation over the shells proves the claim.

Consequently, for any fixed number \(k\) of distinct labels, the mean of a fixed power of \(F_C(\Delta)\), with \(\Delta=\prod_{i<i'}(s_i-s_{i'})\), is bounded. Use \(F_C(\Delta)\le\prod_{i<i'}F_C(s_i-s_{i'})\) and Hölder over the finitely many edges. This reads the same native indices on every edge.

**Sieve on the actual simultaneous progression.** The remainders on these slices are odd and coprime to \(3\). A true hit has the unique factorization \(n-s_i=d_i^2m_i\), where \(d_i=d_*(n-s_i)\) and all primes of \(m_i\) are \(1\bmod4\). First restrict all \(d_i\le X^\delta\), where \(\delta=1/(100j)\). Put \(v=\operatorname{lcm}(d_1,\ldots,d_k)\). The equations \(n\equiv s_i\bmod d_i^2\), together with \(n\equiv r\bmod216\), give either an empty set or one progression of modulus \(216v^2\). Compatibility requires \(\gcd(d_i,d_{i'})^2\mid s_i-s_{i'}\).

On that progression, sieve the inert primes \(p>2j+3\) not dividing \(v\). There are \(k\) forbidden roots unless some labels collide modulo \(p\), with each collision prime dividing \(\Delta\). Selberg’s upper sieve with support \(R=X^\delta\) bounds the number of true joint hits by
\[
 \ll_j \frac{Y}{v^2 L^{k/2}} F_C(\Delta)F_C(v)+R^4. \tag{2}
\]
Indeed, the Selberg denominator is bounded below by a constant times the Euler product through \(R^\gamma\), using the log-divisor truncation argument above with \(\gamma\) small. Mertens in \(3\bmod4\) gives \(\asymp L^{k/2}\) before the collision and omitted-prime factors. For the endpoint error, the square weights have absolute value at most one. Each divisor pair contributes an error at most \(k^{\omega([e,f])}\le [e,f]\le R^2\), since the interval count for each root has floor error at most one. There are at most \(R^2\) pairs. This proves (2) with the original open left and closed right endpoints. [Selberg upper sieve, Theorem 30 and Lemma 29](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

For each \(v\), there are at most \(\tau(v)^k\) tuples with this lcm. The mass
\[
 \sum_v \frac{\tau(v)^k F_C(v)}{v^2}
\]
converges, and its part with \(v>Z\) is \(O_{j,\xi}(Z^{-1+\xi})\) by multiplying by \((v/Z)^{1-\xi}\) and using the convergent Euler product. In particular, any branch with some \(d_i>Z\) is paid by this tail. The summed \(R^4\) error is at most \(X^{k\delta+4\delta}\) per label tuple. Branches with some \(d_i>X^\delta\) have count \(O_j(YX^{-\delta}+\sqrt X)\) per tuple by counting all square multiples on the marked axis. After averaging and summing the polylogarithmically many tuples these errors are \(O(X^{-c_j})\).

Finally, a term with \(k\) distinct labels in a \(j\)-fold product has \(O_j(L^{2k})\) possible tuples. Repeated copies collapse because the indicators are Boolean, and a marked copy still imposes its square-divisor cutoff after collapse. Apply the averaged collision bound to (2) and sum \(L^{2k}L^{-k/2}\) over \(k\le j\). This proves (1).

## Consequences on the same physical window

- **Simultaneous density.** Let \(E(n)\) count the cross-rectangle low-\(K\) pairs of #1819 at target \(n\). Its arithmetic lower bound on \(\gg L^4\) label pairs gives \(\mathbb E E\gg L^3\). As \(0\le E\le UV\), (1) gives \(\mathbb E E^2\ll L^6\). Paley–Zygmund yields \(E\gg L^3\) on a positive fraction of \(I_r\). By (1) again, a sufficiently large constant \(M\) makes the proportion with \(U+V>M L^{3/2}\) smaller than half that fraction. On the remaining targets, the low-\(K\) pair graph has \(\gg L^{3/2}\) incident labels on **each** side. The same argument bounds the mass on any target subset of relative size \(\alpha\) by \(O_m(\alpha^{1-1/m}L^3)\) for every fixed \(m>1\). Thus a vanishing fraction of targets cannot carry the positive main-order pair mass. This density conclusion uses the stated pair lower bound in #1819, whose source flags its analytic inputs for independent audit. The proof of (1) is independent of that lower bound.

- **Signed truncation after conditioning.** Let \(P_{\mathcal A}\) be conditional expectation for any partition of \(I_r\), including one depending on \(X\), and write \(D_{\mathcal A}=1-P_{\mathcal A}\). Then
  \[
  \left|
  \langle D_{\mathcal A}U,D_{\mathcal A}V\rangle-
  \langle D_{\mathcal A}U_Z,D_{\mathcal A}V_Z\rangle
  \right|
  \ll_\xi L^3 Z^{-(1-\xi)/2}+X^{-c}
  \]
  for some \(c>0\). Use (1) with \(j=2\) to bound the squared norm of either discarded count, then use contraction and Cauchy–Schwarz. There is no cost in the number or moduli of the cells. In particular, any \(Z(X)\to\infty\) changes the normalized signed covariance by \(o(1)\), even for a moving projection. The remaining main-order problem is the genuine covariance of the truncated Boolean counts. This estimate gives neither its sign nor a new global exception constant.

## Exact controls

The finite replay checks two directions of covariance sign reversal under truncation for small native labels. It also checks a cross-phase pair with literal \(d=8,80\) in each slice. Both remainders are actual norms, one is divisible by \(7^2\), and the other is a unit at \(7\). The finite windows test the identities independently of the asymptotic height ranges.

Run `python3 -I -B check.py` for finite exact controls. These do not verify the asymptotic proof. Independent analytic review is pending. The main-order lower-bound consequence explicitly depends on #1819; the upper bounds do not.
