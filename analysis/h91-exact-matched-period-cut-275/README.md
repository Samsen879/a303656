# Exact matched H91 split-minus cut \((C/275,25,11)\)

The definitions of \(F,U,N_i,V_i^-\) are the same as [#2470](https://github.com/Samsen879/a303656/pull/2470): \(U=D_3(T)\), \(N_i=\operatorname{Norm}(D_i(U)+1)\) in the quadratic trace field. This release is a primewise criterion and a limit on fixed-field methods, not a unit certificate for the whole stock. Run python3 -B verify.py.

A proof detail for the exact cut: away from the guard, \(D_m(D_3(\theta_i))+1\) vanishes precisely when \(\alpha_i^{3m}\) has order three. Since \(3\nmid d\), the reciprocal order has 3-adic valuation exactly two. Removing the lower row strips a common root without changing its valuation because the 25 and 11 multipliers are units at the allowed primes. The two exclusive labels consequently cannot inhabit the same root. The guard for \(V_C^-\) also applies to \(V_d^-\), since \(\Phi_6(x)\mid\Phi_6(x^{275})\) and \(C=275d\).

For the literal signed period, put \(\epsilon=3+\sqrt{10}\) and \(w=\epsilon^{30gd}\). The relation \(w+w^{-1}=1\) gives order six at an allowed prime. Since \(v_2(30gd)=7\) and \(v_3(30gd)=3\), the Pell unit has order valuations \(8,4\). In the inert case its norm gives \(\epsilon^{p+1}=-1\), so \(v_2(p+1)=7\) and \(81\mid p+1\). In the split case \(81\mid p-1\); all prime factors of \(g\) are too small to occur there. For odd-order \(\alpha\ne1\) in the norm-one torus, take its unique odd-order square root \(\beta\); \(\theta-2=(\beta-\beta^{-1})^2\) is a nonsquare in the residue field, since the nonzero \(\beta-\beta^{-1}\) changes sign under conjugation. This establishes the square-symbol implication used below. The unit-depth comparisons then follow by LTE with exponents prime to \(p\).

### Exact test on the signed period

Use the literal \(E,S\), \(g=\gcd(E,S)\), \(C=S/(657g)\), \(d=C/275\), and \(\gamma=(3+\sqrt{10})^{10}\). Write \(V_d^-=\gamma^{3gd}+\gamma^{-3gd}-1\) and
\[
\Delta=\gcd(V_d^-,N_{25d}/N_d,N_{11d}/N_d)
\]
for this cut’s raw defect. For **every rational prime \(p\)**, membership \(p\mid\Delta\) is equivalent to all of the following.

1. \(p\mid V_d^-\).
2. \(p\) splits completely in \(L=\mathbb Q(\alpha_1,\alpha_2,\sqrt{10})\), where \(\alpha_i+\alpha_i^{-1}\) are the two roots of \(F(T)=T^2+356T+49284\).
3. The two different reciprocal branches can be assigned orders \(9\cdot5^a r\) and \(9\cdot11s\), respectively, with \(a\in\{1,2\}\) and \(r,s\mid d\).

The literal period guard excludes \(2,3,5,11,23\) and the primes of \(C\). Two exclusive spectral orders force the traces to split, since a Frobenius exchange preserves reciprocal order. On the inert Pell branch, the minus condition gives \(p\equiv127\bmod256\) and \(p\equiv-1\bmod81\). The two eligible odd-order reciprocals would both be in the norm-one torus, making both \(\theta_i-2\) nonsquares. Their product is \(50000\), whose symbol is \((5/p)=-1\) on that branch. Hence Pell splits. Then \(p\equiv1\bmod81\), and the two eligible reciprocals split as well. The asserted orders are exactly the two exclusive cyclotomic labels, proving the reverse implication.

For a supplied split prime put \(A=\gcd(225d,p-1)\), \(B=\gcd(99d,p-1)\), \(K=\gcd(9d,p-1)\). If \(Z_n\) is the set of trace roots with \(D_n(T)=2\), the exact permitted sets are
\[
X=Z_A\setminus(Z_{A/3}\cup Z_K),\qquad
Y=Z_B\setminus(Z_{B/3}\cup Z_K).
\]
They must contain different roots. One can implement this without extracting either root. In \(\mathbb F_p[T]/F\), the indicator of \(Z_n\) is \(I_n=1-(D_n(T)-2)^{p-1}\). Multiply the indicator of \(X\) by the indicator of \(Y\) evaluated at \(-356-T\), and test for a nonzero result.

**Once the period and match pass**, for every \(k\ge1\),
\[
p^k\mid\Delta\iff
\begin{cases}
D_{p-1}(78960998)-2\equiv0\pmod{p^{2k}},\\
D_{p-1}(T)-2=0\quad\text{in }(\mathbb Z/p^{2k})[T]/F.
\end{cases}
\]
On each exclusive branch, the cubic factor has depth \(v_p(\alpha_i^{p-1}-1)\) by factoring off its unit denominator and applying LTE with prime-to-\(p\) exponents. Likewise \(v_p(V_d^-)=v_p(\gamma^{p-1}-1)\), using \(w^3+1=w(w+1)V_d^-\) for \(w=\gamma^{3gd}\). The identity \(D_n(\alpha+\alpha^{-1})-2=(\alpha^n-1)^2/\alpha^n\) gives the factor of two. The two simple trace roots split the quadratic ring over \(\mathbb Z_p\), so the second test reads both branches at once. The spectral support and depth reads now use exponents bounded by \(p-1\). The literal signed-period read remains required.

The native controls reproduce the distinction:

| \(p\) | Marginal fifth/eleventh power sets | Exact \(25d\)/\(11d\) sets |
|---:|---|---|
| \(8566145281\) | first / first | empty / empty |
| \(67763063787851521\) | second / empty | empty / second |

Both have native minus depth one. The second retains a genuine \(11d\) branch and has no complementary \(25d\) branch.

### Discriminants, disjointness, and the comparison limit

For \(\delta^2=-11\), the trace discriminant is \(-11\cdot80^2\). The reciprocal radicands are \(160(88\mp89\delta)\), with product \(800^2\cdot3795\). The resultant of the two reciprocal quadratics is \((\theta_1-\theta_2)^2\), so the reciprocal quartic discriminant has square class \(3795\). At the two primes above 23, \(\delta\equiv\pm9\), and the radicands have odd valuations at opposite primes. This gives two independent reciprocal flips over \(\mathbb Q(\delta)\). Trace exchange swaps the flips, giving \(D_4\), whose commutator is the simultaneous flip. The quadratic classes of the reciprocal splitting field are therefore \(-11,3795,-345\). Adjoining \(\sqrt{10}\) doubles the degree. The maximal abelian subfield of \(L\) is generated by classes \(-11,3795,10\).

Put \(M=256\cdot81\cdot55\), \(B=L(\mu_M)\), \(B'=L(\mu_{55M})\). Both rational cyclotomic intersections with \(L\) are exactly \(\mathbb Q(\sqrt{-11},\sqrt{10})\). A quadratic class containing the \(3795\) generator ramifies at 23, which neither conductor contains. Conversely the quadratic Gauss sum at 11 gives \(\sqrt{-11}\), and \(\sqrt2=\zeta_8+\zeta_8^{-1}\) together with the Gauss sum at 5 gives \(\sqrt{10}\). Thus \([B':B]=55\), with 40 lifts having \(v_5(p-1)=v_{11}(p-1)=1\). Odd Kummer independence gives degree \(55^3\) over both \(B\) and \(B'\), proving disjointness from this cyclotomic extension over \(B\). The resulting **raw** marginal, matched, and strict counts are \(189,109,80\) out of \(3025\). [Chebotarev density theorem, Theorem 7.2.2](https://www.math.ucla.edu/~sharifi/notes/algnum-ch07.html)

**Obstruction to upgrading those counts.** Let \(T_0/\mathbb Q\) be any finite Galois field containing \(L\), and let \(U\) be any nonempty conjugacy-stable set in \(\operatorname{Gal}(T_0/\mathbb Q)\) fixing \(L\). This can include any fixed finite collection of the old physical and spectral symbols. Choose an odd prime \(\ell\) unramified in \(T_0\) and prime to \([T_0:\mathbb Q]180gC\). Within the \(U\)-class with \(p\equiv1+\ell\bmod\ell^2\), there are positive relative Dirichlet density families with either behavior:

- Both spectral \(\ell\)-symbols are trivial and the Pell \(\ell\)-symbol is nontrivial. The fraction is \((\ell-1)/\ell^3\). Then \(p\nmid V_d^-\), since \(\ell\mid\operatorname{ord}_p(3+\sqrt{10})\) and \(\ell\nmid180gd\).
- The Pell \(\ell\)-symbol is trivial and at least one spectral \(\ell\)-symbol is nontrivial. The fraction is \((\ell^2-1)/\ell^3\). The Pell order passes this particular \(\ell\)-cap, while the spectral order cap \(9C\) fails at a root.

For the required disjointness, \(\mathbb Q(\mu_{\ell^2})\) is totally ramified at \(\ell\) by Eisenstein after translating the cyclotomic polynomial by 1. Its intersection with the unramified \(T_0\) is therefore rational. Every old Frobenius element has the prescribed cyclotomic lift. Over \(L(\mu_{\ell^2})\) the three odd radical classes have rank three. That rank persists over \(T_0(\mu_{\ell^2})\) by norm descent through a degree dividing \([T_0:L]\), prime to \(\ell\). Each old lift fixes the units and \(\mu_\ell\), so its \(\ell^3\) radical lifts realize all three symbol choices. The predicates above are invariant under conjugation, including the exchange of the spectral branches. Since \(v_\ell(p-1)=1\), the symbols detect the exact presence of \(\ell\) in the respective orders. [Chebotarev density theorem, Theorem 7.2.2](https://www.math.ucla.edu/~sharifi/notes/algnum-ch07.html)

This establishes the limit of any finite Frobenius comparison, including one that incorporates finitely many physical symbol conditions. It gives no symbol distribution after conditioning on \(p\mid V_d^-\). The degree-eight index and complete-support product retain their previous scope. No practical unit proof, whole-stock crossing result, \(G_9\) evaluation, or \(H_B\) evaluation follows. The original nine positives, 47 negatives, and literal \(e=73\) protection replayed unchanged.


### Independence of the actual units

Let \(\alpha_i+\alpha_i^{-1}=-178\pm40\sqrt{-11}\), let \(\epsilon=3+\sqrt{10}\), and let \(L=\mathbb Q(\alpha_1,\alpha_2,\epsilon)\). For every odd prime \(q\) and every abelian extension \(M/L\),
\[
\alpha_1^a\alpha_2^b\epsilon^c\in M^{\times q}
\quad\Longrightarrow\quad q\mid a,b,c.
\]
Consequently, for every odd \(n\), adjoining the three \(n\)-th roots over such an \(M\) containing \(\mu_n\) gives degree \(n^3\). The result survives a further finite extension of degree a power of two.

The proof uses the fixed trace values. A \(q\)-th root of \(\alpha_1\) in \(L\) descends by norm and Bézout to a unit \(z\) in \(\mathbb Q(\alpha_1)\), since the relative degree is four. The reciprocal flip gives \(zz'=1\), so \(t=z+z^{-1}\) is integral in \(\mathbb Q(\sqrt{-11})\) and \(D_q(t)=-178+40\sqrt{-11}\). For \(q\ge11\), \(|z|<5/3\) at the outer embedding, whence
\[
|\operatorname{Im}t|<16/15<\sqrt{11}/2.
\]
This is below the smallest nonzero imaginary part of an integer in that field. For \(q=3,5,7\), the exact finite box \(t=(a+b\sqrt{-11})/2\), \(|a|\le16\), \(1\le|b|\le4\), \(a\equiv b\bmod2\), has no solution. The other trace follows by conjugation. A root of \(\epsilon\) similarly descends to a positive norm-\(-1\) unit in \(\mathbb Q(\sqrt{10})\). Its trace lies strictly between 0 and 1 for \(q\ge5\). For \(q=3\) it would have trace 1 and generate \(\mathbb Q(\sqrt5)\).

The separate reciprocal flips now force the three exponent divisibilities over \(L\). To see why abelian base change preserves them, take any non-\(q\)-power \(A\) in \(L\). A proper factor of \(X^q-A\) of degree \(k<q\) would give an element of \(L\) whose \(q\)-th power is \(A^k\), a contradiction by Bézout. A root thus generates a degree-\(q\) field. If that field lay in an abelian extension of \(L\), it would be normal and would contain \(\zeta_q\). The maximal abelian subfield of \(L/\mathbb Q\) is multiquadratic, with square classes generated by \(-11,3795,10\). It contains no primitive odd prime root of unity. Thus \(1<[L(\zeta_q):L]\mid q-1\), which cannot divide \(q\).

