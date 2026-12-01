For global parameters in \(\mathbb Q(i)\), the entire affine family \(d\equiv9\pmod{17}\) at the embedding \(i\equiv4\) is excluded, **with no height or denominator bound on \(c\)**. This includes the unique slope that cancels the leading coefficient of \(A+sB\). A separate global resultant identity gives a dyadic obstruction to the previous parameter that passed at 5, 17 and 37. The literal \(C\) and global \(T\) remain **UNKNOWN**.

### The paired branch obstruction at 17

Write \(N=A+sB\), \(D=zB-\bar s A\) and \(h=-zgJ\). The exact paired identity is
\[
\bar A N+B\overline D=J,\qquad \overline D=z\bar B-s\bar A.
\]
This pairs a numerator root at one split embedding with a denominator root at the other. The sextic \(J\) stays irreducible over \(\mathbb Q(i)\), as witnessed by its full-degree irreducible reduction at the split prime above 73. A common root of \(N,\overline D\) would lie on \(J\), impossible since both nonzero supports have degree below six. This does not assert coprimality of \(N,D\).

At the embedding \(i\equiv4\), the residue screen for \(d\equiv9\) leaves only \(c\equiv4,10,11,12\). If \(c\) has negative valuation, its projective reduction is \([0:1:0]\), which the same screen rejects. For \(a=c\bmod17\) equal to \(4,11,12\), the simple denominator root near zero has \(z/17\equiv u=a/(5-a)\). The unit \(-u(2+u)\) in its ordinate is nonsquare.

The remaining case \(a=10\) exhibits the new obstruction. Let \(r\) be the unique root of \(J\) reducing to zero. The literal data give
\[
r\equiv255\pmod{289},\qquad
v_{17}\!\left(\bar A(r)/B(r)\right)=1,\qquad
J'(r)\equiv g(r)\equiv1\pmod{17},
\]
where conjugated coefficients are evaluated at the opposite embedding, and \(B(r)\equiv5\pmod{17}\) at the positive embedding. Both supports have simple roots \(z_N,z_{\overline D}\) reducing to zero. Evaluating the paired identity at \(r\) gives
\[
q=v_{17}(z_N-r)=v_{17}(N(r)),\qquad
v_{17}(z_{\overline D}-r)=q+1 .
\]
Here \(q\ge1\) is finite by coprimality. If \(q=1\), the denominator ordinate has valuation \(1+2=3\). If \(q\ge2\), both roots have valuation 1, and their ordinates have consecutive valuations \(q+1,q+2\). In either case at least one ordinate is nonsquare.

The same proof removes **all three** formerly surviving sectors with \(a=10\), namely \(b=9,11,12\), reducing the previous upper bound at \(+4\) from 24 to **21**. In particular, \(d=-[z^3]A/[z^2]B\) reduces to \(9\), so lowering the numerator to degree two cannot produce a paired solution.

For a strictly local contrast, over \(\mathbb Q_{17}\) one can choose \(d=9\) and \(c=-A(r)/B(r)-9r\), with \(c\equiv163\bmod289\). Then both roots coincide with \(r\), so their ordinates are zero; all other residual factors give nonzero square ordinates. The global obstruction above uses that no global affine support of degree below six can contain this \(J\)-root.

### A resultant test independent of specialization degree

For a support \(F\), put \(\mathcal R_F(P)=\prod_{F(\alpha)=0}P(\alpha)\), using multiplicities. If both supports are coprime to \(h\) and have square ordinates at every root, then
\[
Q=\frac{\mathcal R_{\overline D}(zg)}{\mathcal R_N(zg)}
   \frac{\operatorname{Res}(J,B)}
        {\operatorname{Res}(J,\bar A)}
\quad\text{must be a square in }\mathbb Q(i).
\]
Indeed, \(\mathcal R_N(h)\) and \(\mathcal R_{\overline D}(h)\) are squares by taking norms of the ordinates. At each root \(\beta\) of \(J\), the paired identity gives \(\overline D(\beta)/N(\beta)=-\bar A(\beta)/B(\beta)\). Exchanging resultant arguments now cancels the parameter-dependent \(J\)-factor in square classes. The leading coefficients of \(N,\overline D\) occur to the even power six, and the leading coefficient of \(J\) is itself a square. The same argument works over local fields and through degree drops.

For the earlier parameter
\[
(c,d)=(68877+24750i,\ 75002+33750i),
\]
the rational norm of \(Q\) has dyadic valuation \(-116\) and odd unit \(5\bmod8\). Thus \(Q\) is **nonsquare already over \(\mathbb Q_2(i)\)**. This is a paired ordinate obstruction from scalar resultants, independent of the known veto at 13. A passing resultant test would still leave the individual ordinate and global trace conditions to prove.


### Exact replay

Run `python3 wave246_paired_resultant.py` with SymPy. The replay uses the conjugate-paired support identity directly, independently checks the 17-adic finite tests, and computes the actual corrected resultant and its exact dyadic rational norm.
