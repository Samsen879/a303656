# Sharp Hasse precision and certificate gaps for colliding root clusters

Three colliding roots can hide a second Newton coefficient that changes the first constant certificate. In an original norm-difference example modulo \(3^5\), two rows agree at **all 27 physical roots** of the cubic. One gives a coefficient certificate for \(3^3\), while the other first gives one at \(3^4\). For the latter row, \(3^3\) is still attainable on physical residues, with **minimum multiplier degree nine**.

### A triangular test for a cluster

Let \(Q(U)=\prod_{i=0}^{m-1}(U-a_i)\) over \(R=\mathbb Z/p^k\mathbb Z\), allowing repetitions. Use the monic Newton basis \(N_0=1\), \(N_i=\prod_{j<i}(U-a_j)\). Put \(\delta_i=a_i-a_0\). The identity
\[
(U-a_0)N_i=\delta_iN_i+N_{i+1},\qquad N_m=0\bmod Q,
\]
gives a triangular coefficient test without dividing by any root difference.

Write \(H(a_0+V)=\sum_n H_nV^n\) in Hasse coefficients. The coefficient in row \(i\), column \(j\) of multiplication by \(H\bmod Q\) is zero for \(i<j\), and otherwise is
\[
M_{ij}=\sum_{n\ge i-j} H_n\,
h_{n-i+j}(\delta_j,\ldots,\delta_i),
\]
where \(h_s\) is the complete homogeneous polynomial of degree \(s\). This follows by counting the \(i-j\) advances and the remaining stays when applying the displayed basis identity \(n\) times. Thus \(AQ+BH=c\) holds coefficientwise exactly when the \(m\) triangular equations \(Mb=(c,0,\ldots,0)^{\mathsf T}\) are solvable. Recover \(B=\sum_j b_jN_j\) and divide \(c-BH\) by \(Q\).

If the cluster is contained in \(a_0+p^vR\), the summand involving \(H_n\) only needs that jet modulo \(p^{\max(0,k-v(n-i+j))}\). In particular, the highest Hasse order needed is
\[
m-1+\left\lfloor\frac{k-1}{v}\right\rfloor.
\]
This bound is sharp for reconstructing the multiplication coefficients in general. With \(m-1\) roots at \(a_0\) and the last at \(a_0+p^v\), the bottom-left entry contains \(p^{vs}H_{m-1+s}\) for each surviving \(s\).

There is a separate loss in recovering the Newton coefficients from values. Even with all earlier coefficients known exactly, evaluation at \(a_i\) determines the \(i\)-th coefficient only modulo \(p^{\max(0,k-\sigma_i)}\), where \(\sigma_i=\sum_{j<i}v_p(a_i-a_j)\). The example below makes that loss affect ideal membership.

### Three-root control

Work modulo \(243\), and set
\[
N=U(U-9),\qquad Q=N(U-18),\qquad H_0=27,\qquad H_1=27+9N.
\]
The roots of \(Q\) on actual residues are exactly the multiples of \(9\), so \(H_0=H_1=27\) at all 27 of them. Their first two Newton coefficients coincide. Their third coefficients are \(0\) and \(9\).

In the basis \(1,U,N\), the coefficient test for \(H_1\) is
\[
27b_0=c,\qquad 27b_1=0,\qquad 9b_0+162b_1+27b_2=0\pmod{243}.
\]
For \(c=27\), the first two equations force \(b_0\equiv1\) and \(b_1\equiv0\pmod9\), contradicting the third equation modulo \(27\). The first attainable nonzero constant is \(81\), with the explicit certificate
\[
9(U+9)Q+(3-N)H_1\equiv81\pmod{243}.
\]
The first attainable constant for \(H_0\) is \(27\).

For the **physical-residue** certificate for \(27\), take \(B=1\) and the coefficients of \(A\), in ascending order,
\[
(36,2,-81,55,-108,-69,-9,1,0,2).
\]
To rule out degree eight, use the weights
\[
(8,64,143,242,141,174,8,120,6,0,242,1)
\]
at \(U=0,\ldots,11\). They annihilate the evaluations of \(U^jQ\) and \(U^jH_1\) modulo \(243\) for every \(0\le j\le8\). Their pairing with the constant \(27\) is \(162\), so no multipliers of degree at most eight work. Nor can \(H_1\) alone certify \(27\) on physical residues. At \(U=3z\), its multiplier would have to equal \(1-3z^2\bmod9\), whereas any integral polynomial evaluated at \(3z\) is affine in \(z\bmod9\). Thus the physical certificate at \(27\) requires both rows.

For an original norm-difference realization, write \(D(x,y)=(x+y)^2-(x-y)^2\), fix \(x_0\equiv1,\ X\equiv0\pmod3\), and impose the gauge \(x_0=1\). Take the original rows
\[
D\bigl(X(X-27x_0),X-54x_0\bigr),\qquad
D\bigl(3x_0,243x_0+9iX(X-27x_0)\bigr),\quad i=0,1.
\]
At \(X=3U\) they are \(4\cdot3^3 Q\) and \(4\cdot3^3 H_i\). I checked that both original systems have \(81,0,0\) roots in the fixed parent modulo \(3^6,3^7,3^8\), respectively.


Run `python3 -B verify.py` for the original norm-difference systems, the exact degree-nine physical certificate and the degree-eight dual, plus the independent weighted Newton multiplication check over triple and quadruple clusters, including a triple root. The precision bound concerns recovery of the multiplication coefficients, not a claim that high Hasse terms always change the constant ideal for every row.
