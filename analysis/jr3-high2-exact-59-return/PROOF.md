# Three fixed inert witnesses on the high-2-part native returns

Use \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(n_j=70u_j^2+4=42v_j^2+32\), \(j\ge0\).
Write \(R_s(j)=n_j-s\). For an actual integer modulus \(M\), set
\(k=\operatorname{ord}_M(T)\), the full matrix order. An inert prime
here means a rational prime congruent to 3 modulo 4.

**Theorem.** A full return \(T^j=I\bmod M\) has simultaneously
\[
 v_{211}(R_2(j))=v_{97843}(R_6(j))=v_{59}(R_{10}(j))=1
\]
at some \(j\) if and only if
\[
 \boxed{\gcd(k,29\cdot53\cdot709)=1.}
\]
There is no restriction on \(v_2(k)\). The successful indices can be
chosen on one infinite progression with \(16\mid j\). The same
progression forces a second inert prime at an odd depth in
\(R_{10}(j)\): its odd part is \(1\bmod4\) while 59 has odd depth.
That second prime and its exact depth can be fixed after choosing
one actual index.

## 1. Complete roots and the three forbidden order factors

With \(\lambda=4+\sqrt{15}\) and \(Y=\lambda^{2j+1}\) the native identity
is \(R_s(j)=18-s+7(Y+Y^{-1})\). This follows from squaring
\(5u_j+\sqrt{15}v_j\) of norm 10, whose initial square is \(10\lambda\).
The matrix \(T\) represents multiplication by \(\lambda\) in the
indicated Pell coordinates. Modulo an odd prime in the table, a split
coordinate has reciprocal conjugate and the nonsplit coordinate is
a field element of norm one. In either case \(j\mapsto Y\) is
injective modulo the order of \(\lambda^2\). Thus there are at most
two root addresses in a scalar period.

| Shift | Inert prime | Full order | Scalar period | Complete roots | Forbidden factor |
|---:|---:|---:|---:|---|---:|
| 2 | 211 | 212 | 106 | 56, 49 | 53 |
| 6 | 97843 | 48921 | 48921 | 48645, 275 | 709 |
| 10 | 59 | 58 | 29 | 11, 17 | 29 |

The replay checks the full orders by testing the bounds and their
quotients by prime divisors. It checks \(T^{106}=-I\bmod211\) and
\(T^{29}=-I\bmod59\), and both root addresses in each row by direct
matrix powers. The degree-two identity proves completeness.
Both roots of each row are nonzero modulo that row's forbidden
factor: the pairs are \((3,49)\), \((433,275)\), and \((11,17)\),
respectively. If that factor divides \(k\), the full return has
index zero modulo the factor, so the row misses even modulo the
witness prime. This proves necessity without an assumed choice
of lift digit or of root orientation.

## 2. A common exact lift with arbitrary 2-part

Suppose the three forbidden factors are absent from \(k\).
Impose the literal congruences
\[
\begin{split}
 &j=0\bmod k,\qquad j=0\bmod16,\\
 &j=56\bmod106,\quad j=0\bmod211,\\
 &j=48645\bmod48921,\quad j=0\bmod97843,\\
 &j=11\bmod29,\quad j=0\bmod59 .
\end{split}
\]
For the three scalar periods their gcds with \(k\) divide 2, 69,
and 1, respectively; \(56\) is even and \(48645=69\cdot705\).
The only nontrivial common factor among the additional congruence
moduli is 2 between 16 and 106, and their residues agree there.
All witness-prime digit residues are zero, so their overlaps
with \(k\), if any, are also compatible. Generalized CRT gives
one progression \(J+Lt\), \(t\ge0\), where \(J\) is the least
nonnegative solution and
\[
 L=\operatorname{lcm}(k,16,106\cdot211,48921\cdot97843,29\cdot59).
\]
Since one prescribed residue is nonzero, \(J>0\).

The direct prime-square controls are:

| Shift | Witness prime \(p\) | Test index on its two congruences | \(R_s(j)/p\bmod p\) |
|---:|---:|---:|---:|
| 2 | 211 | 10550 | 92 |
| 6 | 97843 | 4759572735 | 47538 |
| 10 | 59 | 649 | 20 |

In every row twice the product of the scalar period and the
witness prime is a full matrix period modulo the witness prime
squared. The common step \(L\) contains it in every row.
For 97843 the period \(48921\cdot97843\) already suffices.
The replay directly checks that \(T^L\) is the full identity
modulo each witness prime squared for the native fixtures.
The listed units give exact depth one throughout the progression.

At \(16\mid j\), \(T^{16}=I\bmod64\) and the original residual
\(R_{10}(0)=64\) imply \(R_{10}(j)=64\bmod256\). The exact dyadic
valuation is six and the odd part is \(1\bmod4\), so its
odd-depth inert primes occur in an even number. Since 59 has
depth one, at least one more occurs. The second prime is
distinct from 211 and 97843 because the shift differences
are 8 and 4. Once it and its odd depth \(b\) are taken at an
actual index, adjoining the full matrix period modulo its
\((b+1)\)-st power to the step keeps all the conditions.

## 3. Prime-power growth and a high-2 infinite family

Full orders of coprime modulus factors combine by least common
multiple. For an odd prime \(r\ne3,5,29,53,709\), put
\(n=r-(15/r)\) and let \(d\) be \(n\) with all factors \(29,53,709\)
removed. Then \(r\) can occur to **arbitrary** exponent in the
modulus precisely when \(T^d=I\bmod r\). Indeed \(n\) bounds the
base order by the split or nonsplit norm-one group, and a
prime-power lift can introduce only \(r\) itself as a new
factor. Powers of 2, 3, and 5 are unrestricted, since their
base orders are \(2,3,10\) and their lifts introduce only the
respective prime. At \(r=29,53,709\) the exact base orders are
\(30,13,708\); each first lift is nontrivial, so the second
power introduces its forbidden prime. Thus these three primes
can occur as modulus factors to exponent at most one. In
particular, a factor 29 in the actual modulus differs from
a factor 29 in the return order.

A new infinite family retaining the high-2 part is
\[
 M=2^a\,29^\epsilon53^\eta709^\theta
    \,23^{e_1}67^{e_2}107^{e_3}139^{e_4}479^{e_5},
 \quad a\ge0,\quad \epsilon,\eta,\theta\in\{0,1\},\quad e_i\ge1 .
\]
The base orders at the five growth primes are
\(24,33,54,140,239\). Their first lifts are nontrivial and no lift
can introduce a forbidden prime. For \(a\ge2\) the exact dyadic
order is \(2^{\max(2,a-2)}\): \(T^2\ne I\bmod4\), \(T^4-I\)
has exact matrix valuation 4, and repeated squaring increases
that depth by one. Hence the full return order has unbounded
2-part on the displayed family.

At the constructed common indices all six former shift-6 seeds
\(23,59,67,107,139,479\) are silent for shift 6. Five are modulus
factors so their shift-6 residual is 68 modulo the prime.
At 59 the shift-10 witness makes the shift-6 residual 4 modulo
59. There is, however, a sharp incompatibility with the
**original six-prime modulus family** containing 59: its order
always contains 29 because \(\operatorname{ord}_{59}(T)=58\).
The new family drops 59 as a modulus factor while keeping it
as the prescribed shift-10 prime.

## 4. Actual high-2 controls

With \(a=8\), a single factor 29, and all five remaining exponents
one, the modulus, order and common return are
\[
 M_+=81503206160128,\qquad k_+=159001920,\qquad
 J_+=4669603627193223830496000 .
\]
The replay verifies full matrix return and exact prime-square
digits at \(211,97843,59\) on that same index. It also checks
\(R_{10}(J_+)=64\bmod256\), which forces the extra inert
prime at odd depth. A second positive fixture uses \(a=19\),
mixed exponents, and the first powers of all of 29, 53, and 709.

For a countercontrol adjoin one more factor 29 to \(M_+\), so
that the 29-factor of the modulus is \(29^2\). The exact
full order becomes \(29k_+=4611055680\) at
\(M_-=2363592978643712\). Neither 59 root can occur at any
complete return, since the full order is divisible by 29.
At the actual return \(J_-=53749474676110427417280\),
the 211 and 97843 depths remain exactly one, \(R_{10}=5\bmod59\),
and \(R_{10}=64\bmod256\). This isolates the 29-clock obstruction
to the selected witness. The possibility of another shift-10
witness at that order is separate.

Run `python3 -I -B -O replay.py` for the exact controls, or
`python3 -I -B -O replay.py PRIME EXPONENT` for the prime-power rule.

Read-only sources and pins:
- Pinned draft #3544 for the original 211 and 59 witnesses. https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
- Prior 59 and parity proof and replay, JR10_dyadic_inert_full_returns.zip, SHA-256 cf05aea7f70abd55a8446d2e19c0a76bafea4e84375457f53e999b0f2f605735.
- Prior 97843 and 211 order proof and replay, JR3_97843_sharp_full_order_class.zip, SHA-256 d0c750a0f09dff3e155a7357978849eedd598559dab0e9f445e871a0a1dc2363.
