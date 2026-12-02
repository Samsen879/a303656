**One rectangular resultant cover now serves both literal full-top blocks.** It replaces the \(O(N)\) individual Fricke rows with \(O(N^{2/3})\) sources, where \(N=9d\). The resultant calculation avoids enumerating the pairs inside each rectangle. I also verified a 25-word rectangle that excludes the same family of addresses from both blocks, in every original ninth phase and at every lift depth. The whole-stock ranks remain unknown.

### Shared cover and its limit

Use the fixed units \(H=-\lambda^{576}\), \(X=\alpha^{25}\), and \(Y=\beta^{11}\). In the \(m=25\) block, \(X\) is the original folded unit. In \(m=5\), it is the fifth power of the original folded unit and still has order \(N\), since \(\gcd(5,N)=1\). The cover uses this shared unit. The rank read uses the original \(x=\alpha^m\), the assigned trace, and the original \(O\)-cube orientation.

Put \(w=(3024,200,88)\), \(J=\lceil(N\prod w_i)^{1/3}\rceil\), and \(b_i=\lfloor J/w_i\rfloor\). The positive exponent box has more than \(N\) points. At each actual full-top prime, two products coincide, giving a nonzero signed relation with exponents bounded by \(b_i\). Torsion uniqueness lifts the relation through the full cap.

Fix the first exponent \(i\) and group the other two into intervals \(I,K\) of length at most \(\ell=\lceil N^{1/6}\rceil\), isolating zero to omit the all-zero row. A single source is the absolute field norm of
\[
\operatorname{Res}_Z\!\left(
\prod_{j\in I}(Z-H^iX^j),\
\prod_{k\in K}(Z-Y^{-k})
\right).
\]
Its factors differ from the signed word differences by units. Thus every actual prime-power cap of either block divides some source to its full depth. Product trees and monic remainder trees compute the resultant using only ring operations. With Karatsuba multiplication, generation takes \(\widetilde O(N^{0.93083})\) fixed-ring operations. Each source is clipped separately for \(m=5\) and \(m=25\) before accumulating the original projected ranks. In particular, the auxiliary cube of \(X\) in the \(m=5\) block is never used to assign a ninth phase.

The literal bounds are fewer than \(2^{509}\) sources and fewer than \(2^{520}\) bits per source. There is also a lower bound for this batching method on the **fixed** H91 units. For \(i\ge\lceil b_0/2\rceil\), \(|j|\le b_1/16\), and \(|k|\le b_2/16\), the physical power dominates the two spectral powers. The absolute norm of each word difference exceeds \(2^J\). There are \(\Theta(N)\) such rows, so materializing their products costs \(\Omega(NJ)\) bits in total. One batch alone exceeds \(\ell^2J\) bits. The reduction saves ring operations and rank queries, but the complete literal computation is still infeasible.

### Certified restriction on actual full-top addresses

For \(i=1\) and \(-2\le j,k\le2\), the exact resultant norm has **604,447 bits** and is coprime to the frozen \(V=D_{15gd}(38)-1\). Therefore every actual full-top address \(x=H^a,\ y=H^b\) satisfies
\[
1+(25/m)j\,a+k\,b\not\equiv0\pmod N
\qquad(-2\le j,k\le2).
\]
This holds in both literal blocks, with the assigned trace and all three original ninth phases. It excludes these relations modulo \(N\); it does not give the rank at an individual stock prime. The progression interval was left unchanged.

Cold replay: `python3 -B verify_control.py`. It certifies the bounded 25-word example without needing the infeasibly large exhaustive stream.
