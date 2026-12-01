# A303656 independent audit, Wave 280

**H91 #2345 passes at head 64a07a5a19c0b61ced1f5e49bb1988e10063da41.** The strengthened parameter range \(M^4\le 2^{n-21}\) gives two excluded signed chart families of actual physical integers \(R\). The positive family applies for every even \(n\ge152\), and the negative family also requires \(12\mid n\). Both cover every \(n=E+St\) with \(t\ge0\). The claim excludes arbitrary rational square roots for these charts and leaves the search for a tenth frozen witness open. [Pinned PR source](https://github.com/Samsen879/a303656/tree/64a07a5a19c0b61ced1f5e49bb1988e10063da41/analysis/r5-p2-h91-signed-native-infinite-families)

**D13 source and ordinary arithmetic pass independently.** The archive SHA-256 matches the supplied pin. Lean 4.28.0 was unavailable in this executor, so the kernel rebuild, axiom readout and kernel rejection of the two false mutations remain pending. The equivalent false arithmetic assertions were independently rejected in Python. The archive supplies a finite reduction for given stock and input predicate and symbolically excludes two literal endpoint boxes. It leaves the middle range and full original marker search open.

## H91 proof

Let \(n=2m\), \(Y=X_m\), \(T=Z_m\) and \(\lambda=\sqrt{250}\). Then \(X_n=1+500T^2\), \(Z_n=2YT\) and \(Y^2=250T^2+1\). For \(R=(rX_n+wZ_n+e)/L\), put \(H=\max(|r|,|w|,|e|,L)\) with \(L>0\). Clearing the actual denominator makes \(q=|10LJ|\) an integer. The right side for \(q^2\) is
\[
F=11P^2+sLP(200000T^4+800T^2+36)-16L^2,\qquad
P=500rT^2+2wYT+r+e .
\]

Write \(A=500r+2\lambda w\), \(B=r+e+w/\lambda\). The Pell relation gives \(P=AT^2+B+O(H/T^2)\) with absolute remainder at most \(H/T^2\) when \(T\ge1\). The same estimate holds under the other embedding using \(-Y\). The coefficients in degrees six and four are \(\alpha=200000sLA\) and \(\delta=11A^2+sL(200000B+800A)\). In both embeddings \(|A|<532H\), \(|B|<3H\), \(|\delta|<5\cdot10^6H^2\), and \(|F-\alpha T^6-\delta T^4|<3\cdot10^5H^2T^2\). When \(\alpha\) is a nonzero square, choose \(d_3^2=\alpha\) with \(d_3>0\) in the physical embedding and put \(d_1=\delta/(2d_3)\). Integrality in \(\mathbb Z[\sqrt{10}]\) gives
\[
(11000H)^{-1}<|\sigma(d_3)|<11000H,\qquad
|\sigma(d_1)|<2.75\cdot10^{10}H^3.
\]
For \(T>10^8H^2\), \(d_3T^3+d_1T>d_3T^3/2\). Comparing squares and dividing by the positive root sum bounds the error by \(2.2\cdot10^{25}H^7/T\). Write \(d_j=a_j+b_j\sqrt{10}\). The term \(YT^2-\lambda T^3=T/(2\lambda)+O(1/T)\) requires the correction in
\[
Q_0=a_3T^3+(b_3/5)YT^2+a_1T+(b_1-b_3/500)Y/5 .
\]
For example, \(|YT^2-\lambda T^3-T/(2\lambda)|\le1/(8\lambda^3 T)\) and \(|Y-\lambda T|\le1/(2\lambda T)\) give \(|Q_0-d_3T^3-d_1T|<10^{10}H^3/T\). An integer \(D=250000|\operatorname{Norm}(d_3)|\le10^{14}H^2\) clears \(Q_0\). The error is less than \(1/D\) for \(T>10^{41}H^9\), hence \(q=Q_0\).

For the elimination, use the coefficient mass \(\|f_0+Y f_1\|=\|f_0\|_1+16\|f_1\|_1\), submultiplicative because \(251<16^2\). It gives \(\|P\|\le534H\), \(\|F\|<1.2\cdot10^8H^2\) and \(\|Q_0\|<2\cdot10^{11}H^3\). The cleared residual \(D^2(Q_0^2-F)\) has mass below \(10^{51}H^{10}\). If it is nonzero, its norm under \(Y\mapsto-Y\) is a nonzero integer polynomial of mass below \(10^{102}H^{20}\). Indeed \(1+250T^2\) has simple roots and is nonsquare in \(\mathbb Q(T)\). The integer root bound proves the claimed \(T\le10^{112}H^{20}\) with room.

If the residual vanishes identically, specialize at \((Y,T)=(1001/999,4/999)\). The doubled ordinate \(Z=8008/998001\) gives numerator \(24\cdot179\bmod179^2\) and denominator \(156\bmod179\) for \(W(Z)\). Completing the square gives \((11P+sL(100Z^2+18))^2-11Q_0^2=100L^2W(Z)\). The right side has odd valuation, whereas \(11\) is nonsquare modulo 179, forcing even valuation for every nonzero norm on the left. The specialization has no denominator depending on the conic parameter. This excludes the zero residual in both signs. Finally \(T>2^{13n-6}\), so \(H^2\le2^n\) would imply \(3n<454\), impossible for even \(n\ge152\).

For the positive chart, the leading square is \([10000(a+b\sqrt{10})]^2\) and \(H\le100M^2\). For the negative chart subtract \((200Z^2+36)/11\) and use the positive equation with numerator \(11rX+11wZ+52-11a^2\) and denominator 11. The leading square is \([110000(a+b\sqrt{10})]^2\), with \(H\le1100M^2\). The inequality \(1210000<2^{21}\) proves both height conditions. The norm identity \(250r^2-w^2=250(a^2-10b^2)^2>0\) controls opposite signs of \(ab\). With \(H_0\le100M^2\), one has \(\lambda r+w>14/H_0\) and \(Z>H_0^2,22H_0\), which gives the physical ranges \(0<R_+<Z^2\) and \(200Z^2/11<R_-<19Z^2\). They satisfy \(9R^2\le50W-16\). The exact reads \(X_{2m}=1\bmod10\) and \(\gamma^{12}=(1,0)\bmod11\) enforce \(R\equiv2s\bmod10\), with the factor \(200/11\) integral in the negative range.

An equality of \(R\) values in a single sign would give \(d_rX+d_wZ+d_e=0\). Unless \(d_r=d_w=0\), its elimination with \(X^2-250Z^2=1\) gives a nonzero quadratic of coefficient mass at most \(70772m_n^4<Z\), where \(m_n=\lfloor 2^{(n-21)/4}\rfloor\). Thus \(d_e\) also vanishes and the two parameter pairs have the same \(a^2,b^2,ab\), leaving only simultaneous negation. The exact count is \(2m_n(m_n+1)\) per sign and \(4m_n(m_n+1)\) in the disjoint union at a frozen index. The fixed box \(M\le 10^{3\cdot10^{228}}\) follows from \(2^{10}>10^3\) and the exact \(E-21>4\cdot10^{229}\).

All five source replays passed. The independent checker uses adjacent-term doubling instead of the source's Pell multiplication, verifies nine identities by a degree-16 rational conic parametrization, and reproduces 24 periodic, 9 dyadic and 14 small inert vetoes. The \(e=73\) residue is \(17108403=4017\cdot4259\bmod18139081\), with exact valuation one. It also checks 40 native signed controls outside the former \(M^8\le2^n\) range. Positive offsets are the nine frozen signed target identities at offsets \(0,1,5,13,16,17,18,26,29\). [Source proof](sources/P2/mixed_zero_leading_uniform_proof.md) · [Receipts](receipts/)

## Lean archive and independently checked D13 scope

The generic reduction uses positive \(D,E\), \((13x)^2+Y^2=D^2L\), \(J^2+K^2=E^2R\), the allocation identities \(xK=A,\ JY=13S\), and \(26U=D^2R+E^2L\). Substituting \(a=Ex/D,\ t=EY/D,\ d=DJ/(13E),\ s=DK/E\) gives the trace from the original rational coordinates. Multiplying the column norms gives \((13(A+S))^2+(13xJ-YK)^2\). AM–GM bounds it by \((13U)^2\). The physical inequalities \(0<U\) and \(25+B^2<25+U^2\le2(25+B^2)\) give \(U\le V=\lfloor\sqrt{2B^2+25}\rfloor\). When \(x,J\ne0\), both \(L,R\) are positive and \(D^2,E^2<26V\) are strict. For fixed denominators the quotients and trace are unique. With \(\gcd(D,l)=\gcd(E,r)=1\) for diagonal common divisors \(l,r\), the weighted caps are \((rD)^2+(lE)^2\le26V\) and \(lrDE\le13V\). The arbitrary original predicate is carried through as a hypothesis.

With \(T=xJ\ne0\), the exact product test is \((T^2-AS)^2\le T^2(V^2-(A+S)^2)\). Taking \(M=V^2-A^2-S^2\) and \(\Delta=\lfloor\sqrt{M^2-4(AS)^2}\rfloor\) when the discriminant is nonnegative gives the inclusive interval \(M-\Delta\le2T^2\le M+\Delta\). The source assumes and verifies a supplied discriminant floor where used.

For the original positive stock \(B=3^{92378}\), \(C=3^{22610}\), \(A=(B-C)/2\), \(S=(B+C)/2\), one has \(3C\le B,\ 78C^2\le B\). If \(Q=YK\ge0\), then \(TQ=13AS\) and \(4AS=B^2-C^2\). On the lower tail \(6T\le B\), this gives \(Q\ge52B/3\), and on the upper tail \(2T\ge3B\) it gives \(Q\le13B/6\). Thus \(|13T-Q|\ge91B/6\) on either tail. For \(B\ge10\), \((91B/6)^2>169(B^2+25)\), so both tails fail the determinant gate strictly. The two boxes \(x\le C,J\le13C\) and \(K,Y\le C\) reach these tails by \(78C^2\le B\) and \(TQ=13AS\), respectively. The primary choices \((x,J)=(3^i,13\cdot3^j)\) and \((K,Y)=(3^i,3^j)\), \(0\le i,j\le22610\), give \(511257321\) distinct allocations per box, with no overlap between the boxes. These are symbolic exclusions, with independent Python checks of twelve literal endpoint allocations. The independent toy sweep checks all 480 positive allocations for the toy stocks, 186 determinant passes and six integral physical traces before applying the toy heads. The archive's Python verifier also passed.

Reproduce all available checks with:

~~~sh
python3 -I -B verify.py --full
~~~

An installed Lean 4.28.0 at commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b permits:

~~~sh
python3 -I -B verify.py --full --lean /absolute/path/to/lean
~~~

This invokes the archived harness in a fresh temporary directory after checking byte pins and version. No network installation was attempted.

Historical audit priorities remain #367, #356, #693 and #765–774. Wave 279's #2342 onset \(s=66\), later \(s=67\) cap, #2219 \(s=69\) cap and #2060 asymptotic result retain their scopes. The literal rank-7 \(C/T\), H91 tenth and pointwise conjecture remain open. [Wave 279](../wave-279/scope.json) · [Wave 280 scope](scope.json)

