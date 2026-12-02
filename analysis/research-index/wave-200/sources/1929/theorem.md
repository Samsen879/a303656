**The divided quotients have a genuine cross-rectangle pair lower bound on the \(v_7=2\) cell.** For a fixed positive fraction of the native cross-label pairs, the number of simultaneous true two-square hits is \(\asymp Y/\log X\), uniformly in the original short-window endpoints. Summing gives a mixed moment of order \((\log X)^3\) on the cell. This proves an uncentered mixed term. Its coefficient relative to the product of the two means remains unresolved.

The useful change to the #1819 argument is that the Gaussian construction can keep **all inert primes** once the target is \(b_2\). Their exponents have no allocation choices in a Gaussian representation. The split-direction sieve alone gives the bounded multiplicity needed to count distinct targets. This avoids a large-inert-prime deletion on the divided window. [Native rectangles and split-direction sieve, #1819](https://github.com/Samsen879/a303656/pull/1819/files)

## Statement

Keep the preceding selected rectangles with \(c\equiv0\bmod1176\) and \(d\equiv8,3536\bmod10584\), respectively. Set \(L=\log X\), \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\), and
\[
 C=I\cap\{n\equiv r\bmod216,\ n\equiv341\bmod343\},\qquad r=71,179.
\]
For selected labels \(s,t\) from the two rectangles define
\[
 M(s,t)=\sum_{n\in C} b_2((n-s)/49)\,b_2((n-t)/49).
\]
For \(\gg L^4\) cross pairs, uniformly over both slices and all the specified windows,
\[
 M(s,t)\asymp Y/L.
\]
Both original remainders have \(v_7=2\) on \(C\). If \(U,V\) are the two selected Boolean hit counts, then
\[
 \mathbb E_C UV\asymp L^3.
\]

## Proof

**The actual quotient and the Gaussian construction.** Write \(J=(t-s)/196\), \(M_0=1512\), \(R=\sqrt{X/49}\). The native phases give \(J\equiv0\bmod M_0\). Work with the literal quotient interval \(((x-s)/49,(x+Y-s)/49]\). Seek
\[
 au+bv=J,\qquad
 m=(u+a)^2+(v+b)^2,\qquad m-4J=(u-a)^2+(v-b)^2.
 \tag{1}
\]
Require \(a,b\in[R/16,R/8]\), \((a,J)=1\), and the following fixed residues.
\[
 a\equiv7^{-1}\pmod{216},\quad a\equiv1\pmod7,\quad
 b\equiv0\pmod{M_0},\quad
 v\equiv7^{-1}y_r\pmod{216},\quad v\equiv0\pmod7,
\]
where \(y_{71}=54\), \(y_{179}=0\). Equation (1) forces \(u\equiv0\bmod M_0\). It follows that \(n=s+49m\) is in the required physical residue class, with \(m\equiv m-4J\equiv1\bmod7\).

For fixed \(a,b\), put \(S=a^2+b^2\). On the increasing branch in \(v\),
\[
 m=S+2J+\frac{J^2}{S}+
       \frac S{a^2}\left(v-\frac{Jb}{S}\right)^2.
\]
Substituting the two quotient endpoints gives a \(v\)-interval of length \(\asymp Y/R\), because \(J=o(R^2)\) and both endpoints are at scale \(R^2\). The derivatives of the two \(v\)-endpoints with respect to \(b\) are uniformly \(O(1)\), by differentiating this expression on the branch where \(v-Jb/S\asymp R\). Cut the \(b\)-interval into pieces of width a sufficiently small constant times \(Y/R\). Intersect the corresponding \(v\)-intervals on each piece. This produces \(O(X/Y)\) disjoint inner rectangles of total area \(\gg Y\), all inside the original open-left, closed-right window.

**Uniform split-direction sieve.** Restrict to pairs with \(\sum_{p\mid J}1/p\le C_0\), for a sufficiently large fixed \(C_0\). These form a fixed positive fraction of the cross pairs. For \(p\le L\) outside the fixed divisors of \(196\cdot3\), fix the other three exponents. Then \(p\mid t-s\) fixes at most one class in the remaining \(c/1176\) coordinate modulo \(\operatorname{ord}_p(3^{1176})\gg\log p\). Its mean contribution is \(O(1/(p\log p)+1/(pL))\), summable over primes. For \(p>L\), the reciprocal sum is \(O(1/\log L)\) by \(|J|\le X\). Markov gives the asserted positive fraction.

For each split prime \(p\le z=X^\delta\), choose \(i_p^2=-1\bmod p\). On the two axes forbid
\[
 u+a=i_p(v+b),\qquad u-a=i_p(v-b)\pmod p.
\]
If \(p\nmid a\), the forbidden equations are \((b+i_pa)(v\pm i_pa)=J\). Their union has size \(2(p-1)\) when \(p\nmid J\), and \(3p-2\) when \(p\mid J\), among \(p^2\) states. If \(p\mid a\), the assumption \((a,J)=1\) gives the state space \(b\ne0,\ v=J/b,\ u\) free. Exactly two \(u\)-values are forbidden for each \(b\), so the forbidden proportion is \(2/p\). The product of surviving proportions is \(\asymp_{C_0}1/\log z\), and its ratios on subintervals satisfy the dimension-one sieve condition by Mertens in \(1\bmod4\).

Here is the shared-modulus check for the actual rectangles. For a squarefree sieve divisor \(d\), write \(g=(a,d)\), \(q=ag\). A compatible address \((b_0,u_0,v_0)\bmod M_0d\) requires
\[
 b\equiv b_0,\quad v\equiv v_0\pmod{M_0d},\qquad
 bv\equiv J-au_0\pmod q .
\]
The right side is a unit modulo \(q\). The congruence enforces both the integer equation and the additional \(u\)-read at \(g\). The \(u\)-read at the coprime part is already ensured by address compatibility.

Complete the two interval progressions modulo \(q\). The frequencies that are multiples of \(a\) on both axes contribute
\[
 \frac{\phi(a)}{a^2}\frac{g}{\phi(g)}\,N_bN_v,
\]
where \(N_b,N_v\) are the two exact progression lengths. Indeed, summing those frequencies projects onto \(b,v\bmod g\), leaving \(\phi(q)/\phi(g)\) compatible unit roots. For all other frequencies, the Weil–Estermann bound gives an error \(O_\epsilon(R^{1/2+\epsilon}d^2)\) per address. To see the dependence on the shared factor, the geometric progression transforms have total absolute mass \(O(q\log(2a))\), since the step \(M_0d/g\) is a unit modulo \(a\). On an axis whose frequency is not a multiple of \(a\), the mass with the additional factor \(\sqrt{(k,q)}\) is \(O(q\sqrt g\,\tau(a)\log(2a))\), by grouping modulo \(a\) and using \((k,q)\le g(k,a)\). Inserting these two bounds into the completed sum gives the stated error. There are at most \(d^2\) compatible local addresses, and the main factor \(g/\phi(g)\) gives exactly the denominator \(p(p-1)\) at \(p\mid a\). [Completion and lower-sieve inputs used in #1819](https://github.com/Samsen879/a303656/pull/1819/files)

Use lower sieve weights of level \(D=X^{1/100}\), with \(\delta>0\) small enough for the dimension-one lower fundamental lemma. The total error is \(O_\epsilon(R^{3/2+\epsilon}D^5 X/Y)=o(Y/L)\). The main term gives \(\gg Y/L\) surviving representations. In this step the sum of \(\phi(a)/a\) over the fixed class with \((a,J)=1\) is \(\gg R\). For example, expand its divisor weights, whose prime factors are \(-1\) at \(p\mid J\) and \(-1/p\) otherwise. The main product stays positive by the reciprocal cap on \(J\), and the progression endpoint error is \(O(\tau(J)\log R)=o(R)\).

**Actual Boolean lower and upper bounds.** In \(\mathbb Z[i]\), each inert prime has a unique allocation in a Gaussian integer of prescribed norm. Each small split prime also has a unique allocation after the direction veto. There are \(O_\delta(1)\) prime factors above \(z\), counted with multiplicity, so the remaining allocations and units give \(O_\delta(1)\) ordered representation pairs per target. Equation (1) is recoverable from the ordered representations. The lower sieve therefore gives \(\gg Y/L\) **distinct true targets**.

For the upper bound, write each true quotient as its inert square times an integer with no inert factors. For inert roots \(d_1,d_2\le X^{1/100}\), their square congruences give at most one progression modulo \(M_0[d_1,d_2]^2\). The two-root Selberg upper sieve on that progression costs \(O_{C_0}(L^{-1})\), with the omitted primes dividing \([d_1,d_2]\) paid by \(\prod_{p\mid[d_1,d_2]}(1+O(1/p))\). Summation converges by the squared lcm denominator. At support \(X^{1/100}\) the endpoint errors are \(O(X^{6/100})\) after summing the square assignments. Larger inert roots cost \(O(YX^{-1/100}+\sqrt X)\) by direct square-multiple counting on either axis. This proves \(M(s,t)\ll_{C_0} Y/L\). For all pairs, the same upper proof retains the factor \(\prod_{p\mid J}(1+O(1/p))\). Its mean is bounded by the shared-order divisor expansion from the preceding moment proof. The resulting aggregate upper bound, and the positive-fraction lower bound, give \(\mathbb E_C UV\asymp L^3\).

The product of the two first moments is also of order \(L^3\). The bounds here do not compare the coefficients at that scale, so they do not settle the sign of the centered mixed term or improve the global zero bound.

## Exact native controls

The first control uses the shared \(343\)-phase of the theorem. It constructs simultaneous actual norms on both slices, with exact \(v_7=2\) for both remainders. It also uses the \(17\mid a\), \(17\nmid J\) branch. The second block enumerates that branch and the two other local sieve cases. The finite norm witnesses check the arithmetic identities; their heights are separate from the asymptotic rectangle quantifiers.

Run `python3 -I -B check.py`. Exact finite controls include actual paired square witnesses on both slices. Independent review of shared-modulus completion, lower sieve and asymptotics remains pending. Depends on context #1819, #1917 and #1927.
