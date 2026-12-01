**The required scalar coset has an exact norm lift from the literal sextic field.** Thus a sextic field-norm obstruction cannot exclude the scalar target. I also obtained an exact criterion for the **full sextic Kummer difference**, and found that the two obvious divisor supports behind the norm lift fail the actual ordinate test at 37. No new Mordell–Weil generator or global preimage was certified. **Literal \(C\) and global \(T\) remain UNKNOWN.**

### A norm lift through the literal sextic field

Let \(\beta\) be a root of \(J\), \(B_6=\mathbb Q(\beta)\), and \(L=B_6(i)\). In the defining identity
\[
J(z)=A(z)\overline{A(z)}+z\,B(z)\overline{B(z)},
\]
take \(A=U+iV\), \(B=W+iZ\), and write \(K_0^2=\operatorname{lc}(J)\). The element \(r=A(\beta)/B(\beta)\) is defined and nonzero. It satisfies
\[
N_{L/B_6}(r)=-\beta.
\]
Consequently \(h_J=N_{L/\mathbb Q(i)}(r)\) satisfies
\[
N_{\mathbb Q(i)/\mathbb Q}(h_J)=J(0)/K_0^2.
\]
The replay verifies this by exact multiplication determinants in degree six. The right side has square class \(13\cdot17\cdot39929\), so \(h_J\) lies in the previously required Gaussian scalar coset. In particular, the asymmetry at the three split primes is attained by a norm from the actual sextic field, beyond the earlier scalar witness \(-903+2830i\).

For the **full sextic difference**, use
\[
c_0=21(100+173i)\bigl(U(0)+iV(0)\bigr),\qquad
N(c_0)=F_0/C.
\]
Then \([c_0r/\overline{c_0r}]=[\theta/C]\) in \(L^\times/L^{\times2}\). The remaining issue on this component is exactly whether \([C]\) is a conjugate difference. For a rational \(c\), such a difference exists if and only if one of \(c,-c\) is a relative norm: taking norms in \(x/\bar x=c\,v^2\) gives the necessity, and the converse follows by taking the quotient of a norm witness and its conjugate.

For the literal \(C\), the negative sign is excluded at the linear dyadic branch of \(J\), whose completion is \(\mathbb Q_2\). There \(C\equiv1\bmod8\), so \(-C\) is not a Gaussian norm. The quadratic local-global norm theorem therefore gives the exact criterion
\[
\boxed{\quad
[\theta]\in(1-\sigma)(L^\times/L^{\times2})
\ \Longleftrightarrow\
\text{for every }p\equiv3\bmod4\text{ with odd }v_p(C),
\ J\bmod p\text{ has only even-degree factors}.
\quad}
\]
Indeed, \(C\) is coprime to the discriminant and leading coefficient of \(J\). At a prime dividing \(C\), a sextic place of even residue degree already contains \(i\), while one of odd residue degree gives an unramified quadratic extension and detects odd valuation. Elsewhere odd-prime unit norms suffice, \(C\) is square at 2, and \(B_6\) is totally complex.

This projected criterion can miss a genuine odd-inert obstruction to \(C\). On the **actual** sextic field, \(209=11\cdot19\) is a relative norm, since both primes have factor degrees \(2+4\) and \(209\equiv1\bmod8\). It is not a Gaussian norm over \(\mathbb Q\). In contrast, \(473=11\cdot43\) is not a relative norm: \(J\bmod43\) has factor degrees \(1+2+3\), giving an odd-valuation obstruction. Both controls use the literal \(J\).

### The actual-divisor lift tested

The canonical supports behind \(r\) are the zero sets of \(A\) and \(B\), of degrees three and two. If both supported actual divisors on \(H_-\), their difference would attain the required scalar coset. Their ordinate conditions reduce respectively to squareness of
\[
-G(t+z)B\bar B\pmod A,\qquad
-zG(t+z)A\bar A\pmod B.
\]
At the split prime above 37 with \(i\mapsto6\), the two support polynomials remain irreducible of degrees three and two. Both displayed values are nonzero nonsquares in the corresponding fields. Thus neither canonical support lifts to an actual divisor over \(\mathbb Q(i)\). This excludes these two supports and their conjugates. It does not exclude other divisors with the same scalar projection.

### Exact replay

Run `python3 verify.py` (SymPy) or `gp -q verify.gp` (PARI/GP).
