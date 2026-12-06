The odd-valuation search for **nonzero** paired branches needs only \(\operatorname{Norm}\operatorname{Res}(A,B)\). The cross-resultant \(\operatorname{Norm}\operatorname{Res}(A,\bar B)\) drops out of that search, but its certified prime factor **18541** gives a different obstruction. At one split place above 18541, **1,082 sectors that passed the earlier residual-factor screen cannot make the two clustered ordinates square simultaneously**. Literal \(C\) and global \(T\) remain **UNKNOWN**.

### The smaller resultant support

At an integral root \(r\) of \(J\) with \(v_p(r)=0\), the identity \(A(r)\bar A(r)=-rB(r)\bar B(r)\) gives
\[
m=v_p(\bar A(r))-v_p(B(r))
  =v_p(\bar B(r))-v_p(A(r)).
\]
If \(m>0\), both conjugate values \(\bar A(r),\bar B(r)\) have valuation at least \(m\). If \(m<0\), both \(A(r),B(r)\) have valuation at least \(-m\). The integral Sylvester resultant identity then forces \(p\mid\operatorname{Norm}\operatorname{Res}(A,B)\). More precisely, at a split place the Gaussian resultant at the indicated embedding has valuation at least \(|m|\). This applies to repeated residual branches as well, since the argument evaluates at the actual integral root \(r\).

The verified partial factorizations are
\[
\begin{aligned}
R_1&=\operatorname{Norm}\operatorname{Res}(A,B)
      =M\cdot53\cdot173\cdot Q_1,\\
R_2&=\operatorname{Norm}\operatorname{Res}(A,\bar B)
      =M\cdot18541\cdot Q_2,\qquad M=4\cdot21^{24}.
\end{aligned}
\]
Here \(\gcd(R_1,R_2)=M\), the three displayed primes occur to exact valuation one, and \(Q_1,Q_2\) are composite of 422 and 421 bits. A 30-second bounded PARI factor attempt on \(Q_1\) returned no additional factor. **\(Q_1\) is the remaining unfactored support for this nonzero odd-valuation method.**

### A simultaneous obstruction at 18541

At \(i\equiv-6526\), the cross-resultant supplies a simple branch \(r\equiv10997\) where \(A(r),\bar B(r)\) vanish modulo \(p\) and \(\bar A(r),B(r)\) are units. On the residue line \(s(z)\equiv d(z-10997)\), the paired supports \(N=A+sB\), \(E=\bar D=z\bar B-s\bar A\) have simple clustered roots except at \(d=2146,3738\). For every off-branch lift of a simple sector, their ordinate quotient has unit square class
\[
\frac{d-2146}{d-3738}\pmod{18541}.
\]
Indeed, \(\bar A N+BE=J\) gives equal distances in valuation from \(r\). The ratio of the distances, up to a principal unit, is \(-(\bar A/B)N'(r)/E'(r)\), which reduces to the displayed fraction.

Of the 2,122 simple slopes that pass the earlier residual-factor screen, 1,082 have nonsquare quotient. For \(d=58\), two explicit lifts give ordinate characters \((+,-)\) and \((-,+)\). Each separate gate is achievable, while the simultaneous gate is impossible. For \(d=30\), one lift gives \((+,+)\) at the two clustered roots. This last control concerns only those roots. The shared-root zero-ordinate line is separate and cannot occur for a global affine pair by irreducibility of \(J\) over \(\mathbb Q(i)\).

### Exact test for fixed parameters, including repeated reductions

For a fixed rational Gaussian parameter, take the squarefree part of each support \(F\) and handle the exact factor \(\gcd(F,h)\) separately according to whether zero ordinates are permitted. On the remaining support, let \(a_F\) count the local field factors of \(K[z]/F\), and let \(b_F\) count those after adjoining \(Y\) with \(Y^2=h(z)\). Then **every ordinate is square exactly when \(b_F=2a_F\)**. Each base field contributes either one field or two, so deficits cannot cancel between supports or split embeddings.

To compute \(b_F\), use \(\operatorname{Res}_z(F,(w-z)^2-j^2h(z))\). Choose a nonzero integer \(j\) for which this polynomial is squarefree. Each pair of geometric points rules out at most one \(j\), so the search is bounded. To count both split embeddings using rational number fields, shift the Gaussian polynomial by \(ki\) and multiply by its conjugate. Choose \(k\) to make the product squarefree, then factor over \(\mathbb Q\) and count primes above \(p\) in the factors. This works with repeated residual factors because the counts come from the exact field decompositions. It tests the two supports at **the same** parameter and does not decide existence over a whole parameter region.

### Exact replay

This PARI/GP replay verifies the factor identities, the 18541 counts and controls, and a repeated-reduction square/nonsquare control for the field-count test.

Run `python3 wave248_cross_resultant.py` for the independent exact split-place and resultant replay, or `gp -q verify.gp`; the PARI/GP version also tests the field-count criterion on repeated reductions.
