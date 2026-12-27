# CORE-X74 — Two independent Gaussian replies

Write \(N(z)=z\bar z\). A legal shift at \(m\) is \(3^c+5^d\le m\), with \(c,d\ge0\). This note extends the witness-policy comparison in [#3901](https://github.com/Samsen879/a303656/pull/3901) to two disjoint sets of strict predecessors.

## Pure product with an arbitrary integral scalar

Take distinct odd Gaussian norms \(R,S>1\), with \(R<S\), and put \(n=2RS+20\). Allow a first predecessor \(R+B\) for any shift \(B\le R/2\) and a second \(S+D\) for any shift \(D\le S/2\). For the menu bound below assume \(S>3R/2\), so these two sets are disjoint. Both sets are nonempty if \(R\ge4\), and all their elements are strictly between 1 and \(n\). A valid pair of replies uses shifts \(B,D\) and independently chosen \(z,w\) with \(N(z)=R\) and \(N(w)=S\). Representatives can be signed, since absolute coordinate values give the original nonnegative witnesses.

For any nonzero scalar \(\alpha\in\mathbb Z[i]\), the product \(\alpha z'w'\), where either input may be conjugated, has norm \(N(\alpha)RS\). For \(RS>18\) a legal match requires \(N(\alpha)\in\{1,2\}\): each shift is at least 2. The first would require the odd shift \(RS+20\). The second would require 20, which is 4 modulo 8 and 2 modulo 3. A shift that is 4 modulo 8 has \(c\) odd and \(d\) even, hence is 1 modulo 3. Thus neither match exists. The obstruction holds even if the scalar is selected after seeing both witnesses.

## Bilinear map menu

Pick disjoint sets of \(s\) odd rational primes with explicit Gaussian factors of norm \(p\), and write \(P,Q\) for their products, ordered so \(P<Q\). Set \(R=P^h,\ S=Q^h\) for sufficiently large \(h\). The witness sets \(X,Y\) contain \(K=(h+1)^s\) points each, obtained by splitting each exponent \(h\) between the two conjugate prime factors independently. The factors are nonassociate and Gaussian factorization is unique, so all \(K\) choices give distinct points on each circle. As in #3901, arbitrarily many such primes are available by taking an odd prime factor of \(x^2+1\) with \(x\) an even multiple of all previously chosen primes. There are independent legal replies in \(X\times Y\) at every pair of allowed predecessors. An adversary can fix a single pair in advance and return its first coordinate at every first predecessor and its second at every second predecessor.

Let \(M\) count the legal parent exponent pairs. Let the procedure use a menu of \(T\) distinct maps of the form
\[
F(z,w)=\alpha z'w'+\beta z'+\gamma w'+\delta,\qquad
  \alpha,\beta,\gamma,\delta\in\mathbb Z[i],\quad\alpha\ne0,
\]
where \(z'\) is \(z\) or \(\bar z\) and \(w'\) is \(w\) or \(\bar w\), fixed for each map. Coefficients may depend arbitrarily on \(n\) and on the predecessor indices. The procedure may adaptively select predecessors, maps and parent exponents. Success on all replies requires
\[
 T(2M+2)\ \ge\ K .
\]

To prove the bound, fix a map and then \(w\). As a function of \(z'\) it has the form \(A(w)z'+C(w)\), with \(A(w)=\alpha w'+\beta\) and \(C(w)=\gamma w'+\delta\). If both coefficients are nonzero, each parent shift \(L\) gives a line in the \(z'\)-plane through the equation
\[
2\operatorname{Re}(A(w)z'\overline{C(w)})
=n-L-N(A(w))R-N(C(w)).
\]
The line meets the circle in at most two points, including when the tested parent residual is zero. If \(C\) is not identically zero, at most two second replies are exceptional (one root each of \(A\) and \(C\)). Hence at most \((2M+2)K\) pairs can succeed.

If \(C\) is identically zero and \(\beta\ne0\), fix a shift and use \(R N(\alpha w'+\beta)=n-L\). Expansion gives a line in the second circle, so there are at most \(2MK\) successful pairs. If \(C\) and \(\beta\) vanish, the pure product calculation excludes all pairs. The union bound over maps proves the claim. Since \(\log n\asymp h\) and \(M=O((\log n)^2)\), this forces \(T=\Omega((\log n)^{s-2})\) with \(P,Q\) fixed. This concerns the two specified predecessor families and menus of these maps. It leaves unrestricted predecessor choice and coordinate-dependent rational divisions open.

## Direct representation on the even-exponent subfamily

For every even \(h\), put \(t=(PQ)^{h/2}\). Then
\[
 n=(t+3)^2+(t-3)^2+3^0+5^0.
\]
The identity covers every \(n=2t^2+20\) with \(t\ge0\) by taking absolute coordinate values. The child-reply obstruction therefore persists for an infinite subfamily whose targets have explicit representations independent of the children. As an arithmetic check, \(P=5\cdot13,\ Q=17\cdot29,\ h=2\) yield \(R=4225,\ S=243049,\ t=32045,\ n=2053764070\). Exact exponent enumeration at this instance gives 278 legal shifts and confirms that neither \(20\) nor \(RS+20\) is among them.
