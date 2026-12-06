# Anchor-conditioned representation directions in the sharp gap-24 overlap

Keep either original phase \(\alpha=73,181\bmod216\) separately, \(m=3\bmod5\), the genuine primitive top \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), and the bottom determinant \(Qw-uz=6\). Put
\[
 r=(Q-w,u+z),\qquad s=(Q+w,u-z),\qquad |r|^2=m,\quad |s|^2=m+24.
\]
Their ordered signed coordinates recover \(Q,u,z,w\) by sums and differences. The inverse can be used for an upper bound even when it produces a row outside the canonical chart. Use the actual anchor \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), split with \(q\mid m(m+24)\), and the complete native Brun weight \(w_q(A)\). Denote \(L=1+\log X,\ H=CX^{2/3}\), and keep the real start interval \(J=[U,V]\subset[X/3,X]\) of length \(\Delta\ge(\log\log X)X^{17/20}\). A physical label of weight \(w_i\) has the exact support
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),\qquad
 a_{0,i}=A_i+36/A_i-12 .
\]
We sum ordered label pairs of the one-bottom complement. Every anchor label is kept, even if a physical address has several true anchors. Write \(\mu=\mathbb E_J F_3\asymp H/L^2\) for the full native first mean. The inherited estimates also give \(0<w_q(A)\ll(1+\log L)/L\) and \(\sum_{q}q^{-1}\ll L^{-1}\). [Native first mean and weights](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md) · [Historical sharp complement](https://github.com/Samsen879/a303656/blob/2a47a78af00bc152f243f45d0ef96e8571416bef/analysis/gap24-native-physical-covariance-complement/PROOF.md)

**Result.** Select a partner's actual represented vector \(r'\) or \(s'\). The choice and the angular intervals may depend on the first label, the partner anchor \(q'\), and its actual hit branch \(q'\mid m'\) or \(q'\mid m'+24\). For each such choice allow a union of at most \(M\) intervals of total angular length \(\sigma\). For any subset \(\mathcal E\) obeying this condition, its physical triangular overlap satisfies, for any fixed \(t>1\),
\[
 \mathcal P_{\mathcal E}
 :=\frac1\Delta\sum_{(i,j)\in\mathcal E}w_iw_j |I_i\cap I_j|
 \ \ll_t\ \mu^2(1+\log L)L^{(2^{t-1}-1)/t}
      \bigl(\sigma+M X^{b-1/2}\bigr)^{1-1/t}.
 \tag{1}
\]
For \(M\) bounded by any fixed power of \(L\) and \(\sigma\le L^{-a}\) with fixed \(a>\log 2\), this is \(o(\mu^2)\) by choosing \(t\) sufficiently close to one. In particular \(t=3/2,\ \sigma=L^{-1}\) gives \(O(\mu^2(1+\log L)L^{-1/18})\). The directions here are those of the signed physical two-square vectors, so this also covers genuine pairs with separated top angles and macroscopic top-norm offsets. The bounds include any of the historical pair masks as further restrictions.

## 1. The rectangular gate in both physical coordinates

Fix a first label, an anchor \(q\) on the second label, the second label's actual hit branch, and a real start \(Z\). Use the literal partner condition \(Z<m\le Z+H\); any other physical cut only restricts this. If the selected leg is \(v=r\) its squared norm window starts at \(Z\), and for \(v=s\) it starts at \(Z+24\). Write \(e\in\{0,24\}\) for the offset of this leg and \(d\in\{0,24\}\) for the hit branch \(q\mid m+d\). Thus the selected vector has the true congruence
\[
             |v|^2=e-d\bmod q .
 \tag{2}
\]
Since \(q\) is split, choose \(\omega^2=-1\bmod q\). The invertible linear map \((v_1,v_2)\mapsto(v_1+\omega v_2,v_1-\omega v_2)\) makes (2) a product condition. There are exactly \(2q-1\) permitted classes in \((\mathbb Z/q)^2\) if \(e=d\), and \(q-1\) otherwise. In particular the branch with zero squared norm includes the zero vector and has a different local cardinality from the branch with nonzero squared norm.

In the real plane, the \(M\) annular sectors have total area \(O(H\sigma)\) and boundary length \(O(\sqrt X\sigma+M H/\sqrt X)\). Tiling by half-open \(q\)-squares, the total number of intersected squares is
\[
 O\!\left(H\sigma/q^2+\sqrt X\sigma/q+M H/(q\sqrt X)+M\right).
\]
To see the boundary assertion, partition each radial segment and circular edge into arcs of length at most \(q\). Each piece has diameter at most \(q\) and meets a bounded number of squares, even when an endpoint sits on a square boundary. Squares contained in the sectors are bounded by area. Multiply the square count by the exact upper bound \(2q-1\) on the number of residue classes accepted per square. The number \(N_q\) of admissible selected vectors is bounded by
\[
 N_q \ll H\sigma/q+\sqrt X\sigma+M(H/\sqrt X+q)
       \ll (H/q)(\sigma+M X^{b-1/2}).
 \tag{3}
\]
The last step uses \(q\ll X^b,\ b<1/6\). This is a two-coordinate count in the original signed representation lattice. Closed boundary squares give an upper bound for every literal real start.

## 2. The mate multiplicity and the divided anchor

Let \(R(k)\) be the number of ordered signed integer representations of \(k\) as a sum of two squares, and \(f(k)=R(k)/4\) for \(k>0\). At split primes \(f(\ell^h)=h+1\), at inert primes \(f(\ell^h)={\bf1}_{2\mid h}\), and at \(2\) it is one. Thus \(f\ge0\) is multiplicative and \(f(qn)\le2f(n)\) for a split \(q\). Each chosen vector allows at most \(R(k_{\rm mate})\) physical partners at this anchor. For the \(t\)-power sum of those mate bounds over the selected vectors, dropping the sectors and retaining \(q\mid m+d\) gives the following estimates, for either leg:
\[
 \sum_{\substack{Z<m\le Z+H\\q\mid m+d}}
      R(m)R(m+24)^t\ \ll_t\ (H/q)L^{2^{t-1}-1},
 \qquad
 \sum_{\substack{Z<m\le Z+H\\q\mid m+d}}
      R(m)^tR(m+24)\ \ll_t\ (H/q)L^{2^{t-1}-1}.
 \tag{4}
\]
Here is the uniform sieve input and its logarithmic exponent.

Write \(m+d=qn\). Divide out the split prime in just the norm it divides, using \(f(qn)\le2f(n)\). The two primitive forms become \(n,qn\pm24\), with coefficient height \(O(q)\), resultant of magnitude \(24\), and discriminant of their product \(24^2\). They are distinct primitive linears and have no fixed prime divisor of the product: at \(2,3\) the roots coincide, at \(q\) the second form has no root, and elsewhere at most two roots occur. The original real cut becomes one real interval with starting scale \(x\asymp X/q\) and length \(y=H/q\). These meet \(x\gg \|n(qn\pm24)\|^{1/2}\) and \(x^{1/2}\ll y\le x\) uniformly at the stated \(b\); in fact the first two comparisons have a power margin. Use Henriot's corrected upper-bound Theorem 5 with \(\alpha=\delta=1/2\). The multiplicative tuple weight has factors \(f\) and \(f^t\) in one of the two orders. It belongs to the required class since \(f\le\tau\), \(\tau(p^k)\le 2^k\), and fixed powers of \(\tau\) are \(O_\epsilon(n^\epsilon)\). One may take the theorem's growth exponent \(1/1000< (1/2)/(50\cdot2(2+2))\). Both norms are positive throughout. [Original theorem and weight class](https://arxiv.org/pdf/1102.1643) · [Corrected Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nair-tenenbaum-uniform-with-respect-to-the-discriminant-erratum.pdf)

Extend the nonnegative divisor sum in the corrected bound to its Euler product. At a prime \(\ell\notin\{2,3,q\}\), the two roots are distinct and at most one local exponent can be positive. The corrected local condition implies the necessary divisibility of the appropriate form by \(\ell^h\), of density at most \(\ell^{-h}\). Thus multiplication by the two-root sieve factor gives the upper Euler factor
\[
 (1-2/\ell)\left(1+\frac{f(\ell)+f(\ell)^t}{\ell}
                      +O_t(\ell^{-2})\right).
\]
Its first-order coefficient is \(2^t\) at split primes and \(-2\) at inert primes. Mertens' sums in the two classes give the exponent \((2^t-2)/2=2^{t-1}-1\). At \(2,3,q\), a valuation vector of maximum \(h\) has density at most \(\ell^{-h}\): each form is primitive and a root lies in at most one class modulo \(\ell^h\). Summing \((h+1)^{t+1}\) against that density over the \(2h+1\) vectors of maximum \(h\) bounds the local factor by \(1+O_t(1/\ell)\). These factors are uniformly bounded, including the leading-coefficient prime \(q\) in the erratum. This proves (4) with the original anchor and no additional loss from its branch. The fixed-resultant gap-24 input is the case of first powers. [Native divided-form precedent](https://github.com/Samsen879/a303656/blob/c700edb53518c0878a865a13f8664a6e3f2a58a5/analysis/gap24_log_smoothing_one_prime_survivor/PROOF.md)

Apply Hölder to \(R(k_{\rm mate})\) on the selected vectors using (3) and (4). Per true \(q\)-branch the number of determinant partners is at most
\[
 O_t\!\left(\frac Hq L^{(2^{t-1}-1)/t}
       \bigl(\sigma+M X^{b-1/2}\bigr)^{1-1/t}\right).
\]
The actual chart, phase, canonical constraints and all pair masks can only reduce this upper count. The two anchor branches are disjoint since \(q\nmid24\); summing over anchors keeps their actual multiplicities. Restore the exact positive weights by their upper bound and use \(\sum_q1/q\ll1/L\). The resulting pointwise upper bound on the sum of partner weights is the right hand side of (1) divided by \(\mu\), uniformly in \(Z\) and the first label. Integrate against the first label at its **actual** \(I_i\):
\[
 \mathcal P_{\mathcal E}=\sum_i\frac{w_i}{\Delta}
       \int_{I_i}\ \sum_{j:(i,j)\in\mathcal E} w_j{\bf1}_{I_j}(Z)\,dZ .
\]
The first masses sum to at most \(\mu\). This proves (1) directly for the sharp overlap. Both original time atoms and any bulk clipping are retained in this identity. All enlargements earlier are positive estimates for the partner count.

The logarithmic width in this argument comes from \((2^{t-1}-1)/(t-1)\), whose infimum for \(t>1\) is \(\log 2\). That is a limitation of this particular moment-and-area bound. A cover of the full angle range has constant total angular width and still incurs the full logarithmic loss in (1).

## 3. Native one-bottom pairs inside the new sector

For parameters \((c,d,t_0)\) with \(\gcd(t_0,d)=\gcd(d,1080)=1\) and \(d>2\), take
\[
 Q=cu+d,\qquad w=(t_0u+6)/d,\qquad z=(t_0Q+6c)/d.
\]
Impose \(u\equiv656\bmod1080\) and \(t_0u\equiv-6\bmod d\). Then these coordinates are integral, \(Qw-uz=6\), and the top is primitive since \(\gcd(Q,u)\mid\gcd(d,6)=1\). At the selected bottom \(r=(Q-w,u+z)\) has leading direction \((cd-t_0,d+ct_0)\) as \(u\) increases. The fixture uses the following exact parameter triples, in source and partner order:
\[
\begin{array}{c|rrr|rrr}
 \alpha&c&d&t_0&c'&d'&t_0'\\\hline
 73&810&659&176312&1417178970&772153139&308477074952\\
 181&810&659&64282&708589890&507069299&56234669602
\end{array}
\]
For each row phase, both triples give the original top residue and identical selected bottom residues modulo 1080. The fixture checks the actual resulting norm phase and residue 3. To see the direction identity, put \(a=cd-t_0,\,b_0=d+ct_0\) for the first triple. The second obeys
\[
 c'=c+1080(c^2+1)k,\qquad d'=d+1080ka,\qquad t_0'=t_0+1080kb_0,
\]
with \(k=2\) or \(1\) respectively. Hence \(d'=(c'a+b_0)/(c^2+1)\) and \(t_0'=(c'b_0-a)/(c^2+1)\). Its leading direction is a positive multiple of \((a,b_0)\). The two actual \(r\)-angles therefore differ by \(O(X^{-1/2})\), which is inside \(L^{-1}\). The companion directions differ by a fixed nonzero angle: in the limit the selected vector direction is \(\arctan(1/c)+\arctan(t_0/d)\), and its mate direction is \(\arctan(1/c)-\arctan(t_0/d)\), with angle representatives taken modulo \(2\pi\). Since the selected directions agree and the top angles differ, the mate directions differ. This provides a check against replacing the selected leg by its mate.

At \(m\sim X/2\), \(A\sim X/(2(1+(t_0/d)^2))\) strictly lies in the high-top interval for each row. The selected projection is \(t_0/d+O(X^{-1/2})\); the opposite sign could occur in \(J+[0,H]\) only if an integer were within \(O(\Delta/X+X^{-1/2})\) of \(2t_0/d\). Since \(d>2\) and \(\gcd(d,t_0)=1\), this is impossible for the replayed \(J\) of length \(X^{7/8}\), or uniformly for any comparable growing construction of that length. On the same sign the shift spacing also excludes any second candidate. The top angles \(\arctan(u/Q)\) differ by a fixed nonzero amount. The limiting top norms differ by a nonzero constant times \(X\) because \(t_0'/d'>t_0/d\), and the limiting pivots differ by a nonzero constant times \(\sqrt X\), as seen from \(Q/\sqrt X\to c/\sqrt{2(1+c^2)(1+(t_0/d)^2)}\) and the listed triples. Thus these pairs are outside the earlier near-top-angle, near-radius and nearby-pivot removals even though their selected representation angles agree asymptotically.

Along either ray the two norm polynomials in \(u\) are sums of squares of affine functions with nonzero cross determinant. The listed parameters verify this for both signs. Hence for every sufficiently large split anchor the desired polynomial in either branch has roots modulo that anchor, away from finitely many primes dividing denominators, leading coefficients or cross determinants. The congruences give an allowed progression in \(u\) of fixed constant times \(q\). The two norms can therefore be placed near \(X/2\) and \(m+H/3\) with error \(O(q\sqrt X)=o(H)\). This yields actual intersecting one-bottom supports with distinct anchors for each phase and each choice of anchor branch, at all sufficiently large \(X\). The finite controls use \(q=29\) and \(q'=41\), and explicitly distinguish the zero and nonzero classes in (2).

## Scope and replay

The local source pins are as follows.

- Native first mean and weights. bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a
- Fixed-resultant divided anchor. 093b7deca1f5aecf6cbcfa79f58f2fe5c07d54c4234c6dd3c29fc173d898d7c1
- Historical physical-row complement. cd9b412dbe2b4069fa67c5a1ab2727f22db6e3d9ab01eaebdcb747bd1d89c755
- Macroscopic overlap obstruction. c01513d283c92778e88e8229b0fb28d9143643635a4ea55d6782a9e2d55e7a7d

The paid contribution is the sharp triangular overlap of the stated angular family. The angular complement still needs a sharp-overlap estimate at \((215/112)\mu^2\) for short \(J\), with the historical partition available for longer intervals. The new every-start estimate concerns only the conditional positive partner count. The residue-zero implication remains start-averaged. [Previous angular and absolute-budget boundary](https://github.com/Samsen879/a303656/blob/aaac3249ae5f394900181f35cc8973f78ef464f0/analysis/gap24-macroscopic-absolute-barrier/PROOF.md)

The standard-library replay below checks the actual affine rays, both phases, both hit assignments, both choices of observed leg in the finite field, the one-bottom condition before gates, both physical time atoms, and a nonzero exact weighted overlap. The replay checks the finite identities. The upper estimates use the analytic inputs.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
