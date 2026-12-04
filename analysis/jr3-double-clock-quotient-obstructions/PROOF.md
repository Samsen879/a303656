# Local shift-10 structure on full returns of \(29^2 47^2 2^a\)

Use the original \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4=42v_j^2+32\), \(j\ge0\),
and \(R_s(j)=n_j-s\). An inert prime here means a rational prime
congruent to 3 modulo 4.

For \(M_a=29^2 47^2 2^a\), \(a\ge0\), the exact full return order is
\[
 k_a=2^{t_a}\,20445,\qquad t_a=\max(4,a-2),\qquad 20445=3\cdot5\cdot29\cdot47.
\]
Indeed the exact orders at \(29^2,47^2\) are \(870,2256\), checked
by matrix powers. At 2 the order starts at 2 modulo 2 and 4
modulo 4. The first nonzero matrix depth of \(T^4-I\) is 4;
successive squaring increases it by one. Taking least common
multiples gives the formula. In particular all these returns
have \(16\mid j\). The exact residue \(R_{10}(j)=64\bmod256\)
gives odd part \(1\bmod4\) throughout. At 59 and 283,
the full return pays the scalar periods 29 and 141, respectively,
so the residue is 64 modulo either prime. Both seeds miss.

## 1. Keep all exact depth-one addresses at 211 and 97843

On the full return the two desired roots are necessarily
\(j=56\bmod106\) and \(j=48645\bmod48921\), respectively.
The complete other roots at the same primes are 49 and 275;
the first is odd and the second is nonzero modulo 3.
The scalar periods and roots follow from the original
\(R_s(j)=18-s+7(Y+Y^{-1})\), \(Y=(4+\sqrt{15})^{2j+1}\),
and the direct modular matrix checks in the pinned source.

On the stated scalar addresses the normalized first digits are
\[
 \frac{R_2(j)}{211}=92+125j\bmod211,\qquad
 \frac{R_6(j)}{97843}=47538+71657j\bmod97843.
\]
Each is an affine digit by the simple root and the nonzero
first lift, or by expanding the matrix power at a fixed
scalar step modulo the prime square. The constant and slope
are checked by two matrix powers in each row. Thus the two
exact-depth conditions exclude just \(j=163\bmod211\) and
\(j=13199\bmod97843\). Both can be met by taking the digit
zero at their respective primes. Those two zero digits are
used in the replay controls. The criterion below allows all
the other valid digits as well.

The common scalar lock is \(j=E\bmod C\), where
\(E=2934984,\ C=5185626=\operatorname{lcm}(106,48921)\).
It is compatible with every \(j=0\bmod k_a\).
The proper first digits then give exact depth one for the
two witnesses on the same full return. Their prime-square
periods can be included in its step.

## 2. Saturation criterion for a fixed third prime

Consider a possible inert prime \(p\) for shift 10. The primes
211 and 97843 miss because the locked residuals for shifts
2 and 6 give shift differences of 8 or 4. The primes 3 and 7
miss directly. The prime 23 misses since \(42v_j^2+22=0\bmod23\)
would require \((-231/23)=1\), but \(-231=-1\bmod23\).
The prime 47 misses on every return of \(M_a\).
At 11 the target \(Y\) would be 1, whereas \(\lambda=4+\sqrt{15}\)
has full order 10 and \(Y=\lambda^{2j+1}\) has odd exponent.
Consequently all remaining candidate primes avoid all fixed
moduli in the locked step as well as 2, 3, 5, 7, and 11.

Let \(h\) be the order of \(\lambda^2\) in the applicable
split or nonsplit norm-one group modulo \(p\).
Write \(b=v_2(h)\) and \(h_{\rm odd}=h/2^b\).
The root addresses \(z\bmod h\) are exactly the occurrences of
the reciprocal targets \(\beta,\beta^{-1}\), where
\(\beta=(-4+\sqrt{-33})/7\), in the original \(Y\) orbit.
For fixed \(a\) an address must meet both CRT tests
\[
 z=0\bmod\gcd(h,k_a),\qquad z=E\bmod\gcd(h,C).
\]
If 211 or 97843 divides \(h\), the address must avoid the corresponding
forbidden first digit from Section 1. Otherwise that digit
can freely be set to zero. This is the complete compatibility
test with the full return and the retained exact depths in
shifts 2 and 6.

For the new all-important depth test put \(w=v_p(y_h)\) for
\(\lambda^h=x_h+y_h\sqrt{15}\), and \(b_p=v_p(R_{10}(z))\)
using a nonnegative address representative. If \(b_p<w\),
the depth is frozen at \(b_p\) and succeeds precisely when it
is odd. Otherwise every depth at least \(w\) can be attained.
Indeed \(\lambda^{2h}\) is 1 plus \(p^w\) times a quadratic
unit by \(x_h^2-15y_h^2=1\). The actual common CRT step \(L\)
is prime to \(p\). For indices \(j,j'\) on such a progression
with difference \(L(t-t')\), the identity
\[
 R_{10}(j)-R_{10}(j')=7(Y_j-Y_{j'})(1-(Y_jY_{j'})^{-1})
\]
has valuation \(w+v_p(t-t')\). The last factor is a unit
because the root is simple at the eligible primes.
If the initial depth is at least \(w\), dividing by \(p^w\)
gives a permutation modulo each power of \(p\), proving the
claim. In particular the exact odd-depth test is independent
of the choice of the compatible representative at a given
address.

Once \(t_a\ge b\), the first gcd stabilizes to
\(2^b\gcd(h_{\rm odd},20445)\). The entire address and depth
test for each fixed \(p\) is thereafter constant. The
cofinal-order argument in pinned draft #3569 absorbs every
fixed prime order by enlarging the odd factors as well as
the dyadic factor. Here only the dyadic factor grows.
One cannot transfer that global panel obstruction to
fixed primes with unpaid odd clocks on this family.

## 3. Exact obstructions to the small odd quotients

Since the retained shift-6 address also makes \(23\mid j\),
the forced zero part of the saturated address contains
\[
 G(h)=2^b\gcd(h_{\rm odd},3\cdot5\cdot23\cdot29\cdot47).
\]
On a hit, the quotient element \(\delta=\lambda^{2j}\) then has
order dividing \(m=h/G(h)\). This applies once \(t_a\ge b\).
The following entire class of unpaid quotients is impossible:
\[
                  m\in\{1,3,5,7,9,19,23,29,53\}.
\]
There is no upper bound on \(b\) or prime size in this assertion.
In particular an extra copy of the old 29-clock never suffices,
even when all other odd factors of the scalar order are paid.

For the proof define \(A_m=\lambda^m+\lambda^{-m}\), with
initials \(2,8\) and recurrence \(A_{m+2}=8A_{m+1}-A_m\).
Let \(C_m=7^m(\beta^m+\beta^{-m})\), with initials \(2,-8\)
and recurrence \(C_{m+2}=-8C_{m+1}-49C_m\).
If \(\delta^m=1\) and \(Y\) is a root, then the two \(m\)-th
power traces agree modulo \(p\), giving
\[
 p\mid K_m=7^m A_m-C_m .
\]
This is necessary even when the two fields split differently,
since both traces can be compared in an algebraic closure.
It is not a sufficient orbit or valuation test.

For \(m=1,3,7,9,19,23\), the replay checks \(K_m/64=x^2+y^2\)
with \(\gcd(x,y)=1\). Thus there is no odd inert divisor at all.
For \(m=5\), \(K_5=64\cdot379\cdot20959\). The order of
\(\delta\) would have to be 5 since order 1 gives 64.
As \(5\mid j\), this requires \(25\mid h\), and hence
\(p=1\) or \(-1\bmod25\). Neither factor has that residue.

For \(m=29\), the same argument needs \(29^2\mid h\) since
\(29\mid j\). The exact factorization checked in the replay is
\[
 K_{29}=2^6\,59^2\,233\,523\,7481\,18269\,15228307\,
              140881361\,147305443\,267143011 .
\]
None of its inert factors is \(1\) or \(-1\bmod841\).
This also shows why simply having a prime divisor of
the trace resultant is too weak.

For \(m=53\), the exact identity
\(K_{53}=64\cdot2543\cdot72503\cdot409477\,(x^2+y^2)\)
with a primitive pair \(x,y\) reduces all inert support
to 2543 and 72503. The replay carries the full pair
and checks the identity directly. The two original orbit
roots for these primes have residues \(\{31,74\}\) and
\(\{94,11\}\) modulo 106, respectively, with scalar periods
1272 and 36252. These periods and complete roots are verified
by original matrix powers and the quadratic root bound.
Both primes therefore miss the required shift-2 address 56.
This is a phase conflict even if the prime has a shift-10
root somewhere else.

The next single old clock \(m=47\) has a precise unresolved
filter. If it were to work then \(47^2\mid h\), so an
eligible prime would be \(1\) or \(-1\bmod2209\). The checked
identity is \(K_{47}=64\cdot283\cdot7237\cdot66457\cdot C_{47}\),
where the integer \(C_{47}\) is given in the checker.
The factor 283 has too small an order and the factors
7237 and 66457 are split Gaussian primes. A candidate
must divide \(C_{47}\) with the indicated order and must
still pass the original phase and odd-depth tests. The
cofactor is not treated as fully factored.

## 4. Growth required for a purely dyadic escape

Suppose all odd factors of \(h\) are paid, namely
\(h_{\rm odd}\mid3\cdot5\cdot23\cdot29\cdot47\).
For any \(a\), \(\delta\) must then have order \(2^d\),
and a hit requires \(d\ge6\). Orders 1 and 2 give the
unit residuals 64 and \(-48\) at the eligible primes.
For \(d\ge2\), \(\lambda\) must be nonsplit: the split torus
at an inert \(p\) has \(v_2(p-1)=1\). Since \(2^{t_a}\mid j\),
the order \(2^d\) requires \(v_2(h)\ge t_a+d\), and the
full order has one additional factor 2. Thus
\(p=-1\bmod 2^{t_a+d+1}\).

To exclude \(d=2,3,4,5\), the trace of \(\delta\) at a
root is \((-32\pm6\sqrt{-55})/7\).
After \(d-2\) squarings it would be zero. The trace update
\((x,y,D)\mapsto(x^2-55y^2-2D^2,2xy,D^2)\)
starts at \((-32,-6,7)\). The replay checks the exact
integer norm factors at those four stages. None of their
prime factors is \(-1\bmod2^{d+4}\), which is already
required since \(t_a\ge4\). This is the finite dyadic
norm test on the original residual, with an even stronger
clock constraint from the present modulus.

It follows that a purely dyadic escape must satisfy
\[
             2^{t_a+7}\mid(p+1),\qquad p\ge2^{t_a+7}-1 .
\]
For \(a\ge6\) the lower bound is \(2^{a+5}-1\).
This provides a growing necessary size for that mechanism.
It does not prove a prime exists in that range, and does
not constrain candidates whose unpaid odd quotient is
outside the exclusions of Section 3 in the same way.

## Native controls and scope

Run `python3 -I -B -O replay.py` or supply one nonnegative exponent
\(a\). The replay checks exact full orders, both retained depth-one
witnesses, and both forbidden first digits on native returns.
For \(a=11\) the original modulus is \(3804710912\) and its full order
is \(10467840\). The actual return
\(j=89851118036806110720\) has the two retained witnesses and
misses 59 and 283. A second actual control takes \(a=37\).
The phase and depth proofs supply the unbounded quantifiers.
No new fixed shift-10 seed is added and no general shift-10
existence assertion on this family is made.

Read-only sources and pins:
- Draft #3569, exact head d60451eee997c05a936afb636c46af5f9a0eefb5, for the cofinal native absorption direction. https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md
- Prior 29-clock/283 proof, JR3_29_clock_high2_283.zip, SHA-256 1dde2c36c3d1a6631550a105026e64a1a89f470647c2a7c01aeb6c5b82417504.
- Prior dyadic trace-norm proof, JR10_dyadic_inert_full_returns.zip, SHA-256 cf05aea7f70abd55a8446d2e19c0a76bafea4e84375457f53e999b0f2f605735.
- The K29 and K53 factorizations also appeared in the preceding R11-01 obstruction text. The identities and relevant orbit tests are checked here by the standalone replay.

The 283 construction and its genuine 47-squared adverse are archived at [#3620](https://github.com/Samsen879/a303656/blob/abd54b4e265f6dc721da1138dbc590ea9bea55b0/analysis/jr3-unbounded-29-clock-283/PROOF.md).
