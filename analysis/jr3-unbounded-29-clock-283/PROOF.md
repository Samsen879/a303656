# A shift-10 witness on full returns with both a 29-clock and large 2-part

Use the original \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4=42v_j^2+32\), \(j\ge0\).
Write \(R_s(j)=n_j-s\), and let \(k=\operatorname{ord}_M(T)\) be the full
matrix order at an actual modulus \(M\). Inert means \(p=3\bmod4\).

## Theorem

There is a full return \(T^j=I\bmod M\) at which
\[
 v_{211}(R_2(j))=v_{97843}(R_6(j))=v_{283}(R_{10}(j))=1
\]
if and only if
\[
 \boxed{\gcd(k,47\cdot53\cdot709)=1.}
\]
There is no restriction on \(v_2(k)\) or \(v_{29}(k)\).
The construction gives a whole progression with \(16\mid j\).
On that progression the parity of \(R_{10}(j)\) supplies a second
inert prime at an odd depth, in addition to 283. At any selected
actual index it and its exact depth can be retained on a further
returning progression.

In particular the theorem applies to \(M=2^a29^b\) with \(a\ge0\)
and \(b\ge2\), and also after adjoining arbitrary powers of
\(23,59,67,107,139,479\). All six old shift-6 seeds are silent on
full returns of the latter subfamily when all six factors are
present. The result uses the existing shift-10 seed 283 with a
new simultaneous phase computation. It does not extend a Hall panel.

## 1. Why the 3-factor is paid and 47 remains free

For \(\lambda=4+\sqrt{15}\) and \(Y=\lambda^{2j+1}\), the original
residual is \(R_s(j)=18-s+7(Y+Y^{-1})\). This follows by squaring
\(5u_j+\sqrt{15}v_j\), whose initial square is \(10\lambda\)
and whose norm is 10. Multiplication by \(\lambda\) gives the
original \(T\) in the Pell coordinates. In either split finite
field coordinate, or in the nonsplit field, an address modulo
the order of \(\lambda^2\) maps injectively to \(Y\). Hence
there are at most two root addresses per scalar period.

The replay independently checks the following full orders,
both roots in the scalar period, and all indicated digits.

| Shift | Inert prime | Full order | Scalar period | Complete roots | Forbidden factor |
|---:|---:|---:|---:|---|---:|
| 2 | 211 | 212 | 106 | 56, 49 | 53 |
| 6 | 97843 | 48921 | 48921 | 48645, 275 | 709 |
| 10 | 283 | 141 | 141 | 42, 98 | 47 |

At 211 the matrix at the scalar period 106 is \(-I\).
In the other rows the scalar and full orders are equal and odd.
Both roots in each row are nonzero modulo the forbidden factor
of that row. This proves necessity for the full-return theorem,
before any lifting depth is considered.

In the \(29^b\) component with \(b\ge2\), the full order at 29
lifts from 30 to \(30\cdot29^{b-1}\). In particular \(3\mid k\)
and \(29\mid k\). The old 59 scalar period 29 has shift-10 roots
11 and 17, so neither survives. At 283 the scalar period is
\(3\cdot47\), and the root 42 pays the shared factor 3, which
also occurs in the 97843 period. Its reflected root 98 fails
modulo 3. At the usable root, \(\lambda^{2j}\) has exact order
\(141/\gcd(42,141)=47\). Thus the return can absorb the old
3-clock while leaving 47 free. Both 283 roots have nonzero
residue modulo 47, so absorbing 47 as well gives a strict
obstruction to this replacement.

This is a general stability feature of odd scalar periods.
For an order family \(\operatorname{lcm}(k_*,2^b)\), compatibility
of \(j=a\bmod h\) with full return for every \(b\) requires
\(\gcd(h,k_*)\mid a\) and \(2^{v_2(h)}\mid a\), and these are
sufficient for the return congruence alone. For odd \(h\) the
second test is automatic. Existing locks add their ordinary
pairwise CRT tests. The prime-square digits used below are
zero index residues, so higher powers of the witness primes
in the return order do not create an additional conflict.

## 2. Exact simultaneous lift

Take the common index congruences
\[
\begin{split}
 j&=0\bmod k,\qquad j=0\bmod16,\\
 j&=56\bmod106,\qquad j=0\bmod211,\\
 j&=48645\bmod48921,\qquad j=0\bmod97843,\\
 j&=42\bmod141,\qquad j=0\bmod283 .
\end{split}
\]
If \(47,53,709\nmid k\), its gcds with the three scalar periods
divide \(2,69,3\), respectively, which divide the chosen
addresses. The two odd periods share 3 and the chosen addresses
are both zero there. The only overlap with 16 is the even
address at 211. None of the three digit primes divides another
address modulus. This accounts for all overlaps, so generalized
CRT supplies a nonempty progression of ordinary indices.

The prime-square anchors used for these congruences are:

| Shift | Witness \(p\) | Test index | \(R_s(j)/p\bmod p\) |
|---:|---:|---:|---:|
| 2 | 211 | 10550 | 92 |
| 6 | 97843 | 4759572735 | 47538 |
| 10 | 283 | 11886 | 122 |

The last anchor is \(42\bmod141,\ 0\bmod283\), and \(R_{10}(11886)
=122\cdot283\bmod283^2\). Twice the product of the scalar
period and its prime is a full matrix period modulo that
prime squared. The common CRT period contains these periods
for all three witnesses. Thus their exact depths are retained.
This proves the sufficiency direction on actual full returns.

Since \(T^{16}=I\bmod64\) and \(R_{10}(0)=64\), throughout the
chosen progression \(R_{10}(j)=64\bmod256\), and its odd part
is \(1\bmod4\). Its odd-depth inert primes occur in an even
number. The odd depth at 283 therefore forces a second.
Once selected at any one actual index, include in the step
that prime's full matrix period modulo one power higher than
its exact depth. The other two witness primes cannot be that
second prime, since the shift differences are 8 and 4.

## 3. Parameterized actual moduli

The full order at a prime power divides the base full order
times a power of that prime, by reduction and the binomial
matrix lift. For \(r\ne2,3,5,47,53,709\) prime, let
\(d\) be \(r-(15/r)\) with all powers of \(47,53,709\) removed.
Then \(r\) can occur to arbitrary exponent exactly when
\(T^d=I\bmod r\). This tests its actual order, since
\(\operatorname{ord}_r(T)\mid r-(15/r)\) in the split or nonsplit
norm-one group. For \(r=2,3,5\) arbitrary exponents are allowed.
For \(r=47,53,709\) only exponent at most one is allowed:
their base orders are \(48,13,708\), all admissible, and their
first lifts are nontrivial, adding the respective forbidden
prime to the full order. The replay checks these lift orders
directly. In particular 29 itself is allowed to any depth.

For the stated family, the exact order at \(29^b\) is
\(30\cdot29^{b-1}\) for \(b\ge1\). At \(2^a\), for \(a\ge2\) the
exact order is \(2^{\max(2,a-2)}\), since \(T^2\ne I\bmod4\)
and \(T^4-I\) has exact dyadic valuation 4 before successive
squarings. The six optional growth primes \(23,59,67,107,139,479\)
have exact base orders \(24,58,33,54,140,239\), and any lift
introduces only that prime. None introduces a forbidden
factor. The entire family is therefore admitted with arbitrary
exponents, and with arbitrarily high 2- and 29-parts in its
full return order. For the six-factor subfamily the old six
shift-6 seeds all see the residue 68 on full returns.

## 4. Actual controls and the 47 obstruction

With \(M=2^{11}29^2=1722368\) the exact full order is \(222720\).
The replay gives one common original return
\(J=31201832295094164725760\), verifies all three exact prime-square
digits there, and verifies the even inert parity in shift 10.
A second positive control includes \(2^{16}29^3\) and all six
old modulus primes. Hence the construction also works on
actual returns that silence all six old shift-6 seeds.

A factor 47 of the actual modulus is harmless at first power:
\(\operatorname{ord}_{47}(T)=48\), so \(1722368\cdot47\) has
the same exact order as the first positive fixture. In contrast
\[
 \operatorname{ord}_{47^2}(T)=2256=48\cdot47.
\]
For \(M_-=2^{11}29^2 47^2=3804710912\), the full order is
\(10467840\). At the actual return
\(J_-=89851118036806110720\) the original shift-2 and shift-6
digits remain depth one and the high-2 parity phase remains
present. But both shift-10 roots at 283 are nonzero modulo 47,
so no full return of this modulus can use 283. This obstruction
does not involve 283 as a modulus factor and concerns the fixed
seed only.

Run `python3 -I -B -O replay.py` for the fixed controls, or
`python3 -I -B -O replay.py a b` for a chosen modulus \(2^a29^b\)
with \(a\ge0,\ b\ge2\). The three shifted residuals here are the
selected hard shifts. The result leaves other witness mechanisms
and the full original label menu open.

Read-only sources and pins:
- Pinned draft #3544 for the known 211 and 59 phases.
  https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
- Prior 97843 phase proof, JR3_97843_sharp_full_order_class.zip,
  SHA-256 d0c750a0f09dff3e155a7357978849eedd598559dab0e9f445e871a0a1dc2363.
- Prior high-2 construction with 59, JR3_high2_59_211_97843.zip,
  SHA-256 d1d0da75c93bccdb07c76f9d6afe7cf008dc5b8e1af1c1fcff8342e6c4394ec8.

Public immutable proofs for the two immediate inputs:
- [Sharp 97843/211 return-order class (#3613)](https://github.com/Samsen879/a303656/pull/3613/commits/2571fbc3b83be395bb1ad7b42331b9232271b44e).
- [High-2 construction retaining shift-10 seed 59 (#3616)](https://github.com/Samsen879/a303656/blob/05dd7469b9b0ea73a08fa5681130f350768630e0/analysis/jr3-high2-exact-59-return/PROOF.md).
