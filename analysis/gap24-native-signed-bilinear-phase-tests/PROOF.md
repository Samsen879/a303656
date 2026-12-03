# Signed bilinear private-phase estimates on the native gap-24 cut

Retain either original phase \(73,181\bmod216\) separately, \(m=3\bmod5\), the primitive high top \(a=(Q,u)\equiv(659,656)\bmod1080\), \(A=|a|^2\in[X/10^6,X/1000]\), \(0<u<Q\), and determinant \(Qw-uz=6\). The represented legs are \(v_0=a+(-w,z)\) and \(v_{24}=a-(-w,z)\). They have squared norms \(m,m+24\). Keep each split hit anchor \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), as a separate label, and let \(\delta\in\{0,24\}\) name its actual hit branch. The two anchors \(q,q'\) in a pair are distinct and private, so each misses both norms of the other row. For the two actual marked vectors \(v,v'\), assume \(v\ne0\bmod q,\ v'\ne0\bmod q'\). Then \(d_q=\det(v,v')\bmod q\) and \(d_{q'}=\det(v,v')\bmod q'\) are nonzero. The earlier degenerate-vector removal is \(o(\mu^2)\) at the stated scale. [Private phases and degenerate-vector bound](https://github.com/Samsen879/a303656/blob/53ca9da64bcec9bb263952403434f74821ebdacf/analysis/gap24-private-anchor-phase-packets/PROOF.md)

Put \(H=CX^{2/3}\), \(L=1+\log X\), and let \(J\subset[X/3,X]\) be a real interval of length \(\Delta\ge(\log\log X)X^{17/20}\). A physical label of weight \(w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\) contributes on
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),\qquad
 a_{0,i}=A_i+36/A_i-12 .
\]
Both time atoms and the full optional Brun polynomial are retained. Use the pinned \(0<w_i\ll(1+\log L)/L\) and \(\mu=\mathbb E_J F_3\asymp H/L^2\). The high-top bulk cut is automatic here for large \(X\), and the proof also allows it as an individual row mask. [Native first mass](https://github.com/Samsen879/a303656/blob/bce5f7c549e553c146767cf6ebda51559988a974/analysis/gap24_native_f3_joint_anchor_variance/PROOF.md)

**Results.** For every ordered pair of anchors and allocated branches, fix two tests \(\phi:\mathbb F_q^\times\to\mathbb C\), \(\psi:\mathbb F_{q'}^\times\to\mathbb C\). They are shared across all rows, translated cells and starts for those labels. Center them with respect to the complete uniform nonzero phases, and extend the centered tests by zero at zero. Write \(D_0\) for the largest product of their normalized additive Fourier \(\ell^1\) norms over the label choices. Then the signed sharp overlap over the private pairs satisfies
\[
 \left|\frac1\Delta\sum_{i,j}w_i w_j
             \phi(d_{q_i})\psi(d_{q_j})|I_i\cap I_j|\right|
 \ll \mu^2 D_0\, X^{-b}L(1+\log L)^2 .
 \tag{1}
\]
If only one test is centered and the other is identically one on nonzero phases, the corresponding estimate is \(O(\mu^2 D_1 X^{-b/2}L(1+\log L)^2)\), where \(D_1\) bounds the centered factor's Fourier norm. Both estimates in fact bound the bilinear expression at any two real starts \(Z,Z'\in J\) uniformly. Masks depending separately on each physical row once the two anchors and branches are fixed are allowed. Coupled pair masks can be removed from the sharp average if they have already been paid in absolute sharp mass. The proof uses a signed finite-field operator and keeps the actual integer rows throughout.

## 1. Residue collision energy at a real start

Fix \(q,q',\delta,\delta'\) and put \(M=qq'\). At \(Z\) form an array \(a(x)\), \(x\in(\mathbb Z/M)^2\), of total original source weights with actual marked vector \(v\equiv x\bmod M\) in the physical window. The source branch is \(q\mid m+\delta\), and impose privacy against \(q'\), the nonzero-vector condition and any separate source masks. At \(Z'\) build the analogous \(a'(y)\) for the partner branch. No weight is altered in forming the arrays. They already encode that \(x\) is isotropic nonzero at \(q\) and nonisotropic at \(q'\), while \(y\) has the opposite status. Thus both determinant phases are nonzero.

For fixed residue \(x\), the number of *distinct* possible marked vectors \(v\) is
\[
 O\!\left(\frac H{M^2}+\frac{\sqrt X}{M}+1\right)
          =O(H/M^2).
 \tag{2}
\]
Their literal annulus is \(Z+\delta<|v|^2\le Z+H+\delta\). For (2), surround the lattice points of the residue class by disjoint squares of side \(M\); the annular expansion has area \(O(H+M\sqrt X+M^2)\). The short width dominates the two boundary terms since \(M\ll X^{2b}\) and \(2b<1/6\). This upper count permits points on the covering squares' boundaries, without changing either physical atom in the array.

For each such \(v\) there are at most \(r_2(m+24-\delta)\) mates: the two represented legs recover the original top and bottom by their half sum and difference. The true labelled mixed second mate bound on the very same interval is
\[
 \sum_{\substack{Z<m\le Z+H\\q\mid m+\delta}}
              r_2(m+\delta)\,r_2(m+24-\delta)^2
       \ll \frac Hq L .
 \tag{3}
\]
Use formula (4) of the pinned anchor-conditioned mate estimate at exponent two. Its proof divides the actual hit by \(q\) and uses \(n,qn\pm24\), of fixed resultant 24, and the two weights \(f,f^2\) with \(f=r_2/4\). It applies uniformly at the critical real width \(H\) and either branch. Positive masks can be dropped for this upper moment. [Pinned divided mate bound](https://github.com/Samsen879/a303656/blob/d497ab8e0a09f5b91965da6100daaa0be7fc8aae/analysis/gap24-anchor-represented-angular-bands/PROOF.md#2-the-mate-multiplicity-and-the-divided-anchor)

Apply Cauchy–Schwarz in each residue across the distinct vectors of (2); for a fixed vector bound its sum of original weights by \(O((1+\log L)r_2({\rm mate})/L)\). Then sum the squared residue masses and use (3). The result is
\[
 \|a\|_{\ell^2((\mathbb Z/M)^2)}
       \ll \frac{H(1+\log L)}{M\sqrt{qL}},\qquad
 \|a'\|_{\ell^2((\mathbb Z/M)^2)}
       \ll \frac{H(1+\log L)}{M\sqrt{q'L}} .
 \tag{4}
\]
The calculation uses only this collision energy of the native residue array.

## 2. Exact signed operator and summation

For a prime \(p\) and \(h\not\equiv0\bmod p\), define the \(p^2\)-by-\(p^2\) matrix
\[
 K_{p,h}(u,v)=e_p(h\det(u,v)),\qquad e_p(t)=\exp(2\pi i t/p).
\]
Orthogonality is exact: the inner product of two rows is the complete sum of a nontrivial linear form of \(v\) unless the two row vectors agree. Thus \(K_{p,h}K_{p,h}^*=p^2 I\) and its unnormalized Euclidean operator norm is \(p\). For a centered test \(f\) extended by zero at zero, its normalized Fourier coefficient at zero vanishes. Therefore
\[
 \big\|\big(f(\det(u,v))\big)_{u,v}\big\|_{\rm op}
 \le p\,\mathcal A_p(f),
 \qquad
 \mathcal A_p(f)=\sum_{h\in\mathbb F_p}|\widehat f(h)|,
 \qquad
 \widehat f(h)=p^{-1}\sum_x f(x)e_p(-hx).
 \tag{5}
\]
All norms stay valid on submatrices. At a prime on which the test is one, use the native support: one side is nonzero isotropic with at most \(2(p-1)\) vectors, and the other is nonisotropic with \((p-1)^2\) vectors. The resulting all-ones matrix has norm at most \(\sqrt{2}(p-1)^{3/2}\).

CRT identifies the two-prime product kernel with the tensor of these matrices on the respective state supports. The operator norm of the tensor is at most the product. Thus for both tests centered it is \(M\mathcal A_q(\phi)\mathcal A_{q'}(\psi)\), and with just \(q\) centered it is \(O(q q'^{3/2}\mathcal A_q(\phi))\). The contribution for each anchor pair and branch is exactly the bilinear form against the arrays in (4), since the phases depend only on those two marked vectors modulo the anchors. The arrays can have any original Brun cross-dependencies among their addresses.

For both sides centered this bounds the fixed-label, two-start contribution by
\[
 \ll\mathcal A_q(\phi)\mathcal A_{q'}(\psi)
       \frac{H^2(1+\log L)^2}{Lq^{3/2}q'^{3/2}} .
\]
With just \(q\) centered it is \(O(\mathcal A_q(\phi)H^2(1+\log L)^2/(Lq^{3/2}q'))\). Sum the actual anchors using \(\sum_q q^{-1}\ll L^{-1}\), \(\sum_q q^{-3/2}\ll X^{-b/2}L^{-1}\), and the finite branch choices. This gives the pointwise two-start bounds. For the sharp overlap take \(Z'=Z\) and integrate \(dZ/\Delta\) over the original \(J\). The identity
\[
 \frac1\Delta\int_J{\bf1}_{I_i}(Z){\bf1}_{I_j}(Z)\,dZ
    =\frac{|I_i\cap I_j|}{\Delta}
\]
gives (1), with the actual weights and atoms. The same two-start estimate bounds the independent-start product term by integrating \(Z,Z'\) separately. This also bounds the corresponding centered real-start covariance with the same order of error. Subtracting a coupled pair class already paid by \(o(\mu^2)\) positive sharp mass adds at most its mass times the supremum norm of the fixed test. It need not preserve the sharper power rate in (1).

For example, take a common arc of residues at each prime and subtract its fraction among the \(p-1\) nonzero residues. Its additive Fourier norm is \(O(\log p)\) by the geometric progression bound, with the deleted zero residue and the constant contributing \(O(1)\). Thus two fixed arcs of positive relative size have the joint uniform phase-rectangle main term, up to \(O(\mu^2 X^{-b/2}L^3(1+\log L)^2)\), after summing the private pairs. More precisely, for each anchor and branch type the main term is its actual positive overlap times the product of the two arc fractions. Expanding the product of indicators gives two single-centered terms and one double-centered term, to which the bounds above apply. This handles dense fixed tests shared across cells, beyond counting a sparse phase packet. Also, a nonzero additive character centered on \(\mathbb F_p^\times\) and extended by zero has Fourier norm at most two, so (1) has \(D_0=O(1)\) for two such phases or their real parts.

## 3. A limitation of the norm argument

The Fourier restriction in these estimates matters. For a nontrivial multiplicative character \(\chi\) on \(\mathbb F_p^\times\), take the same test \(\chi(d)\) on every row. On one isotropic source branch write its free split coordinate as \(a\ne0\), and write the two split coordinates of the nonisotropic target as \(x,y\ne0\). Then \(d=\gamma a y\) for a fixed nonzero \(\gamma\). The matrix \(\chi(\gamma a y)=\chi(\gamma)\chi(a)\chi(y)\) is rank one, with operator norm \((p-1)^{3/2}\), attained by vectors proportional to its two character factors with the irrelevant coordinate constant. This is centered on the nonzero phases, even though the operator can be as large as the constant-kernel bound. It prevents a general power saving from collision energy (4) and the finite operator norm alone. The attaining vectors are formal residue data. A native character lower bound would require information on the actual arrays.

The unsigned phase-rectangle main term in Section 2 still involves the genuine positive overlap. Neither its upper bound at the required \((215/112)\mu^2\) scale nor signed estimates for arbitrary multiplicative-frequency tests follow here. The result uses the exact physical arrays rather than a replacement by cell-wise CRT expectations. [Previous geometric boundary and absolute completion obstruction](https://github.com/Samsen879/a303656/blob/10a7f7dd08ac0883e40e1e3a87c7534eec29c2c2/analysis/gap24-real-boundary-crt-support-barrier/PROOF.md)

## Offline replay

The standard-library replay exercises both original phases with private \(41,29\) anchors and fixed half-residue tests. It gives two native partners in translated physical cells with opposite signs from the same tests, verifies the literal endpoint atoms and exact signed overlap integral, and checks prime and CRT orthogonality by residue histograms. The local character diagnostic verifies the phase factorization on a full private split line.

Local source pins.

- Partial CRT cells. c241694e82546345bc7da689a006544f6c7b2e2c38d08e958cdeddbd9dfc8f39
- Private-anchor phases. 9d4d713ed7f6c5ff7fd349486b1345096dbbe5b7c12377cfe7792179efa22faa
- Anchor-conditioned mate bound. 97b2ec4ea553d62db77edd9367257a4f366f06c7b0257f290b76ed99c3c684d0

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
