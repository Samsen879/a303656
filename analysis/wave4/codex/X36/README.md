# CORE-X36 · Short exponent relations and exact split extraction

This extends [#3863](https://github.com/Samsen879/a303656/pull/3863). Write \(R=n-3^c-5^d\), where \(c,d\ge0\) and \(R\ge0\).

## Large divisors supported on short relations

Fix \(A\ge1\) and \(0<\eta\le1\). For \(X\le n\le2X\), put \(Y=\lfloor(\log(2X))^A\rfloor\). Form a set \(S_Y\) consisting of the primes up to \(Y\) and the primes \(p\nmid15\) with
\[
3^u5^v\equiv1\pmod p,\qquad 0<\max(|u|,|v|)\le Y.
\]
Allow unlimited prime powers at each prime of \(S_Y\). At most \(X^{1-\eta/(3A)+o(1)}\) targets have a legal positive residual whose \(S_Y\)-supported part is at least \(R^\eta\). The same bound holds if zero residuals qualify separately.

For each allowed pair \((u,v)\), clear negative exponents to obtain
\[
3^{u_+}5^{v_+}-3^{u_-}5^{v_-}\ne0,
\]
where \(u_+=\max(u,0)\), \(u_-=\max(-u,0)\), and likewise for \(v\). Nonvanishing follows from unique prime factorization. Each difference contributes \(O(Y)\) to the logarithm of the absolute product. The extra primes up to \(Y\) contribute at most \(Y\log Y\). Thus \(\sum_{p\in S_Y}\log p=O(Y^3)\).

Set \(B=\max(2,Y^3)\) and take \(0<\delta<1/(3A)\). The primes up to \(B\) contribute \(O_\delta(B^\delta)\) to \(\sum_{p\in S_Y} p^{-1+\delta}\), by comparison with all integers up to \(B\). The primes above \(B\) number \(O(B/\log B)\), so they contribute \(O(B^\delta/\log B)\). Since \(\delta<1/2\), the Euler product \(\prod_{p\in S_Y}(1-p^{-1+\delta})^{-1}\) is \(\exp(O_\delta(B^\delta))=X^{o(1)}\).

For each fixed legal shift and dyadic range \(T\le R<2T\), count multiples of every \(S_Y\)-supported divisor \(D\ge T^\eta\) up to \(2T\). Their union has size at most
\[
2T\sum_D D^{-1}\le 2T^{1-\eta\delta}\prod_{p\in S_Y}(1-p^{-1+\delta})^{-1}.
\]
There are \(O(\log X)\) ranges and \(O(\log^2 X)\) possible shifts, including those that give zero. Taking \(\delta\) arbitrarily close to \(1/(3A)\) gives the asserted exponent. Equivalently, use \(\delta=(1-(\log\log(2X))^{-1/2})/(3A)\) for sufficiently large \(X\); the preceding estimates are uniform for these \(\delta\).

For every \(0<\eta<\theta\le1\), outside that exceptional set, every legal positive residual and every divisor \(D\mid R\) of size \(D\ge R^\theta\) satisfy
\[
\prod_{p\mid D,\,p\notin S_Y}p^{v_p(D)}>R^{\theta-\eta}.
\]
For split-ideal certificates this applies to the combined modulus, regardless of orientation or target-dependent choice. Primes outside \(S_Y\) exceed \(Y\) and admit no stated short relation. In particular, #3863's primitive targets with \(D=R\) and quotient 1 provide \(\gg X/\log X\) actual targets in its progression, of which all but \(O(X^{1-\eta/(3A)+o(1)})\) require this contribution at every shift admitting such a large modulus. The bound concerns divisors, not representability on its own.

## Exact two-prime extraction throughout a progression

For every sufficiently large \(n\equiv1107\pmod{2652}\), one can choose legal \(c=0,d\ge0\) and a divisor \(D=13^k17^\ell\) with \(13^k,17^\ell\asymp\sqrt{\log n}\), such that \(R\ge n/2\) and the integer quotient \(Q=R/D\) satisfies
\[
Q\equiv1\pmod{884},\qquad 3\nmid Q,\qquad Q\asymp n/\log n .
\]
In particular both split valuations of \(R\) are exact.

Set \(H=\log n/(32\log5)\) and take \(13^k,17^\ell\) to be the largest powers of the respective primes at most \(\sqrt H\), so \(H/221<D\le H\). Direct arithmetic gives \(v_{13}(5^{16}-1)=v_{17}(5^{16}-1)=1\). For either prime \(p\) and \(e\ge1\), the binomial expansion shows \(v_p((5^{16})^{p^j}-1)=j+1\) by induction, so \(5^{16}\) generates the entire subgroup \(1+p\mathbb Z\) modulo \(p^{e+1}\). Since \(n\equiv2\pmod{221}\), the unit \(n-1-D\) belongs to each subgroup. Solve
\[
(5^{16})^j\equiv n-1-D\pmod{13^{k+1}},\qquad
(5^{16})^j\equiv n-1-D\pmod{17^{\ell+1}}.
\]
The exponent classes are modulo \(13^k\) and \(17^\ell\), respectively. CRT gives \(0\le j<D\); set \(d=16j\). Then \(5^d\le\sqrt n\), and \(R\equiv D\pmod{221D}\). Thus \(Q\equiv1\pmod{221}\). Also \(n\equiv3\pmod4\) and both \(D\) and \(R\) are \(1\bmod4\). Since \(n\equiv0\pmod3\) and \(d\) is even, \(R\equiv1\pmod3\). These give the quotient conditions and the size estimates. The local exponent digits can be computed by testing at most \(p\) lifts per digit.

Both prime powers admit square roots of \(-1\), obtained by lifting the roots \(5\bmod13\) and \(4\bmod17\). The Gaussian ideal in #3863 therefore removes these two factors with legal exponents and an exact quotient at every target of the progression. The quotient remains of order \(n/\log n\). Its \(1\bmod4\) condition gives even total multiplicity of inert primes, which still allows two distinct inert primes with odd valuations. There is no resulting all-target norm proof or full-menu counterexample.

The specific least-exponent construction has infinitely many actual targets with a non-norm quotient. Take \(H\) in \([m+1/4,m+3/4]\) for large positive integers \(m\). The chosen \(D\) is constant on each such interval because all thresholds are integer prime-power squares. Impose
\[
n\equiv D+2\pmod{221D},\quad n\equiv3\pmod4,\quad n\equiv0\pmod3,\quad
n\equiv9\pmod{49},\quad n\equiv13\pmod{121}.
\]
These moduli are pairwise coprime and their product is \(O(m)\). The corresponding interval of \(n\) has length exponential in \(m\), so it contains actual positive CRT lifts for all sufficiently large \(m\). The first congruence forces \(j=0\) for the specified construction, while the last two give \(v_7(n-2)=v_{11}(n-2)=1\). As \(D\) is coprime to \(77\), both odd valuations survive in \(Q\). This example controls the selected shift only.
