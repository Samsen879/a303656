# A fixed original D=13 quartic transfer obstruction

The fixed plus divisor \(d\), the \(v_3(a)=0\) branch, the original \(3-2i\) orientation, and ordinary height are used throughout. The three anchors replay as follows.

| \(U\bmod 2^{32}\) | \(U\bmod 13^4\) | Placement of 73 | \(\left(\frac{a/5301533}{5301533}\right)\) |
|---:|---:|---|---:|
| 3368738971 | 19040 | \(b\) | \(-1\) |
| 3247669595 | 16133 | \(b\) | \(+1\) |
| 993846107 | 8609 | \(a\) | \(+1\) |

Each anchor passes exactly rows \(73,1181,29,5501,53\), both heads, all 42 inert checks, and the original integer Gaussian identities. Write \(P=956353\) and \(Q=5301533\). All three have \(P\mid b\) and \(Q\mid a\).

### Complementary transfer

For two anchors \(a_i,a_j\), consider
\[
a=a_i r,\qquad a^\#=a_j\tau^2/r,\qquad r,\tau\in\mathbb Q_{>0}.
\]
The exact height window for \(a\), when both points must have ordinary height, is
\[
[L,H]\cap[\tau^2a_i a_j/H,\ \tau^2a_i a_j/L].
\]
In particular, overlap requires \(L^2\le \tau^2a_i a_j\le H^2\). On this fixture \(H<3L\) and \(Q>3P\), so the marker-only multipliers \(P,1/Q,P/Q\) cannot preserve height on both sides. More general rational multipliers can compensate for the change in height.

For \(v_{13}(a)=1\), the original orientation is \(a/13\equiv10\pmod{13}\). If the first member has this orientation, the mirror has it exactly when \(\tau^2\equiv1\bmod13\), for a \(13\)-adic unit \(\tau\). The stronger trace test is exact as well. On the original orientation,
\[
26(U(a_i r)-U(a_i))=(r^2-1)(169a_i^2-b_i^2/r^2)
\]
has a unit second factor at 13. Thus fixing the first trace modulo \(13^k\) is equivalent to \(r\equiv1\bmod13^{k+1}\). The mirror then retains its own trace modulo \(13^k\) exactly when \(\tau^2\equiv1\bmod13^{k+1}\).

For the large-row test, let \(p\in\{P,Q\}\), let \(s=v_p(a_i)=v_p(a_j)\), and set \(\hat a_i=a_i/p^s\), \(\hat a_j=a_j/p^s\). Here \(v_p(A)=1\) for \(A=ab\). If both transfers are integer divisors of \(A\), their placements must both be \(t=s+v_p(\tau)\in\{0,1\}\). Take \(\eta=\tau/p^{v_p(\tau)}\). In \(26U=169a^2+b^2+R\), the surviving unit modulo \(p\) is \(h=13a\) for \(t=0\) and \(h=b\) for \(t=1\). Consequently
\[
hh^\#=C_p\eta^{2\epsilon},\qquad
(C_p,\epsilon)=
\begin{cases}
(13^2\hat a_i\hat a_j,1)&t=0,\\
((A/p)^2/(\hat a_i\hat a_j),-1)&t=1 .
\end{cases}
\]
All terms in this equation are read modulo \(p\). Let \(S_p\) contain the nonzero squares among \(26-R,-26-R\). The two base rows are compatible in the unit variable precisely when
\[
C_p^2\eta^{4\epsilon}\in S_pS_p.
\]
Necessity follows by multiplying the two squared readings. For sufficiency at this local level, choose a square root of the first factor in the product and use \(hh^\#/h\) for the second unit.

At \(Q\), both elements of \(S_Q=\{2732063,2732115\}\) are nonquartic squares. Their three products are quartic. This forces \(\left(\frac{\hat a_i\hat a_j}{Q}\right)=+1\), independently of the placement and of the rational multiplier. The exact numbers of compatible \(\eta\bmod p\) are the same in either placement.

| Trace pair modulo \(13^4\) | \(P\) | \(Q\) |
|---|---:|---:|
| \(19040,16133\) | 4 | 0 |
| \(19040,8609\) | 8 | 0 |
| \(16133,8609\) | 4 | 12 |

At \(\tau=1\), each pair fails the simultaneous base test at **both** large primes. Conversely, the \(16133,8609\) pair has a sharp rational control at \(Q\). Both reconstructed points obey exact height, the Gaussian identities over \(\mathbb Q\), the original orientation congruence, both heads, all 42 inert checks, the five small rows and the exact \(Q^2\) row. Their \(U\bmod Q^2\) are \(4923321635779\) and \(24400088269646\). Both divisor pairs have nontrivial denominators. This identifies the remaining integer condition for that transfer.


Run `python3 -I -B paired_check.py` for a verified replay of both Euler/quartic moduli, three actual integer anchors and the rational control. The local obstruction only concerns paired complementary transfers from the stated classes, and the rational positive is not an integer witness. This note treats no global six-row exclusion.
