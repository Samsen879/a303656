# A rational obstruction for the c = 4462 chart

## 1. Exact statement

There are **no rational numbers** X,Y,Z satisfying

\[
 X^2-250Z^2=1,\qquad Y^2-89276Z^2=-19909439. \tag{1}
\]

Consequently, for every integer n≥0, with

\[
 X_n+Z_n\sqrt{250}=(39480499+2496966\sqrt{250})^n,
\]

there is no rational Y such that

\[
 100Z_n^4+36Z_n^2+5=(10Z_n^2-4462)^2+Y^2.
\]

This excludes the entire c=4462 chart, and hence its intersection with the frozen n=E+St family. The theorem concerns this chart only. It does not assert that the quartic W(Z_n) is never a sum of two integer squares with a different first coordinate, or that A303656 has only nine terms.

The two equations in (1) have solutions over every Z_p and over R. Thus the rational obstruction below is a genuine local–global failure for the genus-one curve. The already verified Z=408 norm point is compatible with this: W(408)=1660178²+121825², but 1+250·408²=41616001 is not a rational square.

The proof uses Fisher's explicit Cassels–Tate pairing. No reported Mordell–Weil rank, guessed generator, finite search bound, or PARI Selmer matrix is part of the proof.

## 2. The one external arithmetic theorem

Tom Fisher, *On binary quartics and the Cassels–Tate pairing*, Research in Number Theory **8** (2022), article 74, DOI 10.1007/s40993-022-00376-z, published 28 September 2022:

https://link.springer.com/content/pdf/10.1007/s40993-022-00376-z.pdf

We use Section 2 (binary quartic invariants and their Selmer group law), Theorem 3.1 (explicit pairing), Remark 3.2(vi) (any square root in the split étale algebra may be used), Remark 3.3 (the finite set of places), and Section 4 (a nonzero pairing obstructs a rational point). These assertions are unconditional.

For a binary quartic f=(a,b,c,d,e), meaning

\[
 f(x,z)=ax^4+bx^3z+cx^2z^2+dxz^3+ez^4,
\]

put

\[
 I=12ae-3bd+c^2,\quad J=72ace-27ad^2-27b^2e+9bcd-2c^3.
\]

Write L=Q[φ]/(φ³−3Iφ+J). Its cubic invariant is exactly

\[
 z(f)=\frac{4a\phi+3b^2-8ac}{3}. \tag{2}
\]

For everywhere locally soluble quartics with the same I,J, their Selmer group law is multiplication of these invariants modulo squares in L. A globally soluble quartic has zero image in Sha, so its Cassels–Tate pairing with every locally soluble quartic is trivial. The pairing is alternating and bilinear.

For f₁,f₂,f₃ with z(f₁)z(f₂)z(f₃)=m², Fisher's theorem forms a quadratic γ(x,z) from the coefficient of φ² in

\[
 \frac{m}{z(f_1)}H_1(x,z).
\]

It gives the pairing as the product of Hilbert symbols

\[
 \langle f_1,f_2\rangle=\prod_v(f_2(1,0),\gamma(x_v,z_v))_v, \tag{3}
\]

where f₁(x_v,z_v) is a local square and γ(x_v,z_v)≠0. Multiplying γ by a fixed nonzero rational number does not change the product, by Hilbert reciprocity.

## 3. Reduction of (1) to a binary quartic

Let D=89276 and M=19909439. Parametrize the first conic by

\[
 X=\frac{p^2+250q^2}{p^2-250q^2},\qquad
 Z=\frac{2pq}{p^2-250q^2}.
\]

Its denominator is nonzero for rational (p,q)≠(0,0). Every rational solution with X≠−1 is obtained by p=X+1,q=Z. If X=−1, then Z=0 and Y²=−M, which is impossible over Q. Hence (1) has a rational point if and only if the binary quartic

\[
 F(p,q)=-Mp^4+(500M+4D)p^2q^2-62500Mq^4 \tag{4}
\]

is a rational square for some nonzero rational pair (p,q).

Apply the invertible rational substitution (p,q)=(x+z,x). The resulting properly equivalent quartic is

\[
 G=(-1234404770335,19830515452,9835619970,-79637756,-19909439). \tag{5}
\]

Thus it suffices to prove that G has no rational point.

## 4. Exact quartic data

All the following coefficient rows have the same invariants

\[
 I=396392871162548922816,
\qquad J=15784060915137480529782977206272.
\]

Use fixed labels Q,R,S,U,V,T:

| Label | a | b | c | d | e |
|---|---:|---:|---:|---:|---:|
| Q | −763136464 | 6822856472 | −12918387648 | −10416859384 | −1778834576 |
| R | −4223779975 | 1708399720 | 9695960724 | −1995706544 | −5764047548 |
| S | 290018441 | 423879344 | 10186869684 | 7331508320 | 86759880100 |
| U | −450438355152560951 | −3603506861130640596 | −10810520633167304478 | −14414027563983480972 | −7207013801901893639 |
| V | 499108225 | −18059360 | 9955297044 | −180576704 | 49637650436 |
| T | 204752066206015025 | 19909082380 | 9954541674 | 484 | 121 |

The split étale algebra has the three roots, in this fixed order,

\[
 r_1=-39819235104,\quad r_2=19909081896,\quad r_3=19910153208.
\]

The checker verifies r_i³−3Ir_i+J=0, distinctness, and the invariants of every row, including G. It verifies the prime support through the exact identity

\[
 \frac{16(4I^3-J^2)}{27}
 =2^{24}5^6 11^6 2029^2 4271^2 52973^2 1809949^2. \tag{6}
\]

The extra factor 16 in this convention is immaterial for odd-prime good reduction; 2 is explicitly treated. Every prime displayed in this note is certified by trial division in the checker.

T is globally soluble because T(0,1)=121. Its original even quartic was 121x⁴+9954540948x²z²+204752056251473956z⁴; the checker also verifies the coordinate substitution giving T.

## 5. All-place solubility of the auxiliary quartics

The following are affine x/z values at which the corresponding quartic is a nonzero square in Q_p. Each assertion is checked by an exact p-adic valuation and unit test.

| p | Q | R | S | U | V |
|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 1 | 1 | 2 | 1 |
| 5 | 2 | 617 | 1 | 0 | 2 |
| 11 | 9 | 9 | 9 | 1/34 | 1/22861 |
| 2029 | 531 | 1534 | 1996 | 1311 | 1674 |
| 4271 | 81 | 1/3032 | 3060 | 2933 | 3007 |
| 52973 | 20591 | 25891 | 5552 | 42114 | 46684 |
| 1809949 | 1544921 | 1116164 | 1/1455325 | 1/805629 | 1222853 |

For every other odd prime, (6) gives good reduction. The smooth projective double cover of P¹ defined by each quartic has genus one. Hasse–Weil gives at least p+1−2√p>0 points over F_p, and smooth Hensel lifting gives a Q_p-point. This covers all primes, including 3 and 7; the checker includes extra explicit choices at those two primes as well.

Real points are certified by positive values at

\[
 Q(19/4)>0,\quad R(13/11)>0,\quad S(0)>0,\quad
 U(-400021/200000)>0,\quad V(0)>0.
\]

Hence Q,R,S,U,V are everywhere locally soluble. T is globally soluble.

G is also everywhere locally soluble, directly within the same certificate: take x/z=0 at p=2,5,2029,4271,52973; x/z=1 at p=11; and x/z=1/688039 at p=1809949. Each value is a nonzero p-adic square. For example the 11-adic value has valuation 2 and unit residue 1. The positive value G(5/74)=54104487041/29986576 supplies a real point. All other primes follow from the common good-reduction/Hasse argument above. Thus the rational obstruction certificate is self-contained apart from the stated theorems. Separately, `local_4462.md` and `local_4462.py` establish the stronger integral affine Z_p-point statement for the original equations.

For the Hasse–Weil and smooth Hensel statements, an author-hosted primary exposition is Michael Stoll, *Arithmetic of Hyperelliptic Curves*, SS2019, Theorem 3.12 and Corollary 3.11, PDF p15:

https://www.mathe2.uni-bayreuth.de/stoll/teaching/ArithHypKurven-SS2019/Skript-ArithHypCurves-pub-screen.pdf

## 6. The exact class identity

In the ordered components r₁,r₂,r₃, the squareclasses of the cubic invariants are:

| Quartic | Component 1 | Component 2 | Component 3 |
|---|---:|---:|---:|
| G | 818993535196334 | 3672386521 | 918113097614 |
| Q | 234905 | 10145 | 95324449 |
| R | 1165406 | 1 | 1165406 |
| S | −22 | −4058 | 22319 |
| T | −199094390 | −36723865210 | 22319 |

Componentwise multiplication proves

\[
 [G]=[Q]+[R]+[S]+[T]. \tag{7}
\]

The certificate does not depend on the factorization implicit in this table: it evaluates the exact rational invariants (2) and verifies, with integer square roots, that each component of z(G)z(Q)z(R)z(S)z(T) is a nonzero rational square. Thus the relation is checked directly in L×/(L×)².

## 7. Construction of the two Fisher quadratics

For the pair (R,Q), use U as the third quartic. For the pair (S,Q), use V. In each case the checker verifies that z(f₁)z(Q)z(f₃) is a square in each of the three rational components. Choose the positive rational square root in each component; this is allowed by Fisher's Remark 3.2(vi).

The computation of γ is independently implemented as follows. For f₁=(a,b,c,d,e), 36 times Fisher's H at φ=r is the quadratic with coefficients

\[
 \begin{aligned}
 H_{r,2}&=48ar+12(3b^2-8ac),\\
 H_{r,1}&=24br+24(bc-6ad),\\
 H_{r,0}&=-8r^2+8cr+8c^2-96ae-12bd+8I.
 \end{aligned}
\]

The coefficient of φ² in the unique quadratic interpolation of `(m_r/z(f₁)(r))H_r` at the three r_i is

\[
 \sum_{i=1}^3
 \frac{m_{r_i}H_{r_i}}{z(f_1)(r_i)\prod_{j\ne i}(r_i-r_j)}.
\]

After multiplication by a nonzero rational scalar and choosing positive leading coefficient, the two primitive integral quadratics are

\[
 \Gamma_R(x,z)=76631864863978444325x^2
 -15678276979476615600xz-91039988620426306492z^2,
\]

\[
 \Gamma_S(x,z)=394833833014x^2+261402577774xz+6810819690797z^2.
\]

All interpolation arithmetic uses exact fractions. There is no floating-point approximation in the certificate.

## 8. The finite Hilbert-symbol product, with no omitted places

The second quartic in both pairings is Q, whose leading coefficient is

\[
 a_Q=-763136464=-16\cdot47696029.
\]

Set

\[
 \mathcal S=\{2,3,5,7,11,2029,4271,52973,1809949,47696029\}.
\]

Both Γ_R and Γ_S have integer coefficients with content 1. Outside S the prime is at least 13, both quartic discriminants are units, and a_Q is a unit. Hasse–Weil supplies more than four points on the smooth projective quartic. A nonzero homogeneous quadratic Γ vanishes at at most four geometric points of this genus-one double cover. Therefore a smooth residue point can be chosen where Γ is a unit. Its lift contributes Hilbert symbol +1, because the two Hilbert-symbol entries are odd-prime units. This is precisely the omitted-place argument of Fisher's Remark 3.3; it covers every prime outside S.

At the primes in S use these exact rational x/z values:

| p | R choice | S choice | (a_Q,Γ_R)_p | (a_Q,Γ_S)_p |
|---:|---:|---:|:---:|:---:|
| 2 | 1 | 1 | +1 | +1 |
| 3 | 0 | 0 | +1 | +1 |
| 5 | 617 | 1 | +1 | +1 |
| 7 | 43 | 2 | +1 | +1 |
| 11 | 9 | 9 | +1 | +1 |
| 2029 | 1534 | 1996 | +1 | +1 |
| 4271 | 1/3032 | 3060 | +1 | +1 |
| 52973 | 25891 | 5552 | +1 | +1 |
| 1809949 | 1116164 | 1/1455325 | +1 | +1 |
| 47696029 | 1676067 | 40440681 | +1 | +1 |

The code verifies that R or S is a nonzero local square at each listed choice and that Γ is nonzero. The symbol checks admit this simpler exact explanation, independently reproduced from the recorded rational values:

- At p=2, both Γ values have valuation 0 and odd unit 1 modulo 8, so each is a square in Q_2.
- At p=47696029, both Γ values have valuation 0 and quadratic-residue unit, so each is a square in Q_p.
- At p=5, a_Q has valuation 0 and quadratic-residue unit, so a_Q is a square in Q_5.
- At every other odd prime in S, both a_Q and the Γ value are units, so their Hilbert symbol is +1.

More specifically, Γ_R has valuation 0 at every prime in S; Γ_S has valuation 0 except at 5, where its valuation is 1. These assertions can be checked without any general Hilbert-symbol implementation. The longer checker also evaluates the standard valuation formulas as an independent arithmetic route. These are genuine p-adic points: the quartic values satisfy the full valuation/unit square criterion, not just a residue test for which lifting is assumed.

At the real place, R(13/11)>0 and Γ_R(13/11)<0. Since a_Q<0, the real contribution is −1. For S, choose x/z=0: S(0)>0 and Γ_S(0)>0, so the real contribution is +1. Hence

\[
 \langle R,Q\rangle=-1,\qquad \langle S,Q\rangle=+1. \tag{8}
\]

Finally, alternatingness gives ⟨Q,Q⟩=+1, and the rational point on T gives ⟨T,Q⟩=+1. Bilinearity, (7), and (8) yield

\[
 \boxed{\langle G,Q\rangle=-1}.
\]

A rational point on G would give a trivial class in Sha and force this pairing to be +1. Therefore G(Q)=∅, and the exact equivalence in Section 3 proves (1).

## 9. Reproduction and provenance

Run:

```sh
python3 fisher4462_exact.py
python3 local_4462.py
```

The first program uses only `fractions`, `math`, and `functools`. Its assertions verify all finite arithmetic in Sections 3–8. The infinite quantifiers are discharged by the stated Hasse–Weil/Hensel omitted-prime arguments and Fisher's theorem, not by a bounded search.

Discovery used PARI/GP 2.19.1, downloaded from the official source distribution. Its SHA256 was `419553b11ff8c3ecb8e9031b7d91d7cee003a5d721e685fcb499565c96fe2943`. Exact curve input was `ellinit([0,A+B,0,A*B,0])` with A=89276,B=−4977359750. The diagnostic call `ellrank(E,0)` returned `[1,1,2,[]]`. The source was locally instrumented solely to print intermediate quartics and local choices. These diagnostics motivated the certificate but are not premises of this proof: the final checker reconstructs its own invariants, split-algebra square roots, Fisher quadratics, local square tests, Hilbert symbols, and target class identity.

A rational quartic search through original denominator q=30000 found no point; it is not used in the proof. Complete cyclic Pell tests also give easy obstructions modulo 29,37,281 for integer β-powers. Those orbit congruences do not contradict the raw curve's everywhere local solubility, and they are not used in the rational theorem proved here.
