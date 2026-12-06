I obtained a bound for above-cutoff hits with small residual Pell order, including rows that hit only once. I also found a genuine failure of finite-cutoff passing in the same two-label class. At two frozen indices, every eligible row through \(10^7\) is a unit, but the ordinary row \(20278919\) has exact valuation one.

### Divisor bounds above the cutoff

Write \(X_k+Z_k\sqrt{250}=\gamma^k\), where \(\gamma=39480499+2496966\sqrt{250}\), and set \(n_j=E+S(b+Bj)\). For \(W_j=100Z_{n_j}^4+36Z_{n_j}^2+5\), the exact identity is
\[
2500W_j=X_{2n_j}^2+178X_{2n_j}+12321.
\]
Equivalently, for \(U=\gamma^{2n_j}\), \(10000U^2W_j=F(U)\), where
\[
F(T)=T^4+356T^3+49286T^2+356T+1.
\]
Its two possible traces are \(-89\pm20\sqrt{-11}\). Since a complex number on the unit circle has real trace, the four root moduli are \(M,M,M^{-1},M^{-1}\) for some \(M>1\), by conjugation and reciprocation.

Keep the fixed class \(d_r=gD_r\), \(r-\chi=mgD_r\), with \(g\mid B\) and \(D_r\) the product of the two split label powers. For an initial window \(0\le j<N\), take \(R\ge1+N\max(mg)\). Each \(r>R\) then hits at most four indices, since \(\gamma^{2SB}\) has order \(D_r>N-1\).

- **Small residual order, including singletons.** Put \(U_r(j)=D_r/\gcd(D_r,2n_j)\). The order \(h\) of \(\gamma^{2n_j}\bmod r\) divides \(mg\,U_r(j)\). At a hit, \(r\) divides the nonzero integer \(\operatorname{Res}(F,T^h-1)\), whose logarithmic size is \(O(h)\) by the root moduli. Thus every hit requires \(U_r(j)\gg\log r\). Summing the resultant heights over \(h\le\max(mg)A\) bounds the number of indices hit by any \(r>R\) with \(U_r(j)\le A\) by \(O(A^2/\log R)\). This is \(o(N)\) for \(A=o(\sqrt{N\log R})\).
- **Short repeat gaps.** If two hits have the same trace, their Pell values are either equal or inverse. Equality requires \(D_r\mid j-i\). Inversion requires \(d_r\mid2(n_i+n_j)\), hence \(r\le1+4m n_{N-1}\). Above a sufficiently large fixed multiple of \(N\), every repeat therefore uses distinct traces. Such a pair requires \((5/r)=1\), since \((X_{2n_i}-1)(X_{2n_j}-1)=12500=50^2\cdot5\) and each factor is \(500Z^2\). For distinct traces, the Pell addition formulas give \(X_{2(n_j-n_i)}\) and \(X_{2(n_j+n_i)}\) as roots of \(Q(Y)=Y^2-24642Y+7041\bmod r\). A gap \(h=j-i>0\) therefore charges its primes to the nonzero integer \(Q(X_{2SBh})\), of logarithmic size \(O(h)\). Repeat hits at gaps at most \(H\) affect \(O(H^2/\log R)\) indices.
- **Small reduced exponent ratios.** If \(a=n_j/\gcd(n_i,n_j)\) and \(b=n_i/\gcd(n_i,n_j)\), a common hit prime divides \(\prod_{\alpha,\beta}(\alpha^a-\beta^b)\), over the four roots of \(F\). This is an integer by symmetry. It is nonzero for \(a\ne b\) by the root moduli and has logarithmic size \(O(a+b)\). Summing for \(a,b\le A\) bounds the indices involved in this sector by \(O(A^3/\log R)\).

### Exact above-cutoff control

On \(b=399680053537090,\ B=2136761495307287\), use the fixed triple \((m,g,\chi)=(22,1,+1)\). The prime \(p=20278919=22\cdot457\cdot2017+1\) has exact ordinary order \(D_p=921769\). In the initial window \(0\le j<341073\), it hits at \(j=53566,341072\), with distinct traces and exact valuation one at both. Both have residual order \(921769\). The finite check below certifies units at **all** smaller candidate primes through \(10^7\), even before applying their order tests. The neighboring index \(53567\) passes the same prefix and is a unit at \(p\). The earlier \(90227\) pair provides an inverse-branch control.


Run `python3 -I -B check.py` for actual above-cutoff controls independently reproduced. This gives neither an asymptotic above-cutoff failure rate nor a tenth original item.
