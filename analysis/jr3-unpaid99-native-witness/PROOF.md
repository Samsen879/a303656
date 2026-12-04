# Strong-gcd limits and a native quotient-99 witness

Use the original \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4=42v_j^2+32\), \(j\ge0\).
Set \(R_s(j)=n_j-s\). An inert prime here means \(p=3\bmod4\).

**Result.** Empty exact odd-order carriers are not closed under
coprime products. Quotients 9 and 11 have empty carriers, but quotient
99 retains 1187. This is a genuine witness of depth one for shift 10
on a common full return with depth one at 211 and 97843 for shifts
2 and 6, for every actual \(M=2^a29^b47^c\), \(a\ge0,\ b,c\ge2\).
Thus the double-clock family has simultaneous witnesses for the
three selected shifts at arbitrary 2-depth. The same prime gives a
native counterexample to strong divisibility of the raw trace integers.

## 1. The structural identity and its limit

Put \(\lambda=4+\sqrt{15}\), \(\beta=(-4+\sqrt{-33})/7\),
and \(\eta_\pm=\beta^{\pm1}/\lambda\).
The original shift-10 residual is
\[
 R_{10}(j)=8+7(Y+Y^{-1}),\qquad Y=\lambda^{2j+1}.
\]
Indeed \(Y=(5u_j+\sqrt{15}v_j)^2/10\) from the Pell norm and
the initial vector. A root therefore has
\(\lambda^{2j}=\eta_+\) or \(\eta_-\) modulo \(p\).
The positive integer sequence used in the previous matrix sieve is
\[
 K_m=7^m(\lambda^m+\lambda^{-m})-
               ((7\beta)^m+(7\beta^{-1})^m)
     =(7\lambda)^m(\eta_+^m-1)(\eta_-^m-1).
\]
Both traces have the usual second-order recurrences with
coefficients \((8,1)\) and \((-8,49)\), respectively.
Also \(K_d\mid K_m\) when \(d\mid m\), by the cyclotomic
resultant product for \(7\lambda Z^2+8Z+7\lambda^{-1}\).

For \(p\) outside \(2,3,5,7,11\), let \(r_+,r_-\) be the
respective finite residue orders of the two ratios in a field
containing the roots, and let \(h=\operatorname{ord}_p(\lambda^2)\).
The identity \(\eta_+\eta_-=\lambda^{-2}\) gives
\[
                     h\mid\operatorname{lcm}(r_+,r_-).
\]
It gives equality if the two targets actually occur on the orbit,
because in that case both orders divide \(h\).
Let \(g=\gcd(m,n)\) and \(\ell=\operatorname{lcm}(m,n)\).
If \(h\nmid \ell\), at most one of the two orders can divide
either \(m\) or \(n\). At such primes the exact localized
strong-gcd identity holds:
\[
 v_p(\gcd(K_m,K_n))=v_p(K_g)\qquad (h\nmid\ell).
\]
Indeed one may use the single-branch valuation
\(v_p(\eta_\epsilon^{r_\epsilon}-1)+v_p(d/r_\epsilon)\)
when \(r_\epsilon\mid d\), for \(d=m,n,g\), and zero otherwise.
This follows by binomial lifting in the unramified field
at the good primes. It follows that the extra support in
\(\gcd(K_m,K_n)/K_g\) is confined to the matrix-order gcd
where \(T^{2\ell}=I\bmod p\), apart from the excluded
characteristics. This is a support containment, not a claim
of equal prime-square depths in the two sequences.

For the family under review the paid odd integer is
\(P_0=3\cdot5\cdot23\cdot29\cdot47\). The full return pays
\(3\cdot5\cdot29\cdot47\), and the locked shift-6 phase
\(48645\bmod48921\) pays 23. Once the 2-part of \(h\) is
absorbed, write
\[
 u(p)=h_{\rm odd}/\gcd(h_{\rm odd},P_0)
\]
for the exact unpaid odd quotient. The upper matrix-order
filter at label \(m\) has prime support \(u(p)\mid m\).
Combined with the trace test, a prime passes that upper
filter and trace precisely at multiples of one of the two
labels \(\operatorname{lcm}(u(p),r_\pm)\). The exact carrier
also requires \(u(p)=m\). A phase or a depth condition is
an additional test.

On the exact-quotient class \(u(p)=\ell\), if some prime
factor of \(\ell\) is in \(P_0\) then \(h\nmid\ell\): the
exponent in \(h\) of that factor is strictly larger than
in \(\ell\). Thus the localized identity holds on that
class, in particular at mixed labels \(29^u47^v\) with
\(u+v>0\). It controls intersections. It gives no implication
that an exact carrier at a product is inherited from carriers
at the two factors. A primitive residue order at the product
can appear for the first time there. The next section proves
this obstruction on the original return family.

## 2. Exact matrix-gcd failure of product closure

For an odd label \(m\), let \(N_m\) be \(K_m\) with the prime
support of 30 removed. Put \(L_m=2^B P_0m\) with
\(B=\lfloor\log_2(N_m+1)\rfloor\). If
\(T^{L_m}=\left(\begin{smallmatrix}x&3y\\5y&x\end{smallmatrix}\right)\),
the gcd \(\gcd(N_m,x-1,y)\) tests the full upper order bound.
Remove the entire prime support on which a matrix power at
\(L_m/\ell\) is the identity, for each prime \(\ell\mid m\).
These deletions give exactly the \(K_m\)-support with
\(u(p)=m\), since they enforce the required excess valuation
at every prime dividing \(m\). This uses no factorization
of the trace integer.

The earlier low labels and the new countercontrol replay as
follows. The last column represents prime support, with 1
denoting empty support.

| \(m\) | Order gcd | Exact carrier |
|---:|---:|---:|
| 29 | 13747 | 1 |
| 47 | 283 | 1 |
| 1363 | 3890401 | 1 |
| 9 | 521 | 1 |
| 11 | 1 | 1 |
| 99 | 162646301 | 1187 |

Thus two empty coprime labels, 9 and 11, have a nonempty
product label. This refutes an inference by coprime products
from single-clock exclusions. It does not assert a failure
specifically at a higher mixed power of 29 and 47.

The retained prime 1187 is inert and has full order
\(297=3^3\cdot11\), odd, so \(h=297\) and \(u(p)=99\).
The complete shift-10 roots in one scalar period are
21 and 275. Direct matrix powers give both hits, and
completeness follows from the quadratic identity in \(Y\).
Their residual orders are \(99\) and \(27\), respectively.
In particular \(1187\mid K_{99},K_{27}\) but \(1187\nmid K_9\),
so \(\gcd(K_{27},K_{99})\ne K_9\) on this native prime.
The replay checks both divisibilities at valuation one.
The matrix \(T^{2\operatorname{lcm}(27,99)}\) is the identity
modulo 1187, exactly as the localization in Section 1 predicts.
The raw trace failure persists on the infinite label pairs
\((27d,99d)\) for \(d=29^u47^v\), \(u,v\ge0\), since the
two orders divide the respective labels and neither divides
their gcd \(9d\). This failure differs from exact carrier
inheritance: the upper order filter already excludes 1187
from 27.

## 3. Actual returning witnesses for arbitrary exponents

For \(M=2^a29^b47^c\), \(a\ge0,\ b,c\ge2\), the exact full
order is
\[
 k=2^{\max(4,a-2)}\cdot3\cdot5\cdot29^{b-1}\cdot47^{c-1}.
\]
The full orders modulo \(29^2,47^2\) are 870 and 2256 and
their next lifts are nontrivial. The binomial matrix lift
gives the higher orders by adding one power of the
respective prime at each level. At 2, \(T^4-I\) starts at
matrix depth 4 and squaring gives the higher levels.
The order formula follows by taking the least common multiple.

Use the simultaneous original index congruences
\[
\begin{split}
 j&=0\bmod k,\qquad
 j=56\bmod106,\quad j=0\bmod211,\\
 j&=48645\bmod48921,\quad j=0\bmod97843,\\
 j&=21\bmod297,\quad j=0\bmod1187 .
\end{split}
\]
The even address at 211 pays the common 2-factor.
The gcds of the two odd scalar periods with each other and
with the full return order divide 3, and both chosen
addresses are zero there. The index digit moduli are
coprime to the other clocks. This proves CRT compatibility
for all exponents. At the native anchor \(j=327612\),
which is 21 modulo 297 and zero modulo 1187, the exact
shift-10 residue modulo \(1187^2\) is \(236\cdot1187\).
The full matrix \(T^{297\cdot1187}\) is the identity
modulo \(1187^2\). The locked digits for shifts 2 and 6
are \(92\cdot211\bmod211^2\) and
\(47538\cdot97843\bmod97843^2\). Thus a common multiple
of all lock moduli preserves all three exact depths and
the original full return. Since \(16\mid j\), the
odd part of \(R_{10}\) is \(1\bmod4\). The exact
odd depth at 1187 also forces a second inert prime there,
which can be held at its actual depth by enlarging the
step.

For the base control \(M=29^2 47^2 2^{11}=3804710912\)
the exact full order is 10467840. The replay verifies
the common original return \(J=19957768089026388943065600\)
and period \(L=21948515196167894366799360\).
It also verifies a mixed larger tuple of exponents.

For a sharp adverse phase control, multiply that base modulus
by 27. Its exact full order becomes 31403520, with a new
factor 9 because \(\operatorname{ord}_{27}(T)=9\).
Neither of the two 1187 addresses is zero modulo 9.
The replay keeps the original 211 and 97843 digits at a
full return of this new modulus, while 1187 misses at every
full return. This leaves other shift-10 witnesses outside
the scope of that countercontrol.

Run `python3 -I -B -O replay.py` or
`python3 -I -B -O replay.py a b c` for a chosen family member.
There is no GitHub write. The proof covers the three selected
hard shifts on the displayed actual family. It does not claim
an induction over all unpaid quotients or a resolution of the
full original label menu.

Read-only pins:
- JR3_unpaid47_matrix_gcd.zip,
  SHA-256 b84c889e9ea8b1e6926a6da64a3b560ef09cc29fa059820aab657774d220174b.
- JR3_double_clock_quotient_obstructions.zip,
  SHA-256 a2f7d763b301993fd20937ca4325010cc85249838234de78e80e25df2c29fd1d.
- Draft #3569, the native cofinal full-return background,
  exact head d60451eee997c05a936afb636c46af5f9a0eefb5.
  https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md

Published matrix-gcd and double-clock inputs: [#3630](https://github.com/Samsen879/a303656/blob/d2faf8c617c8df894670f48725ec0077f159fb25/analysis/jr3-factor-free-unpaid-clock-gcd/PROOF.md) and [#3624](https://github.com/Samsen879/a303656/blob/b9fc2d1dff7228734ef33a0fbe254bd8357ce474/analysis/jr3-double-clock-quotient-obstructions/PROOF.md).
