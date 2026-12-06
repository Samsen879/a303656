**Every finite collection of movable prime-order shells can be bypassed on a protected subprogression.** This holds even if all factors of those shell resultants are available. For the actual order-\(37\) shell, a factorization-free CRT construction bypasses the entire shell while preserving exact valuation two at \(1319\).

### Primitive factors and the orbit test

Write \(m=R+Mk\), \(g=\beta^4\), and let \(X=g^m+g^{-m}\) be the trace. Put \(f(X)=X^2+356X+3284\), so \(f(X)=2000(t+2)\). For an odd prime order \(\ell>5\), let \(\Theta_\ell\) be the trace polynomial defined by
\[
\Theta_\ell(u+u^{-1})=u^{-(\ell-1)/2}\Phi_\ell(u),
\qquad
N_\ell=\operatorname{Res}(f,\Theta_\ell).
\]
A primitive prime ideal factor gives a common trace root in its residue field. At characteristic \(p\ne\ell\), the corresponding roots of \(u^2-Xu+1\) have exact order \(\ell\). A **rational** prime divisor of \(N_\ell\) supplies only a candidate. The trace must occur over \(\mathbb F_p\), its root must lie in the Pell norm-one group, and it must reach the actual protected coset.

The coset test is exact. On any subprogression \(m=m_0+D j\), a proposed norm-one root \(\eta\) is reached precisely when
\[
(\eta g^{-m_0})^{\,T}=1,\qquad T=\operatorname{ord}(g^D\bmod p).
\]
This is membership in the unique subgroup of order \(T\) of the cyclic norm-one group. An odd valuation in the raw integer still requires a separate lift check.

### What the method cannot force from finitely many orders

For an order \(\ell\nmid D\), choose \(B_\ell=\ell^v\) to be the largest power of \(\ell\) at most \(|N_\ell|+1\). Impose \(m\equiv0\pmod{B_\ell}\). This kills the \(\ell\)-primary part of \(g^m\) at **every** candidate prime in that shell: the norm-one group has size \(p\pm1\), and \(p+1\le |N_\ell|+1\). Thus its order cannot be \(\ell\). This sufficient bound needs neither a factorization of \(N_\ell\) nor the individual orders.

For finitely many such \(\ell\), the conditions on \(j\) combine by CRT and leave a positive-density subprogression. For infinitely many, the same construction gives a profinite escape point, by taking the \(\ell\)-adic component of \(j\) to be \(-m_0/D\). A profinite escape need not be a nonnegative integer. Thus primitive-factor existence alone does not settle coverage of the actual indices. The locked orders \(\ell\mid D\) require separate treatment. For example, if \(v_\ell(m_0)<v_\ell(D)\), that valuation cannot change, and an order-\(\ell\) hit requires \(v_\ell(\operatorname{ord}(g\bmod p))=v_\ell(m_0)+1\).

There is also no automatic inert-factor forcing from the shell norm modulo four. Modulo \(2\), \(f(X)=X^2\) and the constant term of the reduced \(\Theta_\ell\) is odd. Hence \(N_\ell\equiv1\pmod4\). This allows inert factors, but does not force one to occur to odd valuation.

### Exact protected controls

Keep \(H=659\cdot1319^2\) and \(k\equiv660370\pmod H\). The earlier \(k=887172806406562\) still has exact valuation one at \(14207\). In the same \(H\)-class, \(k=14905192857\) makes \(37\mid m\) and gives \(t+2\equiv2\bmod14207\). For the **entire** order-\(37\) shell, the bound is \(37^{40}\). One exact escape index is
\[
k=56981341397878606647298434383437740586345940933535068816752953990458974.
\]
Both escapes retain exact valuation two at \(1319\). They do not certify an integer two-square norm.

I reran the complete 47-negative verifier on the unchanged progression. The replay below checks the exact \(e=73\) residue at all three named indices. No GitHub writes or additional workers were used.


Run `python -I -S check.py`. Shell resultants are nonzero because f has no zero on [-2,2], which contains all the trace roots. For ell>5 the potentially exceptional characteristic ell is not a common root: the trace polynomial has only root 2 there, and f(2)=4000. The norm-one subgroup assertion is at unramified primes; p=2,5 cannot supply a primitive order ell>5. These clarifications concern candidate shells, not an integer norm existence claim.
