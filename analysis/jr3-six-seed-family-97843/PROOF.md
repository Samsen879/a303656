# One tailored shift-6 prime for the entire six-seed-silent return family

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(n_j=70u_j^2+4=42v_j^2+32\), \(j\ge0\).
Write \(R_s(j)=n_j-s\) for \(s=2,6,10\). An inert prime means a
rational prime congruent to 3 modulo 4. Fix the actual family
\[
 M=23^{e_1}59^{e_2}67^{e_3}107^{e_4}139^{e_5}479^{e_6},
 \qquad e_i\ge1.
\]

**Theorem.** For every such \(M\) there is a nonempty progression of
actual indices \(j\ge0\) on which \(T^j=I\bmod M\),
\(v_{211}(R_2(j))=1\), \(v_{97843}(R_6(j))=1\), and
\(R_{10}(j)\) has an inert prime at a finite odd depth.
At any chosen index in this progression the last prime and its exact
odd valuation can be held fixed by restricting to a further progression.
No bound on the six exponents is used.

## 1. Exact original order and a common phase

Put \(S=\{23,59,67,107,139,479\}\) and
\(K_0=576381960=2^3\,3^3\,5\,7\,11\,29\,239\).
The base full orders modulo the six primes are respectively
\(24,58,33,54,140,239\); these are checked by matrix powers at the
bound and at its quotients by its prime divisors. If \(o\) is the base
order at \(p\), write \(T^o=\left(\begin{smallmatrix}x&3y\\5y&x\end{smallmatrix}\right)\).
Modulo \(p^2\) the coefficients \(x\) are 1 and the respective values
of \(y/p\bmod p\) are \(10,43,34,40,90,226\).
Thus \(T^o=I+pU\bmod p^2\) with \(U\not\equiv0\bmod p\) in each case.
Binomial lifting gives exact order \(o\,p^{e-1}\) modulo \(p^e\):
each raise to \(p\) increases the first nonzero matrix depth by one,
and raising to a power prime to \(p\) preserves it. Since the six primes
are all coprime to \(K_0\), CRT gives the literal full order
\[
 k(M)=K_0\prod_{i=1}^6 p_i^{e_i-1}.
\]
In particular all six old shift-6 primes miss at every full return:
there \(R_6(j)=68\bmod p_i\).

Fix \(C=178928=\operatorname{lcm}(16,106,211)\) and \(E=167112\).
The one phase \(j=E\bmod C\) imposes
\(j=8\bmod16,\ j=56\bmod106,\ j=0\bmod211\).
It is compatible with \(j=0\bmod k(M)\) since \(\gcd(C,k(M))=8\)
and \(8\mid E\). The replay checks \(T^C=I\bmod211^2\) and
\(R_2(E)=92\cdot211\bmod211^2\), implementing the known 211 seed.
Also \(T^{16}=I\bmod64\), and \(R_{10}(8)=192\bmod256\), so the
phase gives \(R_{10}(j)=192\bmod256\) everywhere. Its exact
2-adic valuation is six and its odd part is \(3\bmod4\).
A positive integer with odd part \(3\bmod4\) has at least one
odd-depth inert prime. This uses the actual residual at the same index.

## 2. Exact uniform contract for a fixed shift-6 prime

The following tests are necessary and sufficient for an individual
inert prime \(p\) to witness shift 6 for every choice of exponents
while keeping the preceding full return and common phase.

First discard \(p\in S\), since all those residuals equal 68 modulo \(p\).
Also discard 211, since the shift-2 seed gives \(R_6(j)=-4\bmod211\).
Among the remaining inert divisors of \(Ck(M)\), 3 and 7 cannot divide
\(70u_j^2-2\). The prime 11 would require \(v_j^2=2\bmod11\), impossible.
The prime 239 would require \((35/239)=1\), whereas \(35^{119}= -1\bmod239\).
This disposes of every inert prime that could divide the locked step.
In the rest of the test we therefore have \(p\nmid Ck(M)\) for every \(M\).

Set \(\lambda=4+\sqrt{15}\) and use the split or nonsplit norm-one
group modulo \(p\). Multiplication by \(\lambda\) represents \(T\).
If \(q\) is its full order, the scalar period is \(h=q/\gcd(q,2)\):
\(\lambda^h\) is \(\pm1\). In one split coordinate, or in the
nonsplit field, the original identity is
\[
 R_6(j)=12+7(Y+Y^{-1}),\qquad Y=\lambda^{2j+1}.
\]
It follows by squaring \(5u_j+\sqrt{15}\,v_j\), whose norm is 10
and whose initial square is \(10\lambda\). The map
\(a\bmod h\mapsto \lambda^{2a+1}\) is injective. The possible
root addresses \(a\bmod h\) therefore come from the two reciprocal
roots of \(7Y^2+12Y+7=0\), and are related by \(a\mapsto-1-a\).
They are simple at the eligible inert primes, whose characteristics
avoid 2, 7, and 13.

Form the two fixed divisors of \(h\)
\[
 g_\infty=\gcd(h,K_0)\prod_{r\in S}r^{v_r(h)},
 \qquad d=\gcd(h,C).
\]
Among the root addresses, an admissible one must satisfy
\[
 a=0\bmod g_\infty,\qquad a=E\bmod d .
\]
The first condition pays all powers that can ever enter the return
order. Indeed one can choose exponents in the original family large
enough that \(\gcd(k(M),h)=g_\infty\). Thus necessity follows by
considering that finite actual modulus. Conversely these two
conditions and the already checked compatibility of \(0\bmod k(M)\)
and \(E\bmod C\) give all three congruences by generalized CRT
for every \(M\). This retains the actual phase and does not replace
it by an abstract scalar return.

There is also an exact depth test on each admissible address.
Write \(\lambda^h=x_h+y_h\sqrt{15}\), \(w=v_p(y_h)\), and
\(b=v_p(R_6(a))\) using any nonnegative representative of the address.
If \(b<w\), the depth is frozen at \(b\) on the whole address.
Otherwise every exact depth at least \(w\) is available even with
the locked common phase and full return. Thus an admissible address
works precisely when \(b<w\) and \(b\) is odd, or \(b\ge w\).

To see the lift, \(\lambda^{2h}\) is 1 plus \(p^w\) times a unit:
\(x_h^2-15y_h^2=1\) gives \(x_h=\pm1\bmod p^{2w}\).
The step \(L_0=\operatorname{lcm}(k(M),C,h)\) is coprime to \(p\).
For indices \(j,j'\) on the address differing by \(L_0(t-t')\),
binomial lifting and the difference identity
\[
 R_6(j)-R_6(j')=7(Y_j-Y_{j'})(1-(Y_jY_{j'})^{-1})
\]
give exact valuation \(w+v_p(t-t')\). The last factor is a unit by
simplicity of the root. This holds in either type of quadratic
coordinate. When the initial residual is divisible by \(p^w\),
its normalized values are consequently a permutation modulo
each \(p^a\), proving the depth assertion. When the depth is
less than \(w\), it is the same at every index with the scalar
address. Thus passage from the unconditioned address to the actual
common return introduces no concealed lifting assumption.

As an exact clock obstruction, \(h/g_\infty\) cannot divide either
3 or 4 for a universal witness. On a saturated return
\(\delta=\lambda^{2j}\) then has order \(1,2,3\), or \(4\). Order 1
gives \(R_6=68\), order 2 gives \(-44\) modulo \(p\), and order 4
requires \(p\mid 12^2+14^2\cdot15=3084=4\cdot3\cdot257\).
None yields an eligible inert prime. For order 3 one has
\(Y^3=\lambda^3\). The trace of \(Y\) would be \(-12/7\), so the
cubic trace identity requires \(p\mid7^3\cdot488-36
=167348=4\cdot17\cdot23\cdot107\). Its inert primes are in the
silent panel. This exclusion covers arbitrarily high powers of
the six growth primes in the candidate clock.

## 3. A shared-factor witness that satisfies the contract

The prime \(p=97843\) is \(3\bmod4\), and its exact full and
scalar orders are both
\[
 h=48921=3\cdot23\cdot709 .
\]
In this case \(g_\infty=69\), \(d=1\), and \(h/g_\infty=709\).
The two root addresses for shift 6 are \(48645\) and \(275\).
The first equals \(69\cdot705\), so its shared 23 factor remains
compatible for arbitrary powers of 23. The reflected address
275 already fails modulo 3, even for the base modulus.
Direct matrix powers at the two addresses verify that both are
roots. The degree-two identity in Section 2 proves completeness.

Impose \(j=48645\bmod48921\) and \(j=0\bmod97843\).
The test address \(4759572735\) satisfies both and gives
\[
 R_6(4759572735)=47538\cdot97843\bmod97843^2 .
\]
The full matrix \(T^{48921\cdot97843}\) is the identity
modulo \(97843^2\), so the depth is exactly one throughout that
congruence class. All arithmetic is checked by binary matrix
powers and primality trial division of the named fixtures only.

For each actual \(M\) take the least nonnegative CRT solution \(J\)
of
\[
 j=0\bmod k(M),\qquad j=E\bmod C,\qquad
 j=48645\bmod48921,\qquad j=0\bmod97843 .
\]
Its period is \(L=\operatorname{lcm}(k(M),C,48921\cdot97843)\).
The gcd of \(k(M)\) with 48921 is 3 or 69, both dividing the
chosen address. The address modulus 48921 is coprime to \(C\),
and 97843 is coprime to all the other moduli. Consequently the
CRT always works. Every index \(J+Lt\), \(t\ge0\), has both
promised depth-one valuations and the shift-10 parity.
The inert prime supplied for shift 10 differs from 211 and 97843
because the shift differences are 8 and 4. Once it is selected
at any index, include its full period at one digit above its exact
odd depth in the step. All three conditions then persist together.

## Replay and scope

For the base modulus \(647722139473\) the replay gives
\(J=2328235269612160403880\) and \(L=20568495762599306805360\).
It verifies both full matrix returns, the exact shift-2 and shift-6
digits, and shift-10 parity at that common index. A second fixture
uses exponents \((2,3,4,2,3,2)\). The proof, rather than these
finite fixtures, supplies the arbitrary-exponent quantifier.

Run `python3 -I -B -O replay.py` for the fixed fixtures, or
`python3 -I -B -O replay.py 2 3 4 2 3 2` for one chosen tuple
in the listed prime order. The result concerns the three selected
hard shifts on this six-prime family with the specified common phase.
It leaves arbitrary native return moduli and the full original
label menu outside its scope.

Read-only sources:
- Pinned draft #3544, be1f46a91f2638798c0e97daebaa39e7cb7453cb, for the native 211 seed. https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
- Pinned draft #3569, d60451eee997c05a936afb636c46af5f9a0eefb5, for the separate cofinal native return tower. https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md
