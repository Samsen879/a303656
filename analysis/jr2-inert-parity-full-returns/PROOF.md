# A second odd inert divisor of the original shift-2 residual

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(R(j)=n_j-2=70u_j^2+2=42v_j^2+30\).
Let \(k=\operatorname{ord}_M(T)\) for an actual modulus \(M\), so the original
return condition is exactly \(k\mid j\). An inert prime here means \(p\equiv3\bmod4\).

## Theorem

Suppose \(3\nmid k\). Let \(P\) be a finite set of inert primes other than 3.
For \(p\in P\), write \(q_p=\operatorname{ord}_p(T)\), \(a_p=v_3(q_p)\),
\(m_p=q_p/3^{a_p}\) and \(d_p=m_p/\gcd(m_p,2)\). Set \(c_p=1\) if \(d_p>1\)
and \(c_p=2\) otherwise. If
\[
 \sum_{\substack{p\in P\\a_p\ge4}}\frac{c_p}{3^{a_p-1}}<1,
\]
there is an actual full return \(j\) with \(v_3(R(j))=1\) and an inert
prime \(q\notin P\cup\{3\}\) with \(v_q(R(j))\) finite and odd. The two
exact depths can be fixed on one infinite progression of full returns.
In particular, this applies to an arbitrary finite set of primes with
\(a_p\le3\), together with up to thirteen additional primes of arbitrary
orders. For \(A=\operatorname{lcm}(k,(m_p)_{p\in P})\) and
\(a=\max(\{1\}\cup\{a_p:p\in P\})\), the first witness can be chosen with
\(0<j<A3^a\). When every \(a_p\le3\) it can be chosen with \(j\le2A\).

The hypothesis includes \(M=2^\alpha5^\beta\) for arbitrary nonnegative
exponents. Modulo 2 the base order divides 2 and modulo 5 it divides 10.
At \(p^b\) the order divides the base order times \(p^{b-1}\) by binomial
lifting. These observations give the full return order condition via CRT.
The argument works for every actual \(M\) with \(3\nmid k\), with no bound on
the number of other prime factors of \(k\).

## Proof of the unconditional parity trigger

Modulo 8, \(T^4=I\) and the first coordinates for \(j=0,1,2,3\) are
\(1,7,7,1\). Thus \(u_j^2=1\bmod16\) and \(R(j)=8\bmod32\) for every \(j\).
The positive odd integer \(R(j)/8\) is \(1\bmod4\), so the number of inert
primes appearing to odd depth is even.

Modulo 27 the top row of \(T^3\) is \((1,0)\). Consequently the first three
values \(R(j)\bmod27\) give the complete pattern \(18,3,18\). This is depth
one when \(j=1\bmod3\) and depth two on the other two classes. In particular,
a return order divisible by 3 cannot use the depth-one prime-3 trigger.

Use the original indices \(j\equiv0\bmod A,\ j\equiv1\bmod3\). They give
the full return and the prime 3 at exact depth one. The parity of \(R(j)/8\)
requires a second inert prime at odd depth at each such index. It remains
to avoid primes in the prescribed finite set.

## Exact exclusion through three powers of 3

The prime 7 never divides \(R(j)\), so for \(p\in P\) it suffices to consider
\(p\ne7\). Write \(\lambda=4+\sqrt{15}\). The matrix ring representation is
\(\lambda^t=x_t+y_t\sqrt{15}\mapsto
T^t=\left(\begin{smallmatrix}x_t&3y_t\\5y_t&x_t\end{smallmatrix}\right)\).
For each applicable \(p\) it preserves the full order in the split or
nonsplit quadratic algebra. Use the identity
\[
 R(j)=16+7(Y+Y^{-1}),\qquad Y=\lambda^{2j+1}.
\]
It follows by squaring \(5u_j+\sqrt{15}v_j\), whose initial square is
\(10\lambda\) and whose norm is 10. The roots in the variable \(Y\) are
\(\beta=(-8+\sqrt{15})/7\) and \(\beta^{-1}\). They are distinct in a
field coordinate at each \(p\) under consideration. Therefore a hit implies
\(\delta=\lambda^{2j}=\beta/\lambda\) or \(\beta^{-1}/\lambda\) in the
chosen field coordinate. The traces of these two ratios are \(-94/7\)
and \(-34/7\), respectively.

Since \(m_p\mid j\) and \(3\nmid j\), the element \(\delta\) has exact
order \(3^{a_p}\). If \(a_p=0\), then \(Y=\lambda\) and \(R(j)=72\bmod p\),
which cannot vanish here. Otherwise \(\delta^{3^{a_p-1}}\) has order 3
and trace \(-1\). If \(x/d\) denotes a trace, cubing the element updates
the numerator and denominator by
\[
 (x,d)\longmapsto(x^3-3xd^2,d^3).
\]
Start at \((-94,7)\) or \((-34,7)\) and iterate \(a_p-1\) times. A hit
requires \(p\mid x+d\). For the first three values of \(a_p\), the complete
certificates are \(|x+d|=3^e(r^2+s^2)\), as follows.

| Initial trace | \(a_p\) | \(e\) | \(r\) | \(s\) |
|---|---:|---:|---:|---:|
| \(-94/7\) | 1 | 1 | 5 | 2 |
| \(-94/7\) | 2 | 1 | 490 | 179 |
| \(-94/7\) | 3 | 1 | 423788702 | 45015515 |
| \(-34/7\) | 1 | 3 | 1 | 0 |
| \(-34/7\) | 2 | 1 | 85 | 64 |
| \(-34/7\) | 3 | 1 | 3453460 | 1236053 |

All six pairs are primitive. The only possible inert divisor of any
\(|x+d|\) is 3. Thus these primes in \(P\) never hit anywhere on the
chosen progression. No prime-factor completeness assumption is needed.

## Larger orders and the exact remaining finite test

The scalar period \(h_p\) is the order of \(\lambda^2\), which is
\(q_p/\gcd(q_p,2)\). Each of the two roots occupies at most one class
modulo \(h_p\). If both occur, the classes are related by \(j\mapsto-j-1\).
When \(d_p=h_p/3^{a_p}>1\), at most one can be zero modulo \(d_p\).
Consequently on \(j\equiv0\bmod A,\ j\equiv1\bmod3\) the fraction hitting
\(p\) is at most \(c_p/3^{a_p-1}\). These are ordinary finite counts on
\(j=A t\) for \(0\le t<3^a\) within the residue class modulo 3. A union
bound gives a free class under the stated inequality. One can also use
the exact union of the forbidden classes modulo \(3^a\) in place of that
bound. A free class then suffices even when the union bound fails. If
the exact union covers, scalar exclusion on this particular progression
cannot avoid the prescribed primes. The union criterion concerns
divisibility and places no restriction on possible even depths at the hits.

Pick a free class and one of its actual indices \(j\). Then the parity
trigger gives a second inert prime \(q\) outside \(P\cup\{3\}\). If its odd
depth is \(b\), a period divisible by \(A3^a\) and
\(\operatorname{ord}_{q^{b+1}}(T)\) holds both exact valuations and the
complete return on the same progression. The valuation at \(q\) is an
integer valuation of the original positive residual.

## A second trigger that allows arbitrary powers of 3 in the return order

Suppose \(53\nmid k\). For this assertion, let \(P\) be any finite set of
inert primes other than 211 such that \(53\nmid\operatorname{ord}_p(T)\)
for every \(p\in P\). Define
\(D=\operatorname{lcm}(k,3,211,(\operatorname{ord}_p(T))_{p\in P})\). In this
progression choose \(j\equiv0\bmod D\) and \(j\equiv56\bmod106\), possible
because \(\gcd(D,106)\mid2\). The replay verifies directly that
\(T^{106\cdot211}=-I\bmod211^2\) and \(R(10550)=92\cdot211\bmod211^2\), with
\(10550=56\bmod106\) and \(10550=0\bmod211\). Every chosen index therefore
has \(v_{211}(R(j))=1\). At \(p\in P\setminus\{3\}\) the full matrix returns
give \(R(j)=72\bmod p\), a unit. At 3 the depth is two because \(3\mid j\).
The same parity trigger supplies another odd-depth inert prime
\(q\notin P\cup\{211\}\), which can be locked at its actual odd depth.

In particular this works for \(M=2^\alpha3^\beta5^\gamma\) with all
exponents unrestricted and the stated order condition on the forbidden
set. The order modulo 3 divides 3 and the prime-power lifting bound
then supplies the full order restriction at these moduli.

## Controls and limits

On the actual modulus \(496\) the full order is 8. With \(P=\{11,647\}\),
the prime-to-3 synchronization uses \(A=40\) and \(j=40\bmod120\).
At \(j=40\), 3 and 3119 both have depth one and 11 and 647 miss. At
\(j=2800\) on the same progression, 647 has depth one. Its full order
is \(648=8\cdot3^4\), and the sole hit class on the progression is
\(j=46\bmod81\). This is a native obstruction to increasing the
unconditional norm exclusion to \(v_3(q_p)\le4\).

The second trigger control uses the actual modulus 27, of full order 9.
At the full return \(j=2070\), 3 has depth two, 11 misses, and 211 and
223 both have depth one.

Scope is shift 2. Arbitrary forbidden panels, and return orders divisible
by both 3 and 53, remain open under these methods. Neither construction
asserts joint success for shifts 6 or 10. There is no density hypothesis
or Wieferich input in these results.

Run `python3 -I -B -O replay.py` for the integer and matrix certificates.

Related pinned sources, read only:
- The 211 seed also appears in draft #3544 at be1f46a91f2638798c0e97daebaa39e7cb7453cb. https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
- The cofinal native tower in draft #3569 is a different order family. https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md
