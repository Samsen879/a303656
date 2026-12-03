# Cross-phase determinant pairs in the unselected Gap-24 pool

Fix \(H=CX^{2/3}\) with \(C>0\), \(\beta/2<b<\beta<1/87\), \(L=1+\log X\), \(W=1+\log L\), \(G=\log\log X\), and \(B=H/G\). The norm phases are \(73,181\bmod216\). Write \(F_{\alpha,+}=F_{\alpha,0}+F_{\alpha,1}\) for the original positive hit weights and \(S_{\alpha,0}\) for the original ordered middle-band sum in residue \(0\bmod5\). Nothing is removed or reweighted in the pool.

We construct a genuine positive sub-sum of \(F_{73,+}F_{181,+}\) of size at least
\[
 \gg \frac{H^2}{X^{1+2b}L^4}.
 \tag{1}
\]
Two separated norm slices also give a positive sub-sum of \(S_{73,0}S_{181,0}\) of size \(\gg H^4/(X^{2+4b}L^8)\). Both sub-sums use a common actual start \(Z\in[X/3,X]\), with all four norms and their mates strictly inside the window. These are subcritical positive contributions. They do not bound either signed comparison from below, or prove that the clipped margins are simultaneously positive.

## 1. Geometric and residue identity

Use \(\rho=(Q,u)\), with \(Q,u\equiv659,656\bmod1080\), respectively. Write \(A=\|\rho\|^2\). For an integral bottom \(v=(z,w)\) of determinant \(Qw-uz=6\), the original squared norms are
\[
 m=A+\|v\|^2-12,\qquad m+24=A+\|v\|^2+12,
\]
from the vectors \((Q-w,u+z)\) and \((Q+w,u-z)\). Take a primitive origin \(\sigma=(z_0,w_0)\equiv(137,2)\bmod1080\) satisfying \(Qw_0-uz_0=6\). Use the two actual signed bottoms \(v_\pm=\sigma\pm j\rho\) with \(j=81\), and let \(N=1+j^2=6562,\ D=\|\sigma\|^2,\ c=\rho\cdot\sigma\). Their exact norms are
\[
 m_\pm=NA+D-12\pm2jc,\qquad
 DA=c^2+36,\qquad
 Q=(z_0c+6w_0)/D,\quad u=(w_0c-6z_0)/D .
 \tag{2}
\]
These are two translates on the same determinant line. Our native class has \(\sigma\equiv(2,2)+405\rho\bmod1080\). Thus the marked translates are \(486\) and \(324\) modulo 1080 relative to \((2,2)\). Substitution in the norm gives \(m_+\equiv73,\ m_-\equiv181\bmod216\) and \(m_+\equiv m_-\equiv0\bmod5\).

For each origin the allowed tops are one arithmetic line with step \(1080\sigma\). To see existence, write \(Q=659+1080a,\ u=656+1080d\). The determinant condition is a linear equation \(w_0a-z_0d=(6-659w_0+656z_0)/1080\), whose right side is integral and whose coefficients are coprime. Its solutions have the claimed step. Every such top is primitive because its gcd divides 6 and \(Q\equiv659\bmod1080\) is coprime to 6. The parameter \(c\) on this line has step \(1080D\).

Multiplying a norm by \(D\) gives a quadratic in \(c\). For the two target equations on each sign, the discriminant divided by four is
\[
 \frac{\operatorname{disc}(Dm_\pm)}4=-(D-6N)^2,\qquad
 \frac{\operatorname{disc}(D(m_\pm+24))}4=-(D+6N)^2.
 \tag{3}
\]
For a split prime \(q\nmid1080ND(D-6N)(D+6N)\), each has two simple roots. The step \(1080D\) is a unit modulo \(q\), so they are also genuine root choices modulo \(q\) in the top parameter. It is enough to impose \(q\mid m_+\) for one anchor and \(q'\mid m_-\) for a distinct anchor. CRT gives a genuine top progression of modulus \(qq'\) on the line. The weights on these two rows remain \(w_q(A)\) and \(w_{q'}(A)\), the literal positive hit weights with the original Brun factors.

## 2. Counting the local paired contributions

Choose \(T=\kappa H/(\sqrt X X^{2b})\), with a sufficiently small fixed \(\kappa>0\). Take all primitive origins in
\[
 T\le z_0\le2T,\qquad T/4\le w_0\le T/2,\qquad
 (z_0,w_0)\equiv(137,2)\bmod1080 .
\]
Here \(T\asymp X^{1/6-2b}\to\infty\). There are \(\gg T^2\) origins by elementary Möbius inversion in the fixed classes. Only common divisors coprime to 1080 occur. The main product is positive, and the error \(O(T\log T)\) follows from the two interval counts.

For a common real start \(Z\) use the central norm \(y=NA+D-12\). Consider the early slice
\([Z+H/5,Z+H/4]\) or the late slice \([Z+13H/20,Z+7H/10]\) in \(y\). Both lie at scale \(X\). By (2), \(A\asymp X/N\) with the original \(X/10^6\le A\le X/1000\), and the positive \(c\) branch has \(c\asymp T\sqrt X\). The inverse formulas give \(0<u<Q\), since \(w_0/z_0\) lies between \(1/8\) and \(1/2\). On the top line a \(y\)-slice of length \(H/20\) therefore contains a real top-parameter interval of length \(\asymp H/(T\sqrt X)\). For every \(q,q'<2X^b\), choose \(\kappa\) so this length is at least \(2qq'\), uniformly in the origin and start. Each fixed valid CRT choice then contributes \(\gg H/(T\sqrt X\,qq')\) top points. Also \(|m_\pm-y|\ll T\sqrt X=o(H)\) uniformly. Each paired start is in the original bulk \(a_0+H\le Z\); \(Z<m_\pm\le Z+H\) and \(m_\pm+24\le Z+H\) follow with a fixed \(H\)-proportional margin.

For each origin, discard as **choices of anchors for this sub-sum** only primes dividing \(1080ND(D-6N)(D+6N)\). This integer is nonzero for large \(X\) and polynomially bounded in \(X\), hence contains \(O_b(1)\) primes at least \(X^b\). Partition the original split-prime dyad into four fixed consecutive real subintervals of equal length. In each subinterval the reciprocal sum of remaining split primes is \(\asymp 1/L\), uniformly in the origin, by the prime number theorem in the fixed progression modulo 4. In the early slice use the first two subintervals for phases \(73,181\); in the late slice use the last two. For a fixed origin, distinct anchor pairs give distinct original labelled address pairs. For distinct origins no top is repeated: two determinant-6 origins at that top differ by an integral multiple of the primitive \(\rho\), whereas the origin range has diameter \(O(T)=o(\sqrt X)\). These facts also ensure that early and late pairs use distinct tops.

Using \(w_q(A),w_{q'}(A)\gg1/L\), each slice thus gives a paired weight at least
\[
 \gg T^2\frac{H}{T\sqrt X}\frac1{L^2}
       \left(\sum_q\frac1q\right)\left(\sum_{q'}\frac1{q'}\right)
 \gg \frac{HT}{\sqrt X L^4}
 \asymp \frac{H^2}{X^{1+2b}L^4},
\]
where the two reciprocal sums are for their respective anchor subintervals. The paired terms occur with positive coefficients in \(F_{73,+}F_{181,+}\), proving (1). Take one pair in each slice. The same-phase norm separations are between fixed positive fractions of \(H\) bounded away from \(H\), hence \(B<|m_i-m_j|<H-B\) eventually. Both labels and top rows are distinct in each phase by construction. This action embeds the product of the two paired sums into \(S_{73,0}S_{181,0}\): the early-to-late order and the actual rows identify the original four addresses. Repeated norms elsewhere in the pool do not affect these labelled inequalities. The construction supplies actual two-square witnesses on the literal common window.

## 3. What is still needed for simultaneous favorable margins

Use the exact atoms \(I_i(J)=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\). The unselected mean scale on the proved start intervals \(J\) is \(\mu_\alpha\asymp H/L^2\). The sufficient mixed statistic from the two-phase proof is
\[
 U_\alpha(Z)=\min\{1,(D_\alpha(Z)/\mu_\alpha-1/2)_+\},
 \qquad D_\alpha=F_{\alpha,0}+F_{\alpha,1}-3F_{\alpha,3}.
\]
A uniform \(\mathbb E_J U_{73}U_{181}\gg1\) there would give the joint favorable result after the two original pruning bounds. The positive terms above cannot be inserted as a lower bound for this clipped product. First, \(F_{\alpha,3}\) is signed adversely in \(D_\alpha\). Second, even the full same-top mixed positive mass is too small. At one top the opposite-phase partner weight is \(O(W/L)\) by the two-translate and label bounds below. Hence all same-top terms together average \(O(HW/L^3)=o((H/L^2)^2)\).

More precisely, fix \(R\ge0\). For any one pivot \(Q'\) there are \(O(\sqrt X)\) tops, each with at most two physical translates in a critical window. Each norm has \(O_b(1)\) genuine labels and each weight is \(O(W/L)\). So the sum of all actual mixed positive terms with \(|Q-Q'|\le R\), averaged over \(J\), is
\[
 \ll (R+1)\sqrt X\, (W/L)\,\mathbb E_J F_{73,+}
 \ll (R+1)\sqrt X\, H W/L^3.
\]
For \(R=\lfloor X^{1/6}/(WL^2)\rfloor\) this is \(O((H/L^2)^2/L)\). A positive mixed clipped margin would force \(\mathbb E_J[F_{73,+}F_{181,+}]\gg (H/L^2)^2\), since on its support both first positive masses exceed their half-mean scale. Thus even this necessary positive correlation must come predominantly from genuinely separated pivots. In particular the still-unpaid necessary bound is
\[
 \frac1\Delta\sum_{\substack{i\ {\rm in}\ 73,\ j\ {\rm in}\ 181\\r_i,r_j\in\{0,1\},\ |Q_i-Q_j|>R}}
                 w_iw_j\,|I_i(J)\cap I_j(J)|\gg (H/L^2)^2.
\]
That alone would not control the signed residues on the same starts. The sufficient clipped statistic still requires both. The reflected family proves neither a critical Boolean order nor an every-start favorable comparison.

## Offline replay

Run python3 -I -B verify.py. It verifies both determinant signs, the two norm phases and residue \(0\), the genuine anchor roots and an invalid phase control, the exact signed endpoint atoms, and a middle-band term in each phase at a shared real start. It uses the original rational Brun weights from the SHA-256-pinned sibling log-scale fixture. The finite tests validate the identities; the power estimates are proved above.

- [Unselected norm and weight inputs](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md), SHA-256 c3004f8dbccd1a1d42cb25f0f8fb1e2f414e370863a29d5634a6fea5f8bf90ca.
- [Mixed clipped margin criterion and literal atoms](https://github.com/Samsen879/a303656/blob/588059487051de1681e5459f9d5ced544ca127ca/analysis/a303656-gap24-two-phase-start-obstruction/PROOF.md), SHA-256 25bb6858474568471584f598d6506b8f8a912872b0a02cd8906778cefee2f56f.
