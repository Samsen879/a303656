**The four whole cyclotomic blocks are insufficient to assign the signs on the frozen H91 orbit.** More strongly, a square in the anchored family would have to disagree with **every** four-block assignment on prime powers whose combined rational modulus \(m\) satisfies
\[
m b^2>2^{n/16},\qquad n=E+St.
\]
Here \(b\) is the reduced slope denominator. A prime that needs correction in both split components is counted only once in \(m\). This is a bound on the size of the exceptions to a sign assignment. It leaves open assignments that separate sufficiently large factors inside the four blocks.

### Exact scope and proof

Write \(\eta=19+6\sqrt{10}\), \(\gamma=\eta^5\), and \(z=\eta^{n/8}\) for the frozen \(n=E+St\), \(t\ge0\). Both \(E\) and \(S\) are divisible by 64. Work in \(R=\mathbb Z[\sqrt{10}]\). For the anchored square equation, take coprime \(0<a<2b\) and
\[
 A=17600b^2+2ab,\qquad B=a(2b-a),\qquad C=356ab,\qquad H^2=A+B+C.
\]
The claim applies to any \(Y\in R\) satisfying
\[
Y^2=A z^{80}+C+B z^{-80},\qquad H\in\mathbb Z.
\]

Let \(P=\Phi_{40}\Phi_{80}\), and \(L=z^{-24}P(z)\). The four blocks are the evaluations of \(f_+(T), f_-(T), f_+(T^2), f_-(T^2)\), where
\[
 f_\pm(T)=T^8+5T^6+7T^4+5T^2+1
 \ \pm\sqrt{10}(T^7+2T^5+2T^3+T).
\]
Indeed \(f_+f_-=\Phi_{40}\) and \(\Phi_{40}(T^2)=\Phi_{80}(T)\). With \(Q(x)=16x^4-20x^2+5\), the rational integer \(L\) is \(Q(\operatorname{Re}\eta^{n/2})Q(\operatorname{Re}\eta^{n/4})\), where \(\operatorname{Re}\) denotes the rational coefficient of the unit. The identity follows by substituting \(x=(v+v^{-1})/2\) into \(Q\). Both factors are prime to 10, and \(L>z^{24}/4\) follows from \(Q(x)>8x^4\) for \(x\ge2\).

The four evaluated ideals are pairwise coprime. A prime ideal above \(p\mid L\) has \(p\nmid80\), so the roots of \(T^{80}-1\) are distinct. Its residue for \(z\) has order 40 or 80. An inert rational \(p\) would then satisfy \(p\equiv-1\bmod40\), since \(z\) has norm one. But this congruence gives \((10/p)=1\). Thus every prime used here splits.

Put
\[
G=H^2+(A-B)(z^{80}-z^{-80})/4.
\]
Writing \(\gamma^n=X_n+5Z_n\sqrt{10}\) gives \(G=H^2+5(A-B)X_nZ_n\sqrt{10}\). Also \(L\mid Z_n\), since \(P(z)\mid z^{80}-1\) and \(L\) is prime to 10. Direct substitution now gives \((HY)^2\equiv G^2\bmod L^2R\).

The signs can be compared at the **full** modulus even at primes dividing \(H\). At a split component put \(e=v_p(L)\) and \(h=v_p(H)\). If \(e>2h\), then \(v_p(G)=2h\), and one of \(HY\pm G\) has valuation at least \(2(e-h)\). If \(e\le2h\), both \(G\) and \(HY\) have valuation at least \(\min(2h,e)\) by the square congruence. In either case
\[
H^3Y\equiv \sigma H^2G\pmod{\mathfrak p^{2e}}
\]
for at least one sign \(\sigma\).

Choose one sign \(\epsilon_i\) per block. For every component where this prescribed sign fails, include \(p^e\) in the lcm defining \(m\). Then \(m^2H^3Y\) agrees with \(\epsilon_i m^2H^2G\) modulo the square of the complete \(i\)-th block ideal. This definition also allows either sign at components where both work.

**The polynomial CRT and the real size bound exclude small \(m\).** Take polynomial idempotents \(e_i(T)\) modulo \(P^2\) for the four squared blocks. There is an integer \(0<D_0<2^{8256}\) clearing their coefficients. To see this, use the 96 columns
\[
T^jP^2/f_i^2,\qquad 0\le j<2\deg f_i.
\]
They are independent by reduction modulo each \(f_i^2\). In the coefficient norm \(|u+v\sqrt{10}|_*=|u|+4|v|\), each column has total norm \(<2^{36}\). The determinant and cofactors have norm \(<96!\,2^{36\cdot96}<2^{4128}\). Taking the absolute field norm of the determinant gives the stated \(D_0\). Solving for the constant polynomial 1 and grouping by block also gives total coefficient norm \(<2^{8350}\) for each \(D_0 e_i\).

Let \(S_\epsilon=\sum_i\epsilon_iD_0 e_i\). Reduce
\[
m^2 T^{48} S_\epsilon(T)\big[4H^4+H^2(A-B)(T^{80}-T^{-80})\big]
\]
modulo \(P^2\), then multiply its remainder by \(T^{-48}\) to obtain \(R_\epsilon(T)\). This calculation is integral, since \(P^2(0)=1\). It gives
\[
4D_0m^2H^3Y=R_\epsilon(z)+\Omega L^2,\qquad \Omega\in R.
\]
The exponents of \(R_\epsilon\) lie in \([-48,47]\). Its total coefficient norm is \(<2^{20000}m^2b^4\). For this generous bound, multiplication by \(T\) or \(T^{-1}\) followed by reduction costs a factor \(<2^{49}\), at most 128 such steps are needed for each shifted term, and \(H^2,|A-B|<2^{15}b^2\). In either real embedding \(|Y|\le |H|z^{40}\). Since \(L>z^{24}/4\), the last display bounds both embeddings of \(\Omega\) by \(2^{20006}m^2b^4\).

Squaring that display and subtracting the original square equation times \((4D_0m^2H^3)^2\), then multiplying by \(T^{96}\), gives a polynomial vanishing at \(z\). Its degree is at most 192 and each coefficient in both embeddings has magnitude \(<2^{41000}m^4b^8\). The polynomial is nonzero: \(AT^{160}+CT^{80}+B\) has simple nonzero roots, since
\[
 C^2-4AB=8ab(a^2+24640ab-17600b^2)\ne0.
\]
The quadratic in \(a/b\) has nonsquare discriminant \(24640^2+70400\). Those simple roots preclude a Laurent square identity.

The norm of the nonzero leading coefficient is a nonzero integer. The ordinary polynomial root bound therefore gives \(z\le1+2^{82000}m^8b^{16}\). But \(z=\gamma^{n/40}>2^{5n/8}\). On the frozen orbit \(n/8>82002\), so \(mb^2\le2^{n/16}\) contradicts the root bound. In particular, for \(b\le2^{n/32}\), **all 16 assignments with no within-block exceptions fail**.

### Frozen controls and replay

I replayed the nine positive identities, all 47 protected negative conditions and the separate \(e=73\) valuation check. The new controls use the actual \(t=0\) exponent and anchored \((a,b,H)=(56,325,43192)\). They locate the components inside the literal blocks, verify simple prime divisibility, and substitute the signed residues in the original square congruence. The two selected component signs agree at 98561 and differ at 4481. These are residues of the square equation, so they leave the integer witness question open.

The following standard-library replay prints the two block locations. In its output \(j=1\) means \(\Phi_{40}\), \(j=2\) means \(\Phi_{80}\), and the two block signs are in the order of the displayed root of 10 and its negative.

Run `python3 -I -B check.py` for actual component controls and `python3 -I -B h91_crossphase.py` for full protected tests. Root exact tests passed. Polynomial CRT coefficient bounds and arithmetic proof await independent audit. Related #1955 and #1959.
