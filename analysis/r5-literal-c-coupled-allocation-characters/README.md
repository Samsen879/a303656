**Literal \(C\) and the original genus-16 target remain UNKNOWN.** The two quadratic factors of the frozen quartic do give a new coupled obstruction. At \(2287\) and \(39929\), a single unit constructed from their common divisor and their allocation of the auxiliary factors must have **opposite quadratic characters**. When the unknown prime support is kept together as specified below, exactly eight allocations survive. Each has genuine local witnesses at all five places used here.

### Exact descent with both signed factors

Set \(P=39929,\ T=PC,\ r=\lfloor\sqrt T\rfloor,\ M=T-r^2\), and \(W=M/(3\cdot1327\cdot2287)\). For a rational point of the frozen quartic, normalize \(X,Z\) to coprime integers and put
\[
F_1=X^2-TZ^2,\qquad F_2=X^2-4TZ^2,\qquad Y^2=MF_1F_2.
\]
The factors have a common sign \(\eta\in\{\pm1\}\). Write \(g=\gcd(X^2,T)=P^e g_C\), where \(g_C=\gcd(X^2,C)\) and \(e\in\{0,1\}\). Then
\[
\gcd(F_1,F_2)=3g.
\]
Indeed \(F_1-F_2=3TZ^2\), and a common prime cannot divide \(Z\). Away from 3 this gives the claimed valuation. At 3, \(v_3(M)=1\) forces \(X,Z\) both to be units, and the difference has valuation exactly one.

Write \(M=ms^2\) with \(m>0\) squarefree. Coprimality after dividing by \(3g\) forces the exact allocation
\[
F_1=\eta\,3g\,d_1u^2,\qquad F_2=\eta\,3g\,d_2v^2,\qquad d_1d_2=m.
\]
In particular all the squarefree support outside the common scale comes from \(M\). Write \(d_1=3^a1327^b2287^c d_W\), where \(a,b,c\in\{0,1\}\) and \(d_W\) divides the squarefree kernel of \(W\). Put \(U=\eta g_C d_W\).

### Coupled obstruction at the literal places

Let \(\chi_p\) denote the Legendre symbol. The following four equations are necessary, with **no assumption on the factorization of \(C\) or \(W\)**:
\[
\begin{array}{c|cccc}
p&3&1327&2287&P\\ \hline
\chi_p(U)&(-1)^e&(-1)^{e+a+b}&(-1)^{e+a+b+c}&(-1)^{1+e+a+b+c}.
\end{array}
\]
Thus \(\chi_{2287}(U)\chi_P(U)=-1\).

At \(p=1327,2287\), exactly one factor is divisible by \(p\). The other reduces to \(3TZ^2\) if it is \(F_1\), and to \(-3TZ^2\) if it is \(F_2\). Here \(T\) is a nonzero square modulo \(p\), \(\chi_p(3)=-1\), and \(\chi_p(M/p)=1\). If \(p\) occurs in \(d_1\) to exponent \(i\in\{0,1\}\), these facts give \(\chi_p(\eta g d_1/p^i)=(-1)^i\). At 3, precisely one factor has valuation one and the other has positive even valuation. Reducing the shallow factor divided by 3, and using \(M/3\equiv-1\bmod3\), gives \(\chi_3(\eta g d_1/3^a)=1\). At \(P\), \(F_1\) reduces to a nonzero square when \(e=0\). When \(e=1\), \(F_1/P\equiv-CZ^2\bmod P\), a nonsquare. Substitution gives the displayed table.

For the class in which \([g_C]=[C]^f\) and \([d_W]=[W]^w\) in \(\mathbb Q^\times/\mathbb Q^{\times2}\), with \(f,w\in\{0,1\}\), the table forces
\[
\eta=(-1)^{w+1},\qquad e=1-f,\qquad b=a,\qquad c=w.
\]
This excludes every allocation in that class with \(e=f\). For example, if neither unknown block contributes to \(U\) and \(\eta=-1\), the table forces \(P\mid X\). The replay checks all eight surviving allocations by constructing both square classes at each of \(2,3,1327,2287,P\). These are local witnesses for the full pair of factors. The other prime places and global rational realizability remain outside that check.

### Where the norm descent stops

The two factors also give two norm equations over \(\mathbb Q(\sqrt m)\):
\[
(d_1u)^2-mv^2=\eta d_1(T/g)Z^2,\qquad
(2d_1u)^2-mv^2=\eta d_1 X^2/g.
\]
Quotienting their norm classes eliminates the allocation and gives exactly the rational norm test for \(T\) from \(\mathbb Q(\sqrt M)\). This particular elimination returns the original two-square conic by the invertible rational change
\[
A=rx-Tz,\qquad B=y,\qquad D=rz-x,
\qquad A^2-MB^2-TD^2=-M(x^2+y^2-Tz^2).
\]
The determinant is \(r^2-T=-M\), and \(T=39929C\) with \(39929=100^2+173^2\). Thus the quotient of the two norm equations gives no smaller instance of the decision. Any further descent through ideal classes would need to retain information about the *individual* allocations or produce an actual class relation. I obtained neither an original factor nor coordinates.


### Independent replay and scope

`python3 -B verify.py` checks the exact frozen coefficient conditions and reduced witnesses for eight unsplit-support allocations. The opposite character identity applies without a factorization assumption, but the count of eight applies only to the specified whole-block class. No global quartic point, literal-C certificate, or result for the original genus-16 target follows.
