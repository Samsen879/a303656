# Factoring-free exclusion of a single unpaid 47 in the shift-10 order

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4=42v_j^2+32\), \(j\ge0\).
Use the original \(R_s(j)=n_j-s\). An inert prime here means
\(p=3\bmod4\). We work on the actual moduli \(29^2 47^2 2^a\),
with the exact-depth witnesses 211 for shift 2 and 97843 for shift 6
retained on the same return.

**Result.** The previously remaining cofactor \(C_{47}\) contains
no eligible prime factor for the single unpaid 47 quotient.
A matrix-order gcd excludes it without factoring it. Applied to
the whole trace integers, the same certificate excludes the
unpaid odd quotients \(29^2,\ 29\cdot47,\ 47^2\) as well.
These statements concern the specified order shapes once the
2-part is absorbed. We do not claim a shift-10 witness on the
double-clock family.

## 1. Original phase, paid order, and the trace integers

The exact matrix order at the actual modulus is
\[
 k_a=2^{\max(4,a-2)}\,3\cdot5\cdot29\cdot47.
\]
At the two square moduli the orders are 870 and 2256, and the
2-part follows by squaring \(T^4\), whose first matrix depth
above the identity is 4. The retained shift-6 address is
\(j=48645\bmod48921\), so \(23\mid j\). The paid odd integer
used below is consequently
\[
 P=3\cdot5\cdot23\cdot29\cdot47=470235 .
\]
The retained shift-2 address is \(j=56\bmod106\). These are
the only two scalar choices on the family: their reciprocal
addresses, 49 and 275, fail the even and the divisible-by-3
requirements respectively. The arguments below need these
phase residues only. The replay also holds their exact
depth-one digits at a native full return.

Let \(p\) be a candidate prime away from 2, 3, 5, 7, 11, and
work in the appropriate split or nonsplit reduction of the
quadratic algebra. Put \(\lambda=4+\sqrt{15}\),
\(Y=\lambda^{2j+1}\), \(\delta=\lambda^{2j}\), and
\(\beta=(-4+\sqrt{-33})/7\). Then
\[
 R_{10}(j)=8+7(Y+Y^{-1}),
 \qquad R_{10}(j)=0\bmod p\ \Longrightarrow\ Y=\beta^{\pm1}.
\]
The notation in the implication is in a finite field containing the
roots. Let \(q_p\) be the full matrix order modulo \(p\) and
\(h_p=q_p/\gcd(q_p,2)\) the order of \(\lambda^2\).
Define the unpaid odd quotient
\[
 m=\frac{(h_p)_{\rm odd}}{\gcd((h_p)_{\rm odd},P)} .
\]
When the 2-part of \(h_p\) divides the actual index, the order
of \(\delta\) divides \(m\). In particular this holds on all
full returns once \(\max(4,a-2)\ge v_2(h_p)\), for any
fixed candidate \(p\).

For positive integers \(d\) set
\[
 K_d=7^d(\lambda^d+\lambda^{-d})-
                \big((7\beta)^d+(7\beta^{-1})^d\big).
\]
These are positive integers. The two traces obey the recurrence
\(a_{j+2}=t a_{j+1}-D a_j\) with parameters \((t,D)=(8,1)\)
and \((-8,49)\) and initial terms \(2,t\). Positivity follows
from the real value \(\lambda>1\) and the complex \(|\beta|=1\).
At a hit with \(\delta^m=1\), \(Y^m=\lambda^m\), so \(p\mid K_m\).
This is a necessary trace condition.

## 2. Direct exclusion of the former cofactor

The exact identity for the integer left in the previous proof is
\[
 K_{47}=64\cdot283\cdot7237\cdot66457\cdot C_{47},\qquad
 C_{47}=790843968091083929481339442454030014478486020801269173501923676517487 .
\]
The identity is checked by the trace recurrences. If a prime \(p\)
of this cofactor had unpaid quotient 47, its full order would
have odd part dividing \(P\cdot47\), since the odd parts of
\(h_p\) and \(q_p\) agree. Also \(q_p\mid p-(15/p)\) because the
characteristic does not divide 30. Its 2-adic order is therefore
at most \(\lfloor\log_2(C_{47}+1)\rfloor=228\).
It would follow that
\(T^{2^{228}P\cdot47}=I\bmod p\).

The actual upper-right entry of this matrix power, modulo \(C_{47}\), is
\[
 746029523413673145036198864199896248207675585237529277094787295758437 .
\]
Its gcd with \(C_{47}\) is 1. This certifies the exclusion of
every factor of the cofactor with the required order, with no
factorization of it. The computation uses binary powers in
\(\mathbb Z/C_{47}\mathbb Z[\sqrt{15}]\).
In particular the result is about the entire unpaid quotient 47.
An index where \(\delta\) has order 47 but the unpaid quotient
is larger would require its corresponding order test.

## 3. General exact clock filter without factoring \(K_m\)

For an odd quotient \(m\), start with \(N=K_m\) after removing
the full prime support of 30. For \(N=1\) there is no candidate.
Otherwise put \(B=\lfloor\log_2(N+1)\rfloor\), \(L=2^B Pm\).
Write \(T^L=\left(\begin{smallmatrix}x&3y\\5y&x\end{smallmatrix}\right)\)
and compute the integer
\[
 G=\gcd(N,x-1,y).
\]
The primes of \(G\) are exactly the primes of \(N\) for which
\(q_p\mid L\). This follows directly from the matrix entries
and \(\gcd(3,5)=1\). All possible candidates with unpaid quotient
\(m\) and absorbed dyadic part are among these factors.

For each prime \(\ell\mid m\), remove from \(G\) the entire prime
support on which \(T^{L/\ell}=I\bmod p\). Compute the gcd using
the matrix entries as before, and repeatedly divide out common
factors until the gcd is 1. Removing just one gcd could leave a
power of the same disallowed prime. Equivalently this step keeps
each valuation of \(G\) unchanged or sets it to zero according
as the reduced matrix power is nonidentity or identity modulo \(p\).

The resulting integer has **exactly** the prime support of
\(N\) with unpaid odd quotient \(m\). Indeed, among \(q_p\mid L\),
requiring \(q_p\nmid L/\ell\) forces
\(v_\ell(q_p)=v_\ell(P)+v_\ell(m)\) for every \(\ell\mid m\).
The other odd exponents are bounded by those of \(P\). The converse
is immediate from the same bounds and from \(q_p\le p+1\).
Hence a final integer 1 certifies an empty class. A nontrivial
integer still requires the inert character, actual scalar
address, and odd-depth tests. This procedure uses the supplied
factorization of the clock label \(m\), never the factorization
of the much larger trace integer \(K_m\).

| Unpaid quotient \(m\) | First order gcd after removing 2, 3, 5 | Final integer |
|---:|---:|---:|
| 1 | 1 | 1 |
| 29 | 13747 | 1 |
| 47 | 283 | 1 |
| 841 | 13747 | 1 |
| 1363 | 3890401 | 1 |
| 2209 | 6251753 | 1 |

In the whole \(K_{47}\) calculation, 283 is the apparent
survivor of the upper order bound. Its actual full order
\(141=3\cdot47\) divides \(P\), so it is eliminated by the
lower order test. It is an authentic root prime outside
the required exact quotient: \(j=42\) is a root, but all
full returns on our actual family are zero modulo 141.
The filter at \(m=53\) instead retains 2543. Its two root
addresses 455 and 816 modulo 1272 miss the required
\(j=56\bmod106\) phase. This is an exact control showing why
a nonempty carrier does not settle compatibility.

## 4. Primitive cyclotomic factors and exact valuations

For a branch with a specified exact residual order \(r\mid m\)
one can reduce the trace integer further. Define
\[
 F(Z)=7\lambda Z^2+8Z+7\lambda^{-1},\qquad
 D_r=\operatorname{Res}_Z(\Phi_r(Z),F(Z)).
\]
The roots of \(F\) are \(\eta_+=\beta/\lambda,\eta_-=\beta^{-1}/\lambda\).
We have
\[
 K_m=\operatorname{Res}_Z(Z^m-1,F(Z))=\prod_{r\mid m}D_r .
\]
The sign in the root formula is positive because \(F\) has
degree two. The \(D_r\) are rational integers: they are algebraic
integers in \(\mathbb Q(\sqrt{15})\), and conjugation replaces
\(F(Z)\) by \(Z^2F(1/Z)\), preserving the product over all primitive
roots of unity. These factors can be computed by exact trace
quotients over divisors, without factoring any \(K_m\).

At \(p\notin\{2,3,5,7,11\}\), let \(t_\epsilon\) be the
finite residue order of \(\eta_\epsilon\) and
\(w_\epsilon=v_p(\eta_\epsilon^{t_\epsilon}-1)\),
with normalized valuation in the unramified extension containing
these elements. They are units there. The valuations \(w_\epsilon\)
are finite because \(\beta\) has nonzero valuation above 7
while \(\lambda\) is a unit, so neither ratio is a root of unity.
The exact valuation formulas are
\[
 v_p(K_m)=\sum_{t_\epsilon\mid m}
             \bigl(w_\epsilon+v_p(m/t_\epsilon)\bigr),
 \qquad
 v_p(D_r)=
 \sum_{\epsilon:\,r=t_\epsilon}w_\epsilon+
 \#\{\epsilon:r=t_\epsilon p^e,\ e\ge1\}.
\]
They follow from the two-root factorization and binomial lifting,
then Möbius inversion of the valuation sum.
When \(r\) is the actual order of \(\delta\) at an eligible prime,
\(p\nmid r\). The prime then divides \(D_r\).
One may apply the exact \(m\)-clock gcd filter separately to each
\(D_r\) with \(r\mid m\) and take the union. Deleting factors just
because they already occur in a smaller \(K_d\) would lose a prime
that has a smaller-order reciprocal target and a different actual
branch. Likewise these cyclotomic valuations do not by themselves
give the depth of \(R_{10}(j)\) on an actual phase.

The replay verifies two inexpensive controls. At 59 the valuation
of \(D_{29}\) and of \(D_{29\cdot59}\) is two. At 283 the
valuations of \(D_{47}\) and \(D_{141}\) are one each.
Both are consistent with contribution by two primitive target
branches with different multiplicity patterns.

## Native control and limits

For \(a=11\) the replay checks the complete return at
\(M=3804710912\), exact order \(10467840\), and
\(j=89851118036806110720\). The depths at 211 and 97843 are
one at this same original index. The checks above exclude the
specified saturated unpaid quotients; they do not discard a
prime which uses an unabsorbed 2-part or a different odd quotient.
General shift-10 existence on the whole double-clock family is
still open in this argument.

Run `python3 -I -B -O replay.py` for the fixed certificates or
`python3 -I -B -O replay.py ODD_QUOTIENT` for the parametric
matrix-order gcd. The first number printed is the order-bound
gcd. The second carries the exact odd-order support. A nontrivial
carrier is a candidate condition, not a witness claim.

Pin and read-only reference:
- Prior double-clock proof, JR3_double_clock_quotient_obstructions.zip,
  SHA-256 a2f7d763b301993fd20937ca4325010cc85249838234de78e80e25df2c29fd1d.
- Pinned draft #3569 for the original complete return tower and its
  cofinal absorption argument. https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md

Published predecessor proof: [#3624](https://github.com/Samsen879/a303656/blob/b9fc2d1dff7228734ef33a0fbe254bd8357ce474/analysis/jr3-double-clock-quotient-obstructions/PROOF.md).
