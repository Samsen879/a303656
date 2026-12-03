# Anchor nonconcentration in the macroscopic Gap-24 quotient grid

Use the original unselected phases \(73,181\bmod216\), \(H=CX^{2/3}\), \(L=1+\log X\), and the literal start intervals \(J=[U,V]\subset[X/3,X]\) of length at least \(C_B X^{5/6+b}L^{46/3}\), with \(\beta/2<b<\beta<1/87\). Use the same canonical primitive origins and original live-row test as in the macroscopic quotient argument. Keep only \(c_*\sqrt X\le\|s\|\le\sqrt X\), with fixed \(c_*>0\).

Put \(\theta=\rho\cdot s/\|s\|^2\). In a quotient grid with cell width \(K/X\), \(0<K\le H\), let \(N_{\alpha,\nu}(Z)\) be the number of original live **anchor-labelled** addresses in cell \(\nu\), and \(U_{\alpha,\nu}(Z)\) their total original positive weight. A single cell at any original real start has
\[
 N_{\alpha,\nu}(Z)\ll_{\varepsilon} X^{5/9+\varepsilon}.
 \tag{1}
\]
Consequently
\[
 \mathbb E_J\sum_\nu N_{\alpha,\nu}^2
     \ll_\varepsilon X^{5/9+\varepsilon}H/L,\qquad
 \mathbb E_J\sum_\nu U_{\alpha,\nu}^2
     \ll_\varepsilon X^{5/9+\varepsilon}H/L^3 .
 \tag{2}
\]
The **whole** same-start translated sector \(|\theta_2-\theta_1-d(Z)|\le K/X\), with any common measurable shift \(d(Z)\), has absolute normalized mixed mean \(O_\varepsilon(X^{5/9+\varepsilon}H/L^3)\). This holds with the original adverse residue terms and any further pair mask, including distinct pivots and anchors. At \(K\asymp H/L\), the bound is smaller than the critical mixed scale \(H^2/L^4\) by \(O_\varepsilon(X^{-1/9+\varepsilon}L)\). It also holds at \(K\asymp H\). It makes no assertion about the total over unrestricted quotient differences, or a positive simultaneous clipped margin.

## 1. A rectangle estimate for an integer modulus

The elementary modular-hyperbola input follows Cilleruelo–Garaev and the composite-modulus form in [Pascadi, Lemmas 4.3–4.4](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/large-sieve-inequalities-for-exceptional-maass-forms-and-the-greatest-prime-factor-of/DC9B30CB4824955671C7B018C473863A). Here is the special-case proof used below.

Let \(Q\ge2\), \(\gcd(\lambda,Q)=1\). Let two real intervals have lengths at most \(M,N\), with \(1\le M,N\ll Q\), \(M^2\ll QN\) and \(N^2\ll QM\). The number of their integer pairs satisfying \(u z\equiv\lambda\bmod Q\) is
\[
 \ll_\varepsilon Q^\varepsilon
       \left(1+(MN)^{2/3}Q^{-1/3}\right).
 \tag{3}
\]
Take integer origins \(a,b\) in the intervals and write \(u=a+x,\ z=b+y\), with \(|x|\le M,\ |y|\le N\); empty intervals have no contribution. Set \(D=(MN)^{2/3}Q^{-1/3}\), and take \(P=\lceil N/D\rceil,\ R=\lceil M/D\rceil\). The balance assumptions make these comparable to \(N/D,M/D\). Pigeonholing the \(PR+1\) points \((k a/Q,k b/Q)\) modulo 1 gives an integer \(1\le t\le PR\) for which the least residues \(a'\) of \(ta\) and \(b'\) of \(tb\) satisfy \(|a'|\le Q/P,\ |b'|\le Q/R\). If \(r\) is a fixed residue of \(t(\lambda-ab)\), a solution has
\[
 txy+b'x+a'y=r+\ell Q,\qquad
 (tx+a')(ty+b')=t(r+\ell Q)+a'b'.
\]
There are \(O(1+D)\) possible \(\ell\) because \(tMN/Q\ll D,\ M/R\ll D,\ N/P\ll D\). Every nonzero right side is polynomially bounded in \(Q\), so contributes \(O_\varepsilon(Q^\varepsilon)\) factor pairs by the divisor bound. A zero right side fixes \(u\) or \(z\). The other coordinate has just one congruence class modulo \(Q\) since \(\lambda\) is a unit, hence \(O(1)\) candidates in the relevant interval. No inverse of \(t\bmod Q\) is used, and \(Q\) need not be prime.

## 2. Geometry of one live quotient cell

At a primitive original top \(\rho=(Q,u)\), with \(Q,u\equiv659,656\bmod1080\), write the actual bottom \((z,w)=2s+j\rho\), \(j\) an even integer, \(\det(\rho,s)=3\). In this macroscopic chart there are \(O(1)\) possible \(j\)'s, uniformly by the original high-top and norm bounds. Let \(a=\|s\|^2\), \(A=\|\rho\|^2\), and \(c=\rho\cdot s=a\theta\). The exact identities are
\[
 \begin{gathered}
 A=a\theta^2+9/a,\qquad
 m+12=aP_j(\theta)+9(1+j^2)/a,\qquad
 P_j(\theta)=\theta^2+(j\theta+2)^2,\\
 z=jQ+2(Qc-3u)/A=Q(j+2/\theta)+O(X^{-1/2}).
 \end{gathered}
 \tag{4}
\]
The constants may depend on \(c_*\). Both upper and positive lower bounds for \(|\theta|\) follow from \(a\asymp X\), \(A\asymp X\). For fixed \(j\) in one live quotient cell, \(P_j\) is bounded below by \(4/(1+j^2)\); its variation is \(O(K/X)\). The actual norm range is \(Z<m\le Z+H\), so subtracting the second identity in (4) gives \(a\)-diameter \(O(H+K)=O(H)\). Hence \(A\) lies in one interval of width \(O(H)\). At a fixed \(Q\), all candidate \(z\)'s lie in an interval of length \(O(1+K/\sqrt X)\) by the last identity and the lower bound for \(|\theta|\). These are containing intervals; the original endpoint atoms and signed translate have not been changed.

The determinant relation gives \(uz\equiv-6\bmod Q\), and \(\gcd(6,Q)=1\). Once \(Q,u,z\) are given, \(w\) is fixed. We use (3) at each pivot; ignoring phase and anchor restrictions at this counting step can only enlarge the number of underlying geometrical rows.

For \(0<u\le\sqrt H\), the common \(A\)-interval confines \(Q\) to an interval of length \(O(H/\sqrt X)\). There are \(O(H/\sqrt X+1)\) choices of \(Q\). At each such \(Q\), every \(z\) determines at most one \(u\in(0,Q)\) by invertibility; hence this sector contributes \(O(X^{1/3})\).

For a dyadic block \(T<u\le2T\), \(\sqrt H\le T\ll\sqrt X\), there are \(O(T^2/\sqrt X)\) possible \(Q\)'s. At each \(Q\) the common \(A\)-interval gives \(u\)-length \(O(H/T)\). Pad the \(z\)-length to \(O(H/\sqrt X)\). Take \(M\asymp H/T,\ N\asymp H/\sqrt X\) as upper lengths. Then \(M^2\ll QN,\ N^2\ll QM\), since \(T\ge\sqrt H\) and \(Q\asymp\sqrt X\). Applying (3) and summing these pivots gives
\[
 \ll_\varepsilon X^\varepsilon
      \left(\frac{T^2}{\sqrt X}+\frac{T^{4/3}H^{4/3}}{X}\right).
\]
Both terms increase geometrically in \(T\). Summing through \(\sqrt X\) is \(O_\varepsilon(X^{5/9+\varepsilon})\). The number of possible \(j\)'s is bounded. Finally, a physical row produces at most \(O_b(1)\) original anchor labels, since each \(q\ge X^b\) divides \(m(m+24)=O(X^2)\). This proves (1) for the genuine anchor-labelled grid. No uniform root distribution over the anchors is required.

## 3. Mean squares and the full specified cross-sector

The original pointwise unweighted survivor count summed over the split anchor dyad is \(O(H/L)\), counting the true labels. Thus \(\sum_\nu N_{\alpha,\nu}^2\le(\max_\nu N_{\alpha,\nu})\sum_\nu N_{\alpha,\nu}\) proves the first bound in (2). For the weighted cells use the genuine weights:
\[
 \sum_\nu U_{\alpha,\nu}^2
 \le (\max_\nu N_{\alpha,\nu})\!
       \sum_{i\ {\rm live\ in\ phase}\ \alpha} w_i^2.
\]
The pinned squared-weight start mean for the exact supports \(J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\) is \(O(H/L^3)\), giving the second bound.

For each real \(Z\), a translated band of radius one cell width meets only a bounded number of relative cell offsets around \(\lfloor d(Z)X/K\rfloor\). Drop any further pair mask by absolute values and bound the residue coefficients \(1,1,-3\) by their absolute values. For each possible cell offset Cauchy–Schwarz in the cell index costs at most
\[
 9\left(\sum_\nu U_{73,\nu}^2\sum_\nu U_{181,\nu}^2\right)^{1/2}.
\]
Apply Cauchy–Schwarz again in the actual start integral and use (2). This handles the complete cross term in the specified stationary band, including distinct-anchor off-diagonal pairs. It does not extend to a union of an unrestricted number of translated bands.

## Replay and pins

Place the pinned verifier from #3386 and its #3366 fixture in their named adjacent analysis directories, then run `python3 -I -B verify.py`. The finite checks use genuine macroscopic rows, the original weights, an integer real start and integer window endpoints, true anchors, and the adverse residue. They also exercise the rectangle factorization for a composite native pivot and its zero-factor case. The asymptotic saving follows from (3)–(4), not a finite extrapolation.

- [Macroscopic translate and exact Gaussian quotient](https://github.com/Samsen879/a303656/blob/9767c504045bea1fd3005bf19717b467ed859db9/analysis/a303656-gap24-macroscopic-quotient-packing/PROOF.md), SHA-256 c7546d533dc454480a995eacf3fd5f8453b2ba9372dee0c454cff81543a0f93c.
- [True survivor count and exact squared-weight start mean](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md), SHA-256 9dcef312cd1d38f45789d889dba249ad27c2815713a4f4c9687f0196840d28c2.
