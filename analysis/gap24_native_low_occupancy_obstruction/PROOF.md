# Signed grouping and a native low-occupancy obstruction

Fix \(H=CX^{2/3}\), \(B=H/\log\log X\), \(L=1+\log X\), \(v=X^\beta\), \(0<\beta<1/87\), and \(\beta/2<b<\beta\). Use the two phases \(73,181\bmod216\), the original bulk \(a_0\le Z-H\) and real \(Z\in[X/3,X]\), and the complete two-sided spectrum at original nonempty squarefree denominators. The physical cuts are \((Z,Z+H]\). The bins are \(I_j=\{\pi\equiv1\bmod4:v^{2^{-j-1}}<\pi\le v^{2^{-j}}\}\) and \(m_j=13+2j\). [Growing-rank baseline, exact #3086 head](https://github.com/Samsen879/a303656/commit/e661239db26fc8a3a5e6b96075d8c6e706d55027)

**Native control.** Fix \(0<\eta<1\). Use one anchor prime \(q\) in the whole dyad \([X^b,2X^b)\), and from each complete bin \(I_j\subset[(\log L)^2,L^\eta]\) choose either no primes or at most \(\nu\) primes, for \(\nu=1\) or \(2\). For each phase, and all sufficiently large \(X\), there is a native bulk row and a real critical window having one phase address in its sharp cut, for which the **full signed contribution of this row**, summed over this denominator family and both frequency signs, has negative sign and magnitude
\[
 L^{-1}(\log L)^{\gamma_\nu+o(1)},\qquad
 \gamma_1=\log_2(1+\log2),\quad
 \gamma_2=\log_2\!\bigl(1+\log2+(\log2)^2/2\bigr).
 \tag{1}
\]
The same sign and order hold on this row when the address is at the literal upper or lower cut. This controls a single native row, including its smoothed tails; the sum over different rows remains open.

## Exactly centered physical factors

On a row set \(a_\pi=R_\pi(A)/\pi\), \(I_\pi(m)={\bf1}_{\pi\mid m(m+24)}\), \(t_\pi=y(\pi)a_\pi\), where \(y(\pi)=(\pi+1)/(2\pi-1)\), and
\[
 h_\pi(m)=y(\pi)(I_\pi(m)-a_\pi).
\]
The complete spectrum at \(D>1\) with the original two endpoint profiles periodizes to the following signed coefficient at a physical phase address \(j\):
\[
 c_D(m(j);A)=P_D(A)\prod_{\pi\mid D}h_\pi(m(j)).
 \tag{2}
\]
Indeed after the exact per-row zero cancellation of #3076, the projector with omitted divisor \(\ell\mid D\) gives
\(\mu(\ell)y(D)P_D(A)\prod_{\pi\mid\ell}a_\pi\prod_{\pi\mid D/\ell}I_\pi(m(j))\).
Summing yields (2). All terms multiply the same physical periodization difference \(f_{Z+H}(x+j)-f_Z(x+j)\) of the two original smoothed disks. The zero means cancel separately at the literal endpoints: the phase count modulo 108 times \(\prod_{\pi\mid D}R_\pi(A)/(108D)\) is common to the row mean of every projection, before \(\mu(\ell)\), so their sum is zero. [Whole-spectrum physical inversion](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a)

There is genuine complete-period cancellation: conditional on any phase class modulo 108 and any fixed native top, \(\sum_{j\bmod D}\prod_{\pi\mid D}h_\pi(m(j))=0\), with \(j\) here running over the \(D\) lifts of that phase class using step 108. This is CRT and the exact identities \(\sum_{j\bmod\pi}I_\pi(m(j))=R_\pi(A)\). It leaves open how these centered products average over many rows at the actual physical cuts.

For a collection choosing zero through \(\nu\) primes in later bins, (2) has an equivalent exact signed grouping. In the original Brun polynomial \(\mathcal L\), substitute \(t_\pi+h_\pi z_j\) in each participating bin \(j\); in bin 0 use the variable only for the primes in the anchor dyad. Keep degree 1 in \(z_0\) and degrees 0 through \(\nu\) in each participating later variable, then evaluate these variables at 1. This recovers precisely the sum of the marked \(P_D(A)\prod h_\pi\), with the original bin truncations and the one-bin correction retained. The grouping does not change the complete-period mean calculation.

## A uniform sign for low occupancies in the original coefficients

Use the original factors \(U_j=\sum_{a<m_j}(-1)^a e_a,\ V_j=e_{m_j}\), and \(\mathcal L=\prod_j U_j-\sum_j V_j\prod_{i\ne j}U_i\). For \(s_j=|D\cap I_j|\le2\), let \(Q_j=\prod_{\pi\in I_j\setminus D}(1-t_\pi)\), and \(l_j=m_j-s_j\ge11+2j\). The alternating remainder and \(V_j\) bound give
\[
 |(-1)^{s_j}U_j^{(s_j)}-Q_j|,\ |V_j^{(s_j)}|
 \le Q_j E_j,\qquad E_j\ge e_{l_j}(t)/Q_j .
\]
One can take \(\sum_j E_j<1/100\) uniformly in native rows and low occupancies, for sufficiently large \(X\). Indeed for \(j<10\) the lower bin endpoint tends to infinity, so the split-prime Mertens formula gives \(\sum_{\pi\in I_j} t_\pi\le1\) because \(t_\pi\le2/\pi+O(\pi^{-2})\) and the limiting bound is \(\log2\). Then \(Q_j\ge e^{-2}\), so \(E_j\le9/(11+2j)!\). For \(j\ge10\) use the Original Brun bin bound \(\sum 2/\pi\le3\), hence \(\sum t_\pi\le4\) and \(Q_j\ge e^{-60/7}\). These latter errors sum to at most \(2\cdot3^9 4^{31}/31!\), using the ratio bound \(16/(32\cdot33)<1/2\). The two displayed numerical sums are below \(1/100\). These bounds remain valid when some variables are removed by marking. 

Normalize the extracted product and correction by \((-1)^{|D|}\prod_jQ_j\). The normalized product differs from one by at most a constant times \(\sum E_j\), and the normalized correction is in absolute value at most \(e^{\sum E_j}\sum E_j\); this keeps its original signs, including \((-1)^{s_j}\) at the correction bin. Therefore
\[
 \frac12\prod_{\pi\notin D}(1-t_\pi)
    \le (-1)^{\omega(D)}P_D(A)
    \le 2\prod_{\pi\notin D}(1-t_\pi).
 \tag{4}
\]
All products over primes in this proof use the eligible split primes \(\pi\le v\). [Original bin polynomial and cap](https://raw.githubusercontent.com/Samsen879/a303656/refs/heads/research/web4-o4-gap24-boolean-two-thirds/analysis/web4-o4-gap24-boolean-two-thirds/O4_round4_proof.md) · [Marked extraction precedent](https://github.com/Samsen879/a303656/commit/e661239db26fc8a3a5e6b96075d8c6e706d55027)

## Simultaneously empty native bins and a true anchor hit

Put \(Y=L^\eta\) and \(D_0=\prod_{\pi\le Y,\ \pi\equiv1(4)}\pi\). The elementary bound \(\log D_0\le Y\log Y=o(L)\) suffices. Use \(g=1\), \((s,t;c,b)=(11+216z,8+216z;2,2)\), with \(z\equiv0\bmod D_0\). This row is primitive, since \(s-t=3\) and \(s\equiv2\bmod3\), and has determinant six. Let \(j_*=46\) for phase 73 and \(j_*=100\) for phase 181. The opposite shift \(-j_*\) has phase 209 and 101, respectively. With the imposed CRT, the two norms at \(j_*\) reduce, modulo every split \(\pi\le Y\), to the two fixed norms computed on \((11,8;2,2)\). Their nonzero product has no prime factors above \((\log L)^2\) for large \(X\). Thus all the participating later bins are empty of hits at \(j_*\).

Choose a split \(q_0\in[X^b,2X^b)\). Writing \(T=s+t\), the norm at \(j_*\) as a polynomial in \(T\) is
\[
 m(j_*)=\tfrac12(1+j_*^2)(T^2+9)+4j_*T-4 .
\]
Its discriminant is \(-(3j_*^2-1)^2\), so it has a root modulo the large split prime \(q_0\). Since \(T=19+432z\), impose that root by one more CRT class. Now \(D_0q_0=X^{b+o(1)}=o(\sqrt X)\). In the resulting progression place \(s\sim\sqrt{X/(4(1+j_*^2))}\), giving \(m(j_*)\sim X/2\) and an original bulk row at the real start \(Z=m(j_*)-H/2\). The same holds at \(Z=m(j_*)-H\) and \(Z=m(j_*)\), for the two equality cases. Here \(j_*\) is the only phase address with norm within \(o(X)\) of the cuts: for \(j'\ne\pm j_*\), the leading difference is \(A(j'^2-j_*^2)\) and the linear term is \(O(\sqrt X\,|j'-j_*|)\), while \(-j_*\) fails the phase. The row therefore supplies a genuine short physical cut where the complete-period cancellation of the centered factors is unavailable.

At \(j_*\), every later marked prime contributes \(h_\pi=-t_\pi\). An anchor hit \(I_q=1\) gives \(h_q>0\), so by (4) all such coefficients (2) are negative, with no cancellation between their ranks or their permitted occupancies. The miss anchors give positive coefficients. Their total relative anchor factor is \(O(\sum_{q\in[X^b,2X^b)}1/q)=O_b(1/L)\), while \(q_0\) contributes a negative term bounded away from zero at the same normalization. There are only \(O_b(1)\) true anchor hits since \(m(m+24)=O(X^2)\). Thus even grouping over the full anchor dyad leaves a negative signed coefficient with magnitude comparable to
\[
 \prod_{\pi\le v}(1-t_\pi)
   \prod_{j\ {\rm selected}}
    \left(\sum_{s=0}^{\nu}
     e_s\left(\left\{\frac{t_\pi}{1-t_\pi}:\pi\in I_j\right\}\right)\right).
 \tag{5}
\]
For the lower inequality subtract the bounded miss sum from the true hit lower bound; the constants in (4) are uniform. The candidate denominators are actual supported marks of the Brun polynomial, since each bin occupancy is below its cap. Any later marked prime retains its omitted factor in (2) even though it has no hit at the chosen address.

At all split primes up to \(Y\), \(A\equiv185\), so only a fixed finite set can divide \(A(A-6)(A+6)\). Above \(Y\) the exceptional factors up to \(L\) cost a bounded product by Mertens, since \(\log L/\log Y=1/\eta\), and those beyond \(L\) cost a bounded product by \(|A(A-6)(A+6)|\ll X^3\). This gives \(\prod_{\pi\le v}(1-t_\pi)\asymp_{\beta,\eta}1/L\), also using \(t_\pi\le2/\pi+O(\pi^{-2})\) for its lower bound. In each selected bin \(R_\pi=4\), and Mertens gives \(\sum_{\pi\in I_j}t_\pi/(1-t_\pi)=\log2+o(1)\) uniformly. The square-weight sum is \(o(1)\) uniformly because the minimum prime tends to infinity. Thus the two bin factors in (5) are \(1+\log2+o(1)\) and \(1+\log2+(\log2)^2/2+o(1)\), respectively. There are \(\log_2(\log Y/\log((\log L)^2))+O(1)=(1+o(1))\log_2\log L\) complete bins. This gives (1) for the coefficient at the address. More generally the normalized product grows exactly when the sum of the positive nonempty-bin masses grows, since the individual masses are uniformly bounded and \(\log(1+t)\asymp t\) there. This gives a row-growth criterion for arbitrary subcollections of these empty bins.

Finally the exact physical kernel at the selected interior address is \(1+o(1)\) by the summable tails of #3076. At an equality atom it is \(1/2+o(1)\): the endpoint kernel is even of mass one, and the distance to the other endpoint has physical size \(H\), giving \(o(1)\) by its tail. Upper inclusion and lower exclusion of the sharp window still use the two closed disks in their original order. On every other address of this phase in the row the endpoint distances are \(\gg_{j_*} X(1+j'^2)\); the physical tails therefore sum to \(O((B/X)^{9/2})\). There are only \(X^{b+o(1)}\) selected denominators, since the later bins use at most two primes each with \(\pi\le Y\). Their other-address contribution is negligible even by the triangle inequality, using (4) and \(|h_\pi|\le1\). This completes the native row assertion. [Literal endpoint kernels and physical tails](https://github.com/Samsen879/a303656/commit/d124b1bc12e8955c6e9c625a02f187e5cd63c29a)

The exact grouping shows where cancellation is available over complete residue periods. The native control gives the opposing behavior inside a real critical cut, even after summing all anchor primes of its dyad. A bound for the total over rows would need a distribution or cancellation estimate across the actual determinant rows and short physical cuts. The row statement makes no lower-bound claim for that total or for the full Boolean problem.
