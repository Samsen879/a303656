# Fixed unequal-shift norm correlation modulo 4 and modulo 60

Let \(r(k)\) count integer pairs \(0\le x\le y\) with \(x^2+y^2=k\), including \(r(0)=1\), and let \(r(k)=0\) for \(k<0\). Take the two ordered original exponent labels \((c,d)\) and \((c',d')\) of unequal numerical shifts, and write \(s<t\) for their two numerical shifts in increasing order. An original shift is \(3^c+5^d\), so \(h=t-s\) is even. Put \(v=v_2(h)\), \(h_0=h/2^v\), and \(\sigma_{-1}(h_0)=\sum_{a\mid h_0}1/a\). Sorting the numbers in the formula leaves the two ordered label pairs separate. [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

For a represented residue \(j\), use the offset \(r_4=(j-t)\bmod4\). The coefficients per unit available length and per \(\sigma_{-1}(h_0)\) are

| Gap valuation | \(r_4=0\) | \(r_4=1\) | \(r_4=2\) | \(r_4=3\) |
|---|---:|---:|---:|---:|
| \(v=1\) | \(1/32\) | \(0\) | \(1/32\) | \(0\) |
| \(v=2\) | \(1/32\) | \(1/8\) | \(0\) | \(0\) |
| \(v\ge3\) | \(1/16-3/(8\cdot2^v)\) | \(1/8\) | \(1/16\) | \(0\) |

Write the table entry as \(b_{v,r_4}\). If \(j\) is specified modulo \(60\), multiply by the two odd-prime weights from the individual joint theorem. In precise terms, for real \(L\le U\), with \(D=(U-t)_+-(L-t)_+\),
\[
 \sum_{\substack{L<n\le U\\n\equiv j\ (60)}}r(n-s)r(n-t)
 =D\,\sigma_{-1}(h_0)b_{v,(j-t)\bmod4}
       \lambda_3(h,j-t)\lambda_5(h,j-t)
 +O_\epsilon((1+(U-t)_++h)^{15/16+\epsilon}).
\]
Here the \(\lambda_p(h,k)\) refer to the two norms \(k,k+h\bmod p\), rather than the physical residue without its shifts. Explicitly put \(e=v_p(h)\), \(S_{p,e}=\sum_{i=0}^ep^{-i}\), and let \(N_p(x)\) be the number of vectors of norm \(x\bmod p\). For \(p=3\) the counts are \(N_3(0)=1\) and \(N_3(x)=4\) for \(x\ne0\); for \(p=5\) they are \(N_5(0)=9\) and \(N_5(x)=4\) for \(x\ne0\). The local weight is \(N_p(k)N_p(k+h)/[p(p^2-1)]\) if \(e=0\). If \(e\ge1\) it is
\[
 \lambda_p(h,k)=
 \frac{N_p(k)^2+\mathbf1_{p\mid k}((p^2-1)\sum_{i=1}^{e-1}p^{-i}-1)}
 {p(p^2-1)S_{p,e}} .
\]
Summing over the compatible residues mod \(15\) gives the mod-\(4\) theorem. The table sums to the canonical unrestricted coefficient \(F(h)/\sigma_{-1}(h_0)\), with
\[
 F(h)=\frac{|2^{v+1}-3|}{8\cdot2^v}\sigma_{-1}(h_0).
\]
This agrees with the unrestricted formula in [Chamizo, equation (1.2)](https://doi.org/10.1007/s00009-021-01959-3).

The formula is uniform in the gap and the gap valuations. For an initial cut of available length \(Y=(U-t)_+\), the error gives a power saving relative to \(Y\) for \(h\le(1+Y)^{16/15-\delta_0}\) with fixed \(0<\delta_0<1/15\) and small enough \(\epsilon\). On arbitrary cuts the absolute bound above applies. If exact integer availability is desired in the main term, use \((\lfloor U\rfloor-t+1)_+-(\lfloor L\rfloor-t+1)_+\) in place of \(D\); the difference is absorbed in the error. The finite count always includes the atom at \(n=t\) exactly when \(L<t\le U\).

## The \(v=1\) interface in one joint determinant count

Use the joint mod-\(15\) individual proof bundled as `ODD_INPUT.md`. We show the additional congruence calculation for \(h=2H\) with \(H\) odd. For signed vectors \(U_1,V_1\) of norms \(n-s,n-t\), write
\[
 U_1-V_1=(a+b,a-b),\qquad U_1+V_1=(d-c,d+c).
\]
As the gap is \(2\bmod4\), the components of both the sum and the difference are odd. Then \(M=(a,b;c,d)\) has determinant \(H\) and squared Frobenius norm \(2(n-s-H)\). Its mod-\(2\) pattern is diagonal or antidiagonal with one nonzero entry in each row and column. The joint residue \(n\bmod4\) is determined by \(\|M\|_F^2\bmod8\), which in either allowed pattern is determined by \(M\bmod4\). There are exactly two odd entries, with squares \(1\bmod8\) each, and an even entry's square is \(0\) or \(4\bmod8\) according to its residue mod \(4\).

Rotate a unique maximal entry to the positive top-left pivot, \(a=gA,\ b=gB,\ (A,B)=1,\ g\mid H\), and set \(\delta=H/g\) for the reduced equation \(Ad-Bc=\delta\). Since \(g\) is odd, assigning the actual class mod \(4\) is equivalent to assigning the reduced one mod \(4\). Retain a whole reduced class mod \(15\) as in the joint proof and set \(D_o=\gcd(A,15)\), \(E_o=15/D_o\). In the base opposite-support chart \(q=A\) for odd \(A\), and \(q=2A\) for even \(A\). The joint odd-prime lifting modulus alone is \(D_o q\).

- For odd \(A\), use \(B=2r,\ c=2w\) and \(rw\equiv-\delta/4\bmod A\). The residue of \(d\) mod \(4\) is determined by \(A\) and \(\delta\) since \(Bc\equiv0\bmod4\). The additional \(B,c\bmod4\) prescriptions give one residue mod \(2\) for each of \(r,w\). Adjoin these to their \(E_o\) progressions, making step \(2E_o\), which is a unit modulo the odd lifted modulus \(D_o q\). This divides the odd-prime rectangle main term by \(4\).
- For even \(A\), use \(B,c\) odd, \(d\) even, and \(Bc\equiv-\delta\bmod2A\). Use one lifting modulus \(Q=4D_o A=2D_o q\), with multiplier \(A\widetilde d-\delta\), where \(\widetilde d\) pins \(d\bmod4D_o\). Prescribe the unit \(B\bmod4D_o\); this forces \(c\) at those primes and modulo \(4\) since \(A\widetilde d\equiv0\bmod4\). The step-\(E_o\) progressions still apply to both coordinates. There are \(\varphi(Q)/\varphi(4D_o)=\varphi(D_o q)/\varphi(D_o)\) complete first-coordinate residues, as \(\varphi(Q)=2\varphi(D_o q)\). The squared denominator has grown by \(4\), so the new rectangle factor relative to the odd-prime count is again \(1/4\).

These are simultaneous pins, including when an odd-lift multiplier is singular. The completed-sum bound from the odd-prime proof gives the same rectangle error \(O_\epsilon(gA^{3/4+\epsilon}(A,\delta)^{1/4})\). The modulus enlarges by a fixed factor, the multiplier reduces to the base multiplier mod \(q\), and the additional frequency shifts are multiples of \(Q/(4D_o)\) in the even-pivot case. Comparing the frequency gcd first modulo that quotient changes its bound by at most a fixed factor. The remaining progression substitutions have unit slopes.

The pivot summatory weight \(\varphi(q)\) has each prescribed class \(A\bmod4\) at one quarter of the leading mass, even after pinning \(A\bmod15\). To verify this, for odd \(A\) the two odd classes have equal coefficient by the divisor sum for the totient in simultaneous progressions, with fixed modulus \(60\). For \(A=2^i b\) with \(b\) odd and \(i\ge1\), \(\varphi(q)=2^i\varphi(b)\). Its leading coefficient through \(A\le Z\) is \(2^{-i}\) times the odd-\(b\) coefficient. The class \(A\equiv2\bmod4\) gives \(2^{-1}\), and \(A\equiv0\bmod4\) gives \(\sum_{i\ge2}2^{-i}=1/2\), each equal to the coefficient of either odd class relative to the odd-\(b\) total. At odd primes multiplication by \(2^i\) preserves the distinction of zero and nonzero pivot residues, on which the odd-prime totient factors depend. The progression errors on summing \(i\) are \(O(Z\log^2(2Z))\), and the omitted geometric tail in the leading term is \(O(Z)\).

Thus each compatible mod-\(4\) reduced matrix class carries \(1/16\) of the odd-prime class coefficient, for every fixed \(g\) and every odd-prime reduced class. There are sixteen such classes. With odd \(A,d\) and even \(B,c\), each \(B,c\) can independently be \(0\) or \(2\bmod4\), and \(d\) is forced by \(A,\delta\). With even \(A,d\) and odd \(B,c\), each \(A,d\) can independently be \(0\) or \(2\bmod4\), and \(c\) is forced by \(B,\delta\). Each pattern has eight classes. Multiplying the top row by \(g\) leaves the parity of any even half unchanged. Within either pattern the two Frobenius residues \(2,6\bmod8\) occur equally often. They correspond to \(n-t\equiv0,2\bmod4\), possibly in reversed order according to \(H\bmod4\). This gives the two half shares before the sum over \(g\), so each half has precisely the same odd-prime factors as in the joint theorem.

The real norm and wedge regions, tie count, and averaged rectangle error from the bundled proof remain in force. In detail, on a positive maximal pivot the wedge-restricted region admits \(O(K)\) inner and outer rectangles of area difference \(O(1/K)\) by the bounded-variation boundaries. The rectangle errors sum to \(O_\epsilon(K T^{7/4+\epsilon})\), where \(T^2=2((U-t)_++H)\). The area-error sum is \(O_\epsilon(T^{2+\epsilon}/K)\). With \(K=\lceil T^{1/8}\rceil\) the \(O_\epsilon(T^{15/8+\epsilon})\) bound is unchanged, including the enlarged progression error. The wedge slab volume uses \(1/8\) of each real polar angle. It keeps the canonical inequalities throughout the count and includes the axes, diagonals, and zero atom through the inner and outer bounds. In particular the proof does not divide each finite signed count by \(64\). A vector has eight signed ordered images off the axes and diagonal, four on a nonzero axis or diagonal, and one at the origin. The replay checks these factors exactly. The main coefficient in each supported mod-\(4\) class is therefore \(F(2H)/2=\sigma_{-1}(H)/32\) times the odd-prime weights.

## The \(v\ge2\) interface by exact norm halving

The canonical map \((x,y)\mapsto(y-x,y+x)\) proves \(r(2k)=r(k)\), including \(k=0\). In the inverse, an even squared norm forces the coordinates to have the same parity, so \(((y-x)/2,(y+x)/2)\) is integral and canonical. Iterating gives \(r(4k)=r(k)\). When \(h\) is divisible by \(2^a\) for \(a=1,2\), the portion of the count with \(n-t=2^a k\) is exactly the correlation with gap \(h/2^a\). The translated cut for \(k\) is
\[
 (L-t)/2^a<k\le(U-t)/2^a,\qquad k\ge0.
\]
The odd class is \(k\equiv2^{-a}(j-t)\bmod15\). Each local odd-prime weight is invariant under this transformation, since odd valuations and the zero/nonzero status of both norms are unchanged. This invariance follows from the displayed \(\lambda_p\) and requires no independence of distinct label pairs.

For an odd gap \(d\), the same exact map doubles both norms. Conversely, at gap \(2d\) both compatible norms are even, since two nonzero counts at odd norms would require both norms to be \(1\bmod4\). Thus the odd-gap joint mod-\(15\) correlation transfers from its doubled even gap, with twice the length coefficient and the same local shares after scaling the offset. This supplies \(F(d)=\sigma_{-1}(d)/8\) with the same absolute error exponent even when the divided gap \(h/4\) is odd.

If \(4\mid h\), the odd-norm portion of the count belongs entirely to \(n-t\equiv1\bmod4\). Within the even-norm portion the multiples of four are exactly \(n-t\equiv0\bmod4\), leaving the class \(2\). Consequently, before both odd-prime weights, the respective coefficients in order \(0,1,2,3\) are
\[
 \frac{F(h/4)}4,\qquad F(h)-\frac{F(h/2)}2,\qquad
 \frac{F(h/2)}2-\frac{F(h/4)}4,\qquad 0.
\]
These are differences of exact physical counts with the displayed scaled endpoints. Substituting \(F\) gives the last two rows of the table. Each reduced cut or doubling has length and gap bounded in terms of the original ones, preserving the uniform absolute error.

## Negative control and replay

For native shifts \(4,8\), the norm congruences mod \(4\) alone allow both norms to be \(2\bmod4\), with normalized signed local count \(1/4\) at modulus \(4\). There are no such lifts to modulus \(8\): both coordinate pairs would have to be odd, which forces both norms to be \(2\bmod8\) and precludes difference \(4\). Thus a split based on the mod-\(4\) norm fibers alone would give a spurious positive coefficient in this class. Also the two native pairs \(4,8\) and \(2,6\) have the same gap but different translations of the represented residue. The table and joint formula use the translated residue explicitly.

The replay checks the two-adic normalized masses at two depths for \(v=1,\ldots,8\) and three odd units. On selected even gaps it directly enumerates paired norms at a simultaneous modulus supported on \(2,3,5\) and verifies all 60 normalized weights. It checks the joint primitive graphs with both pivot parities, reproduces eight of the sixteen mod-\(4\) classes in each supported represented residue, and tests exact physical cuts and both orders of native labels. At \(n=28\) the pairs against \((0,2)\) use the two distinct labels \((1,2)\) and \((3,0)\). Associated finite chart controls are reused unchanged in `chart_controls.py`.

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The finite replay verifies these exact arithmetic identities. The joint uniform estimate follows from the progression argument and the norm-halving identities.
