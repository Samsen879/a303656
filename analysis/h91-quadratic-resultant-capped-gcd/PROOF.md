A quadratic resultant gives a complete modulus for the matched-phase gcd **without expanding \(C_p\)**. It reduces the worst-case explicit modulus height from order \(Hp\) to \(O(\sqrt{jHp})\) bits. It preserves the exact hit depth and the strict-depth gcd at every eligible prime. Even this smaller modulus is too large to materialize on the literal clock.

### The compressed modulus

Keep the literal anchor and its verified zero digit \(z_p\). Write
\[
E=n+Hz_p,\qquad w=A^{2j}B^{2E},\qquad
R_p=31^{4j}F(w+w^{-1}),
\]
where \(F(T)=T^2+356T+49284\). Choose integers \(b>0,k\) with \(bE\equiv k\bmod Hp\). With \(G=31A\), set
\[
d_b=31^{2jb},\qquad t_b=2X(G^{2jb}B^{2k}),\qquad
K=\operatorname{Res}_T\!\left(F(T),\,d_bD_b(T)-t_b\right),\qquad M=K^2.
\]
Here \(D_b(x+x^{-1})=x^b+x^{-b}\). This is a quadratic norm after reducing \(D_b\) modulo \(F\).

At an eligible \(q\mid C_p\), put \(s=v_q(C_p)\), \(f=v_q(R_p)\), and \(m=\min(f,s)\). The literal clock satisfies \(B^{2Hp}\equiv1\bmod q^s\). Therefore
\[
w^b\equiv A^{2jb}B^{2k}\pmod{q^s}.
\]
The actual trace of \(w\) is a common root of the two resultant polynomials modulo \(q^m\), so \(v_q(K)\ge m\). This implication permits extra roots in the resultant, including when \(p\mid b\). The final read uses the original \(E\) and removes them.

Compute just
\[
c=\gcd(M,C_p),\qquad g=\gcd(c,R_p),\qquad h=\gcd(g,c/g).
\]
At each eligible \(q\), these have
\[
v_q(g)=\min(f,s),\qquad
v_q(h)=
\begin{cases}
\min(f,s-f),&0<f<s,\\
0,&f=0\ \text{or}\ f\ge s.
\end{cases}
\]
Indeed \(v_q(c)\) lies between \(\min(2m,s)\) and \(s\). Thus \(g\) gives the exact hit depth clipped at the clock cap, and \(h\) gives the original strict-depth gcd. A covering partner has \(q\mid h\), \(q\equiv3\bmod4\), and odd \(v_q(g)\).

To compute \(c\), evaluate \(L_p(2X(B^H))\bmod pM\) by binary powering in the quadratic recurrence ring, then divide the resulting representative by \(p\). This gives \(C_p\bmod M\) by exact division. Evaluate \(R_p\) only modulo \(c\). Neither large integer gcd input needs to be expanded.

### Cost and the remaining barrier

Continued fractions of \(E/(Hp)\) find \(0<b\le T\) and \(|k|\le Hp/T\). At the split prime \(31\), \(G\) is a unit in one component and zero in the other, so \(t_b\) is a unit and \(K\equiv t_b^2\bmod31\). In particular \(K\ne0\). The elementary embedding bounds give
\[
\log_2 M\le112jb+216|k|+8.
\]
Taking \(T=\lceil\sqrt{216Hp/(112j)}\rceil\) gives the stated \(O(\sqrt{jHp})\) height. The Dickson remainder, the Pell coordinates, and both modular reads use binary recurrences.

There is also a literal height floor for this explicit construction. The value \(D_b(-178+40\sqrt{-11})\) is nonreal for every \(b>0\). Otherwise two roots of \(P\) in different reciprocal pairs would have a root-of-unity ratio. The splitting field has degree dividing eight, so that ratio would have order dividing \(240\). The \(240\)-th Dickson trace is \(224+318\sqrt{-11}\bmod761\), which excludes equality with its conjugate. Since the linear coefficient of the Dickson remainder is an integer, its imaginary part has magnitude at least \(40\sqrt{11}\). Consequently \(K\ge17600\,d_b^2\). Even \(b=1\) makes \(M\) exceed \(6\times10^{28}\) bits at the literal \(j\). The reduction is exact and asymptotically smaller. An additional step is needed to process this modulus without expanding it.

### Small arithmetic replay

This fixture uses the actual \(A,B,F\), a shortened clock, and supplied labels. It verifies the integer reduction separately from finding an eligible smaller prime. At \(q=223\) the three cases give a strict depth-one hit, a phase miss retained by the resultant, and a hit at the cap.

Run `python3 -B verify.py` for the shortened-clock controls and an arithmetic height check.

The replay passed. The literal matched-prime search and global cover question remain open.

Companion to the matched-phase test [#2949](https://github.com/Samsen879/a303656/pull/2949). The fixture does not claim an eligible prime pair on the original literal clock.
