# Exact shared character and progression period for any rational angle

This extends [#2472](https://github.com/Samsen879/a303656/pull/2472) beyond \(5/8\), including denominator primes that also divide the physical variables and primes not dividing \(L\).

Take coprime positive \(m,n\), \(L,a\ge1\), and \((a,b)=1\), \(ae-bc=4\). Write \(a=fu\), where \(f\) includes every complete prime power in \(a\) supported on \(nL\), and define \(t=nb-ma\). For \(t\ne0\), put \(M=|t|\), \(\sigma=\operatorname{sgn}t\), \(g=(a,n)\), \(c_f=c\bmod fL\). Then \(M\) and \(nL\) are units modulo \(u\) because \(M\equiv\pm nb\bmod u\). The original gate at \(fL\) continues to require \(f\mid4+bc_f\); in particular its part at a denominator prime off \(L\) is not deleted. The actual lower coordinate is recovered modulo \(L\) as \(e=((4+bc_f)/f)\bar u\).

Define \(Q_c=(Mc_f+4n\sigma)/f\). Its numerator is \(\sigma[n(4+bc_f)-ma c_f]\), so it is integral, and changing the representative changes \(Q_c\) by a multiple of \(LM\). Exact CRT on \(fL,u\) and inverse reciprocity give
\[
e_{aL}(h'c)
=e_{fL}(h'c_f\bar u)e_u(-4n\sigma h'\overline{fLM})
=e_{LM}(h'Q_c\bar u)\,e(-4n\sigma h'/(aLM)).
\]
This holds for the same integer \(h'\), with no new physical frequency.

For fixed \(f,t\), the residue class of \(u\bmod nL\) fixes \(a,b\bmod fL\); the formula for \(b\) divides by \(n\) before reduction. The identity \((n,t)=(n,ma)=(n,a)=g=(n,f)\) means there are at most \(gL\) classes solving \(mfu+t\equiv0\bmod n\). Factor \(M=M_sM_o\) into the complete \(nL\)-supported factor and the complementary coprime factor. Along \(u=u_0+nLj\), the shared character at \(LM_s\) has valid \(j\)-period \(M_s/g\): shifting by it adds \((n/g)LM_s\) to \(u\). Also \(fQ_c\equiv4n\sigma\bmod M_o\); in the native setting \(2\mid L\) this makes \(Q_c\) a unit at \(M_o\). For the bare algebra with odd \(Ln\), the unit claim requires \((4,M_o)=1\), though the identity and shared period remain exact. At \(t=0\), primitivity forces \((a,b)=(n,m)\), a separately handled single pair.

The exact \(22/35\) controls retain the original phase 73 or 181, determinant, hard \(q\) gate and both literal endpoints, with \(f=1225\) and \(g=35\). Their shared periods are 338 and 676, and the stated strict divisor check rejects shortening these periods by a factor of 13. Additional direct checks cover both signs of \(t\) and repeated powers at denominator primes. Run python3 -B verify.py.

The certified result is the exact local character identity and period reduction. No uniform asymptotic sector estimate or full-window conclusion is asserted here.
