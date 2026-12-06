**A single new inert prime can close the whole coarse escape family only if its clock divides a specified modulus and its odd valuation is fixed before the first available lift.** This gives an exact criterion. In particular, every new prime with a nonzero first lifting coefficient leaves infinitely many actual escapes.

Keep the previous native anchor \((j_*,n_*)\), with \(p=199\), \(q=6367\), and \(S=157081129293072600000\). Let \(\mathcal E\) be the addresses \(n=n_*+St\), \(t\ge0\), with both old valuations even. Let \(\mathcal E_2\) be the subset where both valuations are exactly two. These addresses retain the literal fixed-\(w_1\) panel.

### Exact closure criterion

Put \(T=pqS\) and \(n_e=n_*+475pS\), the previous exact-two escape. For a new prime \(r\equiv3\pmod4\), write \(m_r=\operatorname{ord}_r(\beta)\), \(s_r=v_r(\beta^{m_r}-1)\) in the quadratic algebra, and \(w_r=v_r(V(j_*,n_e))\). The primes \(3,7,11,23,31,4799\) already have a unit value of \(V\) at \(n_e\). For every other new inert prime,
\[
\boxed{\quad
r\text{ excludes every address in }\mathcal E
\iff r\text{ excludes every address in }\mathcal E_2
\iff m_r\mid2T,\quad w_r\text{ odd},\quad w_r<s_r .
\quad}
\]
Thus a covering prime must have \(s_r\ge2\). Whether any such exceptional prime meets all three conditions remains open.

The original \(t\)-digit must be divisible by \(p\), so write \(t=pk\). The exact-two conditions are
\[
k\not\equiv187\pmod p,\qquad
k\equiv475\pmod q,\qquad
k\not\equiv475+2101q\pmod{q^2}.
\]
The full family \(\mathcal E\) also satisfies \(k\equiv475\pmod q\), hence \(n\equiv n_e\pmod T\). In the original \(t\)-progression, \(\mathcal E_2\) has density \((p-1)(q-1)/(p^2q^2)\), and \(\mathcal E\) has density \(1/1273600\). The latter follows from the independent geometric lifts at \(p,q\), which start at valuations two and one, respectively.

For the order restriction, let \(Z\) be the squared normalized Pell coordinate. Its clock in \(k\) has order \(e=m_r/\gcd(m_r,2pS)\), and the root polynomial is
\[
P(Z)=Z^4+356Z^3+49286Z^2+356Z+1.
\]
If \(p\mid e\) or \(q^2\mid e\), the freely varying allowed digits in \(\mathcal E_2\) give at least \(p-1\) or \(q-1\) distinct states. A quartic cannot vanish on them all. Otherwise \(e=q^b f\) with \(b\in\{0,1\}\) and \(\gcd(f,pq)=1\). The projection of \(\mathcal E_2\) is a multiplicative coset of order \(f\). Degree rules out \(f>4\). Reduction modulo \(Z^f-c\) leaves a unit coefficient \(356\) for \(f=3,4\); for \(f=2\), it forces \(c=-1\) and leaves the unit constant \(-222^2\). Thus \(f=1\), which gives \(m_r\mid2T\).

For the valuation restriction, when \(m_r\mid2T\), the whole family lies in the same \(r\)-adic state through depth \(s_r\). If \(w_r<s_r\), its valuation is fixed. Otherwise, the actual cylinder \(n=n_e+p^2q^2S\,k\) preserves both old valuations at exactly two and leaves the new \(r\)-digits free. All relevant roots of \(P\) are simple: with \(U=Z+Z^{-1}\), the quadratic \(P(Z)/Z^2=U^2+356U+49284\) has discriminant \(-70400\) and values \(50000,48576\) at \(U=\pm2\). Their prime support is already accounted for. The unit derivative and binomial lifting then give exact valuation \(s_r\) or \(s_r+1\), whichever is even.

### Actual new-prime control

The prime \(619\) excludes \(n_e\) itself, where \(V\equiv323\cdot619\pmod{619^2}\). Its relative clock has order \(31\), with exactly one root in the actual coset. It therefore excludes exactly \(619/19220\) of either \(\mathcal E\) or \(\mathcal E_2\) by natural density, about \(3.22\%\).

The actual address
\[
n=n_e+604\cdot31p^2q^2S
 =4721701193362306456054040509085710960
\]
has all three valuations exactly two, with residues \(182p^2,687q^2,565\cdot619^2\) modulo the respective cubes. It retains the earlier fixed-\(w_1\) panel. This is parity passage at the three primes. Rational \(w_1\) remains unresolved.

The original \(j=99\) odd and even \(199\) controls, the oriented integer-offset control, the nine positives, 47 negatives, and \(e=73\) all replayed. The checkout stayed at `21ca85cc4eb2058ea165ceedabeb60425532a54d`.


