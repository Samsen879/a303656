# Sharp full-order class for the 211 and 97843 simultaneous witnesses

Use the original \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4=42v_j^2+32\), \(j\ge0\).
Write \(R_s(j)=n_j-s\) and, for any actual integer modulus \(M\ge1\),
let \(k=\operatorname{ord}_M(T)\) denote the full matrix order.
An inert prime here means a rational prime \(p=3\bmod4\).

## The sharp order criterion

A full return can have all three conditions
\[
 v_{211}(R_2(j))=1,\qquad
 v_{97843}(R_6(j))=1,\qquad
 \operatorname{oddpart}(R_{10}(j))=3\bmod4
\]
if and only if
\[
 \boxed{\quad v_2(k)\le3,\qquad 53\nmid k,\qquad 709\nmid k.\quad}
\]
Here the odd part is defined by dividing by the exact power of 2.
The theorem allows both root orientations at the witness primes and
any index with the displayed shift-10 parity. It does not assume
that the index uses the particular CRT prescription in the proof.
The result concerns the two specified primes and the odd-parity
criterion for shift 10. Other inert witnesses and weaker conditions
on shift 10 are outside this equivalence.

Each positive index satisfying the three conditions supplies a
third inert prime at a finite odd depth in the original \(R_{10}(j)\).
That prime is distinct from 211 and 97843 by the shift differences.
Taking a multiple of its full matrix period modulo one power beyond
that depth preserves it together with the two exact depth-one witnesses.

## 1. Necessity and explicit simultaneous construction

For \(\lambda=4+\sqrt{15}\) and \(Y=\lambda^{2j+1}\), squaring the
native expression \(5u_j+\sqrt{15}v_j\) gives
\[
 R_s(j)=18-s+7(Y+Y^{-1}).
\]
Multiplication by \(\lambda\) is the indicated \(T\) on the native
coordinate column. In an applicable finite field, the order of
\(\lambda^2\) is the scalar period, and \(j\) in one full scalar
period maps injectively to \(Y\). Thus a residual has at most two
root addresses in one scalar period. This also applies in a split
coordinate, since the two projections of \(\lambda\) are reciprocals.

The 211 full order is 212 and \(T^{106}=-I\bmod211\).
The complete shift-2 roots modulo 106 are 56 and 49, checked directly
by matrix powers. They reduce to 3 and 49 modulo 53. Thus any
\(53\mid k\) makes a full return unable to use 211 for shift 2.

The 97843 full order is the odd scalar period \(48921=3\cdot23\cdot709\).
The complete shift-6 roots in that period are 48645 and 275, checked
directly and complete by the same degree-two bound. They reduce to
433 and 275 modulo 709. Consequently **every** full return of order
divisible by 709 misses 97843, irrespective of lifting depth.

For the last necessary condition, \(T^{16}=I\bmod64\) gives
\(R_{10}(j+16)=R_{10}(j)\bmod256\). For \(j=0\bmod16\) its residue
modulo 256 is 64, so the odd part is \(1\bmod4\).
If \(16\mid k\), all full returns lie there.

For sufficiency put \(C=178928=\operatorname{lcm}(16,106,211)\)
and \(E=167112\). Use the exact original congruences
\[
 j=0\bmod k,\qquad j=E\bmod C,\qquad
 j=48645\bmod48921,\qquad j=0\bmod97843.
\]
The first overlap with \(C\) divides \(8\cdot211\), and \(E\) is
divisible by it. The overlap with 48921 divides \(69\), which
divides 48645, and \(C\) is coprime to 48921. The last residue
is zero and all remaining overlaps involving 97843 are compatible.
The generalized CRT gives one progression with period
\(L=\operatorname{lcm}(k,C,48921\cdot97843)\).

At \(E\bmod C\), \(R_2(j)=92\cdot211\bmod211^2\), since
\(T^C=I\bmod211^2\). In particular this digit remains valid
if \(211\mid k\). On \(j=48645\bmod48921,\ j=0\bmod97843\) the residue
is \(47538\cdot97843\bmod97843^2\). The digit follows from the
single address \(4759572735\) and \(T^{48921\cdot97843}=I\bmod97843^2\).
It remains valid if \(97843\mid k\). Finally \(j=E\bmod C\)
imposes \(j=8\bmod16\), with \(R_{10}(j)=192\bmod256\).
Thus its exact dyadic valuation is six and its odd part is \(3\bmod4\).
All assertions hold at the same full return.

## 2. Complete prime-power growth rule

Full orders at coprime factors combine by least common multiple.
Consequently an actual modulus belongs to the class if and only if
each of its prime powers satisfies the following rule.

| Prime factor | Allowed exponents |
|---|---|
| \(2\) | At most 5 |
| \(3,5\) | Arbitrary |
| \(53,709\) | At most 1 |
| Any other odd prime \(r\) | Arbitrary if the exact test below passes, zero otherwise |

For the last row let \(\chi=(15/r)\) and \(n=r-\chi\).
Divide out all powers of 53 and 709 from \(n\), and divide out
the excess 2-power above \(2^3\); call the result \(d_r\).
The exact test is
\[
 T^{d_r}=I\pmod r.
\]
The norm-one group of the split or nonsplit quadratic algebra gives
\(\operatorname{ord}_r(T)\mid r-\chi\) since \(r\ne2,3,5\).
Thus the test is equivalent to the sharp conditions on the base
full order. If that order is \(q_r\), the full order modulo \(r^a\)
is a multiple of \(q_r\) dividing \(q_r r^{a-1}\), by reduction
and the binomial matrix lift. For an odd \(r\ne53,709\) no newly
introduced prime factor or 2-power can violate the order test.
In particular the rule depends on the actual order at \(r\);
the number \(r-\chi\) alone is only an order bound.

Modulo 3 the base order is 3, and modulo 5 it is 10, which
also remain admissible under the respective odd-prime lifts.
At 53 the exact base order is 13 and at 709 it is 708.
In each case the first lift of the base return is nontrivial.
In fact
\[
 T^{13}=\begin{pmatrix}1&795\\1325&1\end{pmatrix}\pmod{53^2},
 \qquad
 T^{708}=\begin{pmatrix}1&353791\\254531&1\end{pmatrix}\pmod{709^2}.
\]
Their orders at exponent two acquire the respective forbidden
factor 53 or 709. This is why a first power of 709 as a modulus
factor is admissible, despite the obstruction when 709 divides
the full return order.

At 2 the base order is 2 modulo 2 and 4 modulo 4.
The matrix \(T^4-I\) has exact matrix valuation 4, and each
successive squaring increases it by one, from
\((I+2^mU)^2=I+2^{m+1}U+2^{2m}U^2\) for \(m\ge2\).
It follows that
\[
 \operatorname{ord}_{2^a}(T)=2^{\max(2,a-2)}\quad(a\ge2).
\]
The largest admissible exponent is therefore five.

The original six growth primes still pass. There are also infinitely
many further allowed primes. For example, take a prime \(r\) with
\(r=59\bmod120\) and \(r=-1\bmod(53\cdot709)\).
Quadratic reciprocity gives \((15/r)=1\), and \(r-1\) has
2-adic valuation one and neither forbidden odd factor.
Dirichlet's theorem applies to this reduced class. Each such
prime can occur to an arbitrary exponent.

## 3. Actual positive and 709-blocked returns

Let \(M_0=647722139473\) be the product of the original six primes
and \(K_0=576381960\) its exact full order. The prescribed two
witnesses and parity survive on the expanded modulus
\[
 M_+=M_0\cdot32\cdot53\cdot709=778862554719261472,\qquad
 k_+=442084963320 .
\]
The replay checks a common actual return
\(J_+=13269008002146165049861080\) and its preserving period,
including both exact depth-one digits and the shift-10 parity.

For a nontrivial obstructing prime use 2837. It is different
from 97843, and its exact full order is \(1418=2\cdot709\).
For
\[
 M_-=M_0\cdot2837=1837587709684901,\qquad
 k_-=408654809640,
\]
the only failed order condition is \(709\nmid k_-\). The replay
verifies a complete original return at \(J_-=7674128670229560\)
that preserves the shift-2 digit and shift-10 parity.
At that index \(R_6(J_-)=67185\bmod97843\).
More strongly, every full return of this modulus misses 97843
because neither root of the original shift-6 residual lies at
zero modulo 709. This obstruction concerns the selected prime.
It leaves open other possible shift-6 witnesses there.

Run `python3 -I -B -O replay.py` for the exact controls, or
`python3 -I -B -O replay.py PRIME EXPONENT` for the growth rule at a
particular prime power. The replay checks full matrix powers.
The proof supplies the unrestricted order and exponent quantifiers.

Read-only sources and pin:
- Prior uniform 97843 proof and replay, JR3_six_seed_family_97843.zip,
  SHA-256 8fa03bfd82613099fa861ccd47703077023c375844246fb2579a936bfc24e980.
- Pinned draft #3544 for the original 211 seed. https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
- J. S. Milne, *Class Field Theory*, for Dirichlet's theorem. https://www.jmilne.org/math/CourseNotes/CFT.pdf
