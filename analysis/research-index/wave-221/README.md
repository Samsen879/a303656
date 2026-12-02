# A303656 independent audit · Wave 221

[Scope and dependency graph](scope.json) · [Source map](source-map.json) · [Receipts](receipt-index.json)

This annex audits the three follow-ups supplied inline against the preserved #2051 proof and the SHA-pinned protected fixture. It independently recreates the numerical prime scan, the 110 normalized resultant rows, and the primitive trace carries. The #2051 source replay also passes protected H91 9/47/e73.

## Numerical panel and blocking carries

Through **\(p\le65{,}000\)** there are 1,599 eligible inert primes off \(S\) after the discriminant test. The only Pell–Wieferich prime is 191. Its two square-character pairs are \((+,-),(-,-)\), ruling out both norm-torus branches before the frozen-address filter. The separate \(1439\) control gives a genuine valuation-one row at \(205\) and a valuation-two repair at \(1010400\). The inherited #2051 finite check excludes all inert step divisors.

For an actual root address, the Pell point agrees modulo \(p^h\) with the unique Teichmüller lift \(\tau\) satisfying \(\tau^m=1\), \(m=p-(250/p)\). Indeed, its \(m\)-th power agrees with 1 to that precision, and the order equation has unit derivative. Local norms and derivatives are interpreted in the unramified torus, componentwise in the split case. The root lift \(\beta\) of \(W\) is simple, and the order equation at \(\tau\) is simple, so
\[
v_p(W(\tau))=v_p(\tau-\beta)=v_p(\beta^m-1).
\]
A carry below \(h\) is constant on that branch; it blocks exactly when odd. The signs of \(X,Z\) change the lift to \(\pm\beta^{\pm1}\), preserving the valuation since \(m\) is even.

For the smallest blocker, all tested smaller primes are nonblocking. Ascending digits gives at least \(\prod_{\ell^a\parallel d_p}L(\ell,a)\) distinct passing prefix residues. A flexible row either excludes one first digit or fixes a first digit and excludes one second digit. This yields the stated lower bound even when \(a=1\). Subsequent rows preserve it. There are at most eight blocking addresses, or four for odd \(d_p\). Thus the prefix test works when the product beats \(b_p\); the case \(d_p=1\) supplies no such freedom.

The conditional union bound also checks out. Fix all prime coordinates through \(Q\). At later primes, sample the permitted digits as specified, and use **uniform unused digits on constant or already-blocked branches**. Arbitrary deterministic choices on an already-blocked branch would not justify the stated unconditional cylinder bound. Given past choices, each required \(\ell^a\)-cylinder has probability at most \(1/L(\ell,a)\). Iterating the conditional bounds over the period factors and summing over blocking addresses gives the proposed tail criterion. Its strict inequality has not been established for this orbit. Even that criterion would give profinite feasibility only.

## Resultant normalization and projected-order coverage

Put \(g=\gcd(E,S)=\gcd(2E,S)=600836544\), \(N=S/g\), and \(j=\operatorname{ord}_p(\gamma^{2E})\) at a period-one prime. Then \(j\mid N\) and \(\operatorname{ord}_p(\gamma)\mid gj\). For \(j=2k+1\), write \(C_j=\sum_{i=-k}^kT^i\) as an integer polynomial in \(\xi=T+T^{-1}\). The identity
\[
(2-\xi)C_j^2=2-D_j(\xi)
\]
follows by squaring \((T-1)C_j=T^{k+1}-T^{-k}\). In the quadratic trace ring \(\xi^2+356\xi+49284=0\), \(\operatorname{Norm}(2-\xi)=50000\), hence \(R_j=|\operatorname{Norm}(C_j)|\) exactly. The independent implementation uses the central-sum recurrence and verifies the polynomial identity with a separate trace doubling computation. The trace roots have modulus 222; each \(T\) and its inverse has modulus below 223. This gives \(R_j\le j^2\,223^{j-1}\).

After removing prime factors of \(110S\), the test \(\gcd(M_j,X_{gj}-1,Z_{gj},W(Z_E))\) is exact for the remaining period-one candidates with projected order dividing \(j\). The order reads give \(\gamma^{gj}=1\), hence \(\gamma^S=1\) and \((\gamma^{2E})^j=1\); the \(W(Z_E)\) read enforces the actual address. The converse uses the norm factor and \(\operatorname{ord}_p(\gamma)\mid gj\). The separately verified inactive inert step primes justify removing them in the inert-cover application.

The check covers **110 projected orders with no numerical prime cutoff**: 95 prime-power divisors and 43 divisors at most 128, with overlap. All final gcds are 1; 29 pre-address gcds are nontrivial and the largest resultant is 139,692 bits. At \(j=103\), the pre-address candidate 823 really has a norm root at exponent 64 but the frozen value is \(283\bmod823\). At the \(5483\) address of period 2741 the transferred order bound \(\Lambda=j\gcd(Sd,2(E+Sr))\) gives a genuine carry of one with lift depth one, so it is repairable. This projected-order result and the numerical 65,000 scan answer separate questions.

## Arbitrary nonsplit orders and primitive trace carries

For any odd \(q\mid j\), \(v_q(D)=v_q(j)+v_q(E)\) for \(D=\operatorname{ord}_p(\gamma)\). Since \(\gamma=(3+\sqrt{10})^{10}\) and \(3+\sqrt{10}\) has order dividing \(2(p-\chi)\), \(v_q(p-\chi)\) is at least this sum plus \(\mathbf1_{q=5}\). The literal valuations and \(\gcd(E,N)=99\) give the stated inflated congruence. If \(11\mid j\) on the nonsplit torus, \(p\equiv-1\bmod11\) forces \((-11/p)=(p/11)=-1\), excluding activity **regardless of the other factors of \(j\)**. On the split side, an active such order requires \(p\equiv1\bmod121\). The norm \(-1\) also gives \(v_2(D)=v_2(p+1)\) in the nonsplit case, excluding \(p\equiv-1\bmod128\) at period one. If \(5\mid j\), the inflated congruence forces \((5/p)=1\), giving the stated modulo-8 restrictions. The literal nonsplit control 967 has \(D=968,j=11\) and frozen \(W\equiv849\bmod967\).

For \(j>1\) odd, the trace branch at a primitive root has unit derivative. Lift \(F(x)=x^2+356x+49284\) by modular Newton, and evaluate \(D_j\) by companion-matrix powering. At the associated torus lift \(\beta\),
\[
2-D_j(x_*)=-\frac{(\beta^j-1)^2}{\beta^j}.
\]
Proper-order cyclotomic factors are units because \(p\nmid j\) and the residual order is exactly \(j\). Thus reading modulo \(p^{2h}\) detects an odd primitive carry below \(h\) without expanding a resultant. At the actual composite-order control \(p=20493839,\ j=157\cdot65267,\ t=146563283902348\), the residue \(20370391p^2\bmod p^3\) gives \(b=h=1\), while the literal valuation is 2. Equality \(b=h\) is outside the constant-plateau case.

Run `python3 -B check.py --full` for the pinned #2051 replay and the independent annex. Unrestricted composite orders, the infinite carry tail, a profinite completion and a literal tenth positive remain open. Historical priority scopes, H91 9/47/e73, the #1529/#1629 global bounds and literal \(C,T\) status are unchanged.
