# Exact original C tangent conductor and resolution limits of native residue tests

**No inert divisor of the literal 832-bit \(C\) was certified.** I did certify the complete tangent character, isolate which conductor factor contributes the aggregate Jacobi sign, and rule out an explicit class of possible prime divisors of \(C\). I also constructed exact controls showing why the full tangent conductor and the native 3/5 congruences cannot distinguish the two kinds of obstruction on their own. **Literal \(C\) and global \(T\) remain UNKNOWN.**

### The complete tangent character

Put \(b=J(0)G'(t)\). The native powers give
\[
27t^7-20=5\bigl((3\cdot5^{23})^3-4\bigr).
\]
The cubic value factors exactly as
\[
(3\cdot5^{23})^3-4
=17\cdot841097\cdot3265261230241\cdot979672971239795730861721653419.
\]
The replay certifies primality of these factors. The factor 17 cancels in the square class against the 17 in \(J(0)\), leaving the squarefree representative
\[
B=5\cdot13\cdot39929\cdot841097\cdot3265261230241
  \cdot979672971239795730861721653419.
\]
Its quadratic character has conductor \(4B\). The individual Jacobi symbols at the literal \(C\), in that factor order, are
\[
(+1,+1,-1,+1,+1,+1).
\]
Thus the aggregate \(-1\) comes entirely from the **removed split factor \(39929\)** in the tangent coefficient. This describes the numerator of the character, not the splitting of the prime divisors of \(C\) that contribute to it. In particular, if the local \(T\) tests all pass, the negative contribution must be accounted for by odd-valuation **split** factors of \(C\).

The literal modular calculation also gives
\[
\gcd(C,a^{C^2-1}-1)=1\qquad(a=3,5,B).
\]
Consequently, for every prime \(p\mid C\) with complementary product \(q=C/p\),
\[
q^2\not\equiv1\pmod{p-1}.
\]
Otherwise \(p-1\mid C^2-1\) and Fermat gives a hit. More specifically, on any inert \(p\mid C\), the odd part of the order of **each** of \(3,5,B\) fails to divide the odd part of \(C^2-1\), since \(p-1\) has 2-adic valuation one. This excludes that exact order class. It gives no coverage guarantee for other primes.

### Exact limit of the residue information

I constructed three integers congruent to the literal \(C\) modulo
\[
M=64\cdot3^{540}\cdot5^{270}\cdot B/5.
\]
This modulus contains the complete tangent conductor and preserves the indicated native 3/5 precisions. In each row \(V=x^2+y^2\) is odd, primitive, and a unit at 11 and 19.

| Control integer | Two-square predicate | Inert-prime predicate from the \(T\) test |
|---|---|---|
| \(V\) | Pass | Pass, since every prime factor is split |
| \(11\cdot19V\) | Fail | Fail, with odd valuations at 11 and 19 |
| \(19^2V\) | Pass | Fail, since \((B/19)=-1\) at even valuation |

Here \((B/11)=+1\) and \((B/19)=-1\). In the first row the negative Jacobi contribution is necessarily split. In the second row the two inert factors supply the negative contribution and the split part has product \(+1\). In the third row the even inert valuation contributes \(+1\) to the aggregate symbol while still vetoing \(T\).

These are controls for the arithmetic predicates with the **original** \(B\), not substitutes for \(C\). The construction works with arbitrarily increased separate precisions at the same primes by lifting the local norm pairs. Thus those residue data alone cannot certify an obstructing inert divisor. The literal sparse integer equality may supply further information beyond those residues.


### Reproduce

Run `python3 -I -B verify.py`. All arithmetic is exact; it certifies the complete tangent factor chain through Pocklington, the individual signs and power-order gcd cuts on literal C, and three independently specified integer controls. For arbitrarily high matched precisions the dyadic target is an odd square and the odd primes use a unit derivative. After CRT, one may vary y by the full modulus to avoid any common prime not already fixed, making the positive Gaussian pair primitive. No certified proper divisor of C, tangent obstruction at an inert divisor, or global solution is claimed.
