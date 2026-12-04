# An unconditional shift-10 witness from the full return phase

Fix \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4=42v_j^2+32\), and \(j\ge0\).
For an actual modulus \(M\) write \(k=\operatorname{ord}_M(T)\).
The original full return condition is \(k\mid j\). An inert prime here is
one congruent to 3 modulo 4. All valuations refer to the original
positive residual \(R(j)=n_j-10\).

## 1. An exact phase supplies a prime without a seed

The top coordinate returns to itself modulo 64 after 16 steps, since
\(T^4=I\bmod16\) and \(T^{16}=I\bmod64\). Replacing \(u_j\) by an
integer congruent modulo 64 preserves \(70u_j^2-6\bmod256\). At
\(j=0,8\) the residuals are \(64,192\bmod256\), respectively. Hence
\[
\begin{array}{c|cc}
j\bmod16 & v_2(R(j)) & R(j)/64\bmod4\\ \hline
0 & 6 & 1\\
8 & 6 & 3
\end{array}
\]
Removing any odd square from the odd part preserves both residues.
On \(j=8\bmod16\), an odd number of inert primes occur to odd depth.
For every actual \(M\) with \(v_2(k)\le3\), the congruences \(j=0\bmod k\)
and \(j=8\bmod16\) are compatible. Every such index supplies the
desired odd-depth witness for shift 10. If \(q\) is the selected prime
and its odd depth is \(b\), further restrict the step by
\(\operatorname{ord}_{q^{b+1}}(T)\) to preserve that depth at the complete
original return.

For \(16\mid k\), every return instead has even inert parity. The high
2-part gives a real limit to the seed-free argument. For the actual
modulus \(1905632\) of full order 16, the positive return \(j=16\) has
\[
 R(16)=64(60243580769454^2+193005690942395^2).
\]
At the other extreme, for the actual modulus 496 of full order 8,
\(R(8)=64\cdot187623279681391\). The odd factor is prime and inert.
On that phase there need not be a second inert prime at odd depth.
The replay certifies the prime by the full factorization of \(p-1\)
and a Lucas witness.

## 2. Excluding a finite panel without changing the phase

Let \(P\) be any finite set of forbidden inert primes. Write
\(q_p=\operatorname{ord}_p(T)=2^{a_p}m_p\) with \(m_p\) odd.
Let \(A\) be the least common multiple of the odd part of \(k\) and
all \(m_p\). If \(v_2(k)\le3\), the indices
\(j=8A(2b+1)\), \(b\ge0\), keep the full return and the parity trigger.

In these indices every forbidden prime with \(a_p\le9\) is absent
already modulo \(p\). First \(p=3,7\) is excluded directly by
\(R(j)=1\bmod p\), using \(u_j=1\bmod3\). For the other inert primes
let \(\lambda=4+\sqrt{15}\), \(Y=\lambda^{2j+1}\). The matrix
representation of \(\lambda\) sends \(x+y\sqrt{15}\) to
\(\left(\begin{smallmatrix}x&3y\\5y&x\end{smallmatrix}\right)\).
By squaring the expression \(5u_j+\sqrt{15}v_j\) of norm 10 one obtains
\[
 R(j)=8+7(Y+Y^{-1}).
\]
In the split case one uses either field coordinate, with the other its
reciprocal. For \(a_p\le4\), \(\lambda^{2j}=1\) and the residual is 64
modulo \(p\). For \(a_p=5\), \(\lambda^{2j}=-1\) and the residual is
\(-48\) modulo \(p\).

For \(a_p\ge6\), the prime must be nonsplit in \(\mathbb Q(\sqrt{15})\).
Indeed its split group has order \(p-1\), with \(v_2(p-1)=1\). Its
nonsplit norm-one group has order \(p+1\), so \(p=-1\bmod 2^{a_p}\).
The element \(\delta=\lambda^{2j}\) has order \(2^t\) with \(t=a_p-4\).
If \(R(j)=0\bmod p\), the roots in \(Y\) give
\[
 \delta=\frac{\beta}{\lambda}\ \text{or}\ \frac{\beta^{-1}}{\lambda},
 \qquad \beta=\frac{-4+\sqrt{-33}}7 .
\]
There is no ramification or reduction ambiguity for this argument.
In particular 11, the only inert prime other than 3,7 relevant to
the discriminants or denominator, has split \(\sqrt{15}\) and hence
cannot have \(a_p\ge6\). The corresponding trace of \(\delta\) is
\((-32\pm6\sqrt{-55})/7\). Raising a primitive \(2^t\)-th root to the
\(2^{t-2}\)-th power gives trace zero. The repeated trace update
\((x+y\sqrt{-55})/d \mapsto ((x^2-55y^2-2d^2)+2xy\sqrt{-55})/d^2\)
starts at \((x,y,d)=(-32,-6,7)\). After \(t-2\) updates the integer
norm of the numerator must vanish modulo \(p\).

| \(t\) | Complete factorization of that norm |
|---:|---|
| 2 | \(2^2\cdot751\) |
| 3 | \(2^2\cdot503\cdot4583\) |
| 4 | \(2^2\cdot17^2\cdot1553\cdot47399057\) |
| 5 | \(2^2\cdot31^2\cdot1469057\cdot61769567\cdot20758758751\) |

No prime factor in a row is \(-1\bmod 2^{t+4}\). This proves the
\(a_p\le9\) exclusion for every inert prime and no bound on its size.
The table concerns possible obstructions. It does not provide witness
primes.

There is also an exact finite residue test for larger \(a_p\).
The two possible roots have at most two phase addresses modulo
\(h_p=q_p/2\), the order of \(\lambda^2\). When both occur they are related
by \(j\mapsto-1-j\). Only one address can have even parity since \(h_p\)
is even. After paying \(m_p\mid j\), on the fixed \(j=8\bmod16\) phase at
most a fraction \(2^{-(a_p-5)}\) can hit \(p\). This is an exact upper bound
on integer residue counts on the original progression. In particular,
for any finite \(P\) with
\[
 \sum_{\substack{p\in P\\a_p\ge10}}2^{-(a_p-5)}<1,
\]
a class remains on which every prime in \(P\) is absent. Thus any finite
number of primes with \(a_p\le9\), plus at most 31 others, can be forbidden.
The odd parity then supplies an inert prime outside \(P\), at an actual
finite odd depth. One can replace the union bound by the exact finite
union of hitting classes after CRT. Scalar exclusion on this particular
progression requires a free class in that union.

## 3. A two-witness construction at arbitrarily high 2-depth

Suppose \(29\nmid k\). Let \(P\) be any finite set of inert primes other than
59 such that \(29\nmid\operatorname{ord}_p(T)\) for every \(p\in P\).
Take \(D=\operatorname{lcm}(16,k,59,(\operatorname{ord}_p(T))_{p\in P})\)
and choose \(j=0\bmod D,\ j=11\bmod29\). These CRT conditions are compatible.
The actual fixed seed follows from
\[
 T^{1711}=-I\bmod59^2,\qquad
 R(649)=20\cdot59\bmod59^2,
\]
since \(649=11\bmod29\) and \(649=0\bmod59\). Thus \(v_{59}(R(j))=1\)
while \(R(j)=64\bmod p\) for every \(p\in P\). On \(16\mid j\) the
even inert parity forces a second prime outside \(P\cup\{59\}\). Both
odd depths can then be locked on the same returning progression.
In particular this applies to actual \(M=2^\alpha5^\beta\) for arbitrary
exponents, including arbitrarily high powers of 2. The base return
orders at 2 and 5 divide 2 and 10, and their prime-power lifts introduce
only the same prime. The replay gives exact depth one at 59 and 107 on
the actual return \(j=180304\bmod\operatorname{ord}_{1905632}(T)\).

## 4. Simultaneous hard shifts on the older blocked family

If \(v_2(k)\le3\) and \(\gcd(k,53\cdot239)=1\), solve
\[
 j=0\bmod k,\quad j=8\bmod16,\quad
 j=56\bmod106,\quad j=0\bmod211,\quad
 j=10\bmod239,\quad j=0\bmod479 .
\]
Every overlap is compatible: \(j=56\bmod106\) is even and has no
other common prime with the moduli \(k,16\), and the remaining overlaps
with \(k\) all impose zero at the pertinent prime. The replay checks the
known exact depth-one residues of \(n_j-2\) at 211 and \(n_j-6\) at 479
on these prescribed classes by direct matrix powers. Section 1 supplies
the third odd inert depth for \(n_j-10\) at every index of the same
progression. Its prime must differ from 211 and 479 by the shift
differences. Lock all three exact valuations at the same original index.

This applies in particular to
\(M=59^a283^b419^c971^d\), \(a,b,c,d\ge1\).
The base full orders at those primes divide \(58,282,418,194\),
respectively. Prime-power lifting introduces only odd primes other
than 53 and 239. On every return these four primes are absent from
shift 10 since \(R(j)=64\) modulo each of them.
For \(M=6793157753\), exactly \(k=165792594\), the replay gives the common
index \(995938839669955896\), verifying both seed depths, full matrix
return, and \(R(j)=192\bmod256\). This proves existence of the third
prime there without factoring the enormous integer residual.

This is a theorem for the three selected shifts on the stated family.
Neither the seed-free parity nor the 59 seed settles general
\(16\cdot29\mid k\), and the full original menu is outside scope.
Run `python3 -I -B -O replay.py` offline.

Related read-only sources:
- Draft #3544 at be1f46a91f2638798c0e97daebaa39e7cb7453cb for the native seeds. https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
- Draft #3569 at d60451eee997c05a936afb636c46af5f9a0eefb5 for the distinct cofinal native return tower. https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md
