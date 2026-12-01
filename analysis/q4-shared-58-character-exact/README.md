# Exact combined character for the shared 5/8 sector

Let \(8\mid L\), \(a=fu>0\), where \(f\) contains the complete powers of the primes of \(L\) in \(a\), and \((u,L)=1\). Let \(b,c,e\in\mathbb Z\), \((a,b)=1\), and \(ae-bc=4\). For \(t=8b-5a\ne0\) put \(M=|t|\) and \(\sigma=\operatorname{sgn}(t)\). Write \(e_d(x)=\exp(2\pi i x/d)\) and \(e(x)=\exp(2\pi i x)\).

Fix \(f,t\) and \(u\bmod 8L\). These determine \(a,b\bmod fL\), including \(b=(5fu+t)/8\). Thus the physical residue filter may still be applied at its complete modulus \(fL\). For each allowed \(c_f\bmod fL\) require \(f\mid4+bc_f\); the second lower coordinate is \(e\equiv ((4+bc_f)/f)\bar u\bmod L\), with integer division performed before reduction. Set
\[
  Q_c=(M c_f+32\sigma)/f.
\]
This is an integer because its numerator is \(\sigma(8(4+bc_f)-5ac_f)\). Replacing the representative \(c_f\) changes \(Q_c\) by a multiple of \(LM\). For every integer \(h'\),
\[
 e_{aL}(h'c)=e_{LM}(h'Q_c\bar u)\,
        e\!\left(-\frac{32\sigma h'}{aLM}\right).
\]
Indeed, on the \(u\)-factor of \(aL=fLu\) one has \(c=-4\bar b=-32\sigma\overline M\bmod u\), since \(8\mid L\). Consequently the two CRT factors are \(e_{fL}(h'c_f\bar u)\) and \(e_u(-32\sigma h'\overline{fLM})\). Standard inverse reciprocity converts the second to \(e_{fLM}(32\sigma h'\bar u)e(-32\sigma h'/(aLM))\), and the product cancels \(f\) from the denominator. The inverses exist because \((u,L)=1\) and \(M\equiv\pm8b\bmod u\). If \(t=0\), primitivity gives \((a,b)=(8,5)\), so there is no large-\(q\) contribution.

Split \(M=M_sM_o\), with all \(L\)-supported powers in \(M_s\). Along \(u=u_0+8Lj\) the shared factor of the new character is periodic modulo \(M_s\) in \(j\). Moreover \(fQ_c\equiv32\sigma\bmod M_o\), so \(Q_c\) is a unit at \(M_o\). The physical \(a\)-step is \(8fL\) with \(O(L)\) residue classes; the earlier separate-character form used \(8f^2L\) with \(O(fL)\) classes. This changes the combined character and not the original gate, cutoff or endpoint.

The distinct finite regressions include actual original mod-216 phases \(73\) and \(181\), true hard \(q\) conditions and Brun weights, with both literal endpoint atoms \(+11/150\) and \(-11/150\). The \(f=5^{25}\) controls lie strictly past the old \(f\le X^{7/1000}\) cap. All checks are exact, including the stationary ranges (rational inner/outer square-root bounds) and independent tests with positive and negative \(t\).

Run `python3 -B verify.py`. The theorem is only the exact character and progression reduction; this draft does not claim a full high-gcd bound, asymptotic cancellation, or a Boolean short-window lower bound.
