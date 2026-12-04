# Marked quartic and octic tests for the original shift-10 orbit

Let \(T=\begin{pmatrix}4&3\\5&4\end{pmatrix}\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(n_j=70u_j^2+4\). Set
\[
s=\sqrt{15},\quad t=\sqrt{-33},\quad r=st/3,\quad
\lambda=4+s,\quad\beta=(-4+t)/7,\quad
\eta_\sigma=\beta^\sigma/\lambda\quad(\sigma=\pm1).
\]
At a good prime \(p\equiv3\bmod4\), meaning here
\(p\nmid2\cdot3\cdot5\cdot7\cdot11\), the original equation is
\[
p\mid n_j-10\quad\Longleftrightarrow\quad
\lambda^{2j+1}=\beta^\sigma\text{ for some }\sigma.
\]
This follows from \(5u_j+s v_j=\lambda^j(5+s)\),
\((5+s)^2=10\lambda\), and
\(n_j-10=8+7(\lambda^{2j+1}+\lambda^{-2j-1})\).
The two targets are distinct. Frobenius excludes the equation
unless \((15/p)=(-33/p)=\epsilon\): otherwise applying Frobenius to
the equation would force \(\beta=\beta^{-1}\). For the rest of
the proof assume the common sign. Then \(r\in\mathbb F_p\)
and both units lie in the same cyclic group \(G\) of order
\(N=p-\epsilon\), either \(\mathbb F_p^*\) or the norm-one group
in \(\mathbb F_{p^2}^*\).

## 1. Exact test with the original address retained

Write \(N=2^w N_{\mathrm{odd}}\). Put
\(t_\lambda=w-v_2(\operatorname{ord}_G\lambda)\), and for
\(0\le c\le w\) put
\(\chi_c(x)=x^{N/2^c}\). Its kernel is \(G^{2^c}\).
For an index progression \(j\equiv e\bmod D\), let
\[
 c=\min(w,t_\lambda+1+v_2(D)),\qquad
 q=h_{\mathrm{odd}}/\gcd(h_{\mathrm{odd}},D),\qquad
 h=\operatorname{ord}_G(\lambda^2).
\]
Here \(h_{\mathrm{odd}}\) is the odd part of \(h\). For the
specific sign \(\sigma\), the necessary and sufficient tests
for an index in that progression are
\[
\boxed{\quad
 \chi_c(\beta^\sigma)=\chi_c(\lambda^{2e+1}),\qquad
 (\beta^\sigma\lambda^{-(2e+1)})^{2^w q}=1 .
\quad}
\]
Indeed the target must lie in
\(\lambda^{2e+1}\langle\lambda^{2D}\rangle\).
If \(g\) generates \(G\) and \(\lambda=g^u\), then
\(\min(w,v_2(u))=t_\lambda\), with infinite valuation allowed
at zero. The powers \(g^{2Du}\) generate the \(2^c\)-power
subgroup in the 2-primary quotient. On the odd part their
order is \(q\). These two tests use the **same sign**.
A residue class of indices can always be shifted to
nonnegative integers by a common period.

For unrestricted indices take \(e=0,D=1\).
Its exact 2-primary test has the especially simple form
\[
v_2(\operatorname{ord}_G\beta)
    =v_2(\operatorname{ord}_G\lambda).
\]
If \(t_\lambda<w\), the required exponents of \(\beta^\sigma\)
are precisely those with valuation \(t_\lambda\), since
they must equal \(u\bmod 2^{t_\lambda+1}\).
If \(t_\lambda=w\) both projections must be trivial.
The test is independent of sign for an unrestricted index.
The separate odd test remains necessary.

An original **full matrix return** modulo an arbitrary
integer \(M\) uses \(e=0,D=k=\operatorname{ord}_M(T)\),
rather than a scalar period for \(M\). The group \(G\)
at the witness prime supplies the scalar index order \(h\).
These two orders have distinct roles.

## 2. Quartic and octic evaluation over the ground field

For \(x\in G\) with \(x\ne\pm1\), write \(B=x+x^{-1}\).
Then \(x\) is a square in \(G\) exactly when \(B+2\) is a
square in \(\mathbb F_p\). If \(a^2=B+2\), the root
\(y=(x+1)/a\) has trace \(a\) and square \(x\). In the
nonsplit case \(y^p=y^{-1}\), so the same formula works
in the norm-one group. Conversely, a square root in \(G\)
gives \(B+2=(y+y^{-1})^2\). At \(x=1\) all tests pass.
At \(x=-1\) the \(2^i\)-power test is \(i<w\).

For \(w\ge2\) the quartic test for \(x\ne\pm1\) is
successively to take \(a=\sqrt{B+2}\) in \(\mathbb F_p\)
and require \(a+2\) to be a square there. For \(w\ge3\)
the octic test continues with \(b=\sqrt{a+2}\) and
requires \(b+2\) to be a square. These statements follow by
applying the square test to the successive roots. At each
stage the choice of sign gives the same final answer:
if \(x\) is a \(2^i\)-power, any square root of \(x\)
lies in \(G^{2^{i-1}}\) because
\(-1\in G^{2^{i-1}}\) for \(i\le w\), and induction gives
the assertion. A root of \(x\ne\pm1\) at these stages
never equals \(\pm1\).

For \(\lambda,\beta\) the initial radicands are \(10,6/7\).
For a **marked** comparison at \(e=0\), apply the same
test to \(\eta_\sigma\), with initial radicand
\[
 \eta_\sigma+\eta_\sigma^{-1}+2
       =-6(3+\sigma r)/7 .
\]
The product of the initial radicands for the two marks is
\((48/7)^2\). For a nonzero \(e\), write
\(\lambda^{2e+1}=x+s y\); the initial radicand of
\(\beta^\sigma\lambda^{-(2e+1)}\) is
\(2+(-8x-6\sigma r y)/7\). These formulas retain the place
and the sign. A nonsquare initial radicand fails every
higher test.

There is also an unordered test for the 2-primary condition
alone. Let \(P_d(B)=x^d+x^{-d}\) when \(B=x+x^{-1}\),
using \(P_0=2,\ P_1=B,\ P_{d+1}=BP_d-P_{d-1}\).
At \(e=0\) at least one sign passes precisely when
\(P_{N/2^c}(-8/7)=P_{N/2^c}(8)\) modulo \(p\).
Two nonzero roots with equal trace are equal or inverse,
which proves the equivalence. A trace comparison alone does
not justify combining independently selected signs.

## 3. Uniform return constraints and the odd marked premise

Suppose \(w\ge3\) and \(\lambda\) is nonsquare in \(G\).
Square compatibility forces \(\beta\) nonsquare too.
Then:
- For unrestricted indices the 2-primary square test suffices.
- At an even full return period \(k\), the quartic test
  selects exactly one sign from the square-compatible pair.
  In fact \(\chi_2(\lambda)\) and \(\chi_2(\beta^\sigma)\)
  are primitive fourth roots, with opposite values at the
  two signs.
- For \(4\mid k\) the octic test is necessary. It rejects
  both signs precisely when the octic traces of \(\lambda\)
  and \(\beta\) differ. At \(w=3\), octic compatibility is
  the exact 2-primary test for every \(k\) divisible by 4.
  At higher \(w\), deeper character tests may still be needed.

More generally if \(4\mid\operatorname{ord}_G(\lambda)\)
and \(k\) is even, at most one sign can pass, since
\(\chi_c(\lambda)^2\ne1\). This remains valid when
\(\lambda\) is itself a square.

For a primitive marked ideal of positive **odd** label \(m\),
the residue order of \(\eta_\sigma\) equals \(m\), since
\(\eta_\sigma-1\) is a unit at a good prime (otherwise
\(64=0\bmod p\)). Thus its own 2-primary projection is
already trivial. At \(e=0\) that mark passes the 2-primary
test for every \(D\), without any lifting assertion.
At a nonzero address \(e\) the exact residual restriction is
\[
       2^{\min\{v_2(D),\,v_2(h)\}}\mid e .
\]
This follows by requiring the 2-primary projection of
\(\lambda^{2e}\) to belong to that of
\(\langle\lambda^{2D}\rangle\).
If \(4\mid\operatorname{ord}_G(\lambda)\), the opposite mark
has a nontrivial 2-primary projection by
\(\eta_+\eta_-=\lambda^{-2}\), so it fails at every even
full return clock. At primes compatible with a marked order
divisible by 33, the preceding Frobenius theorem gives
\(\epsilon=-1,\ (5/p)=-1\). Hence \(\lambda\) is square
at \(p\equiv3\bmod8\) and nonsquare at \(p\equiv7\bmod8\).
In the former case \(w=2\) and \(h\) is odd; in the latter
case \(w\ge3\) and the above one-sign selection applies.
This last statement uses the good-prime hypotheses and does
not infer prime existence.

## 4. Actual octic obstruction and two scope controls

The original index \(j=6\) gives
\(n_6-10=3125427046624=32p\) with the certified inert prime
\(p=97669595207\).
Here \(\epsilon=-1,\ w=3,\ (10/p)=-1\).
Choose the mark with \(r=64062579415\bmod p\) for which
\(\beta=\lambda^{13}\) (in the basis \(1,s\), \(\beta\)
has coordinates \(27905598630,57641556673\)).
Thus \(\eta_+=\lambda^{12}\), \(\eta_-=\lambda^{-14}\).
Their 2-primary orders are 2 and 4. Both marks are square.
At the quartic level only the plus mark survives.
At the octic level both fail. Explicitly the octic traces
\(\chi_3(x)+\chi_3(x)^{-1}\) are \(81149392331\) for
\(\lambda\) and \(16520202876\) for \(\beta\).

For the literal modulus \(M=6\), full matrix order is 6
and \(j=6\) is a full return with depth one at \(p\).
For \(M=12\), full matrix order is 12, so \(4\mid k\).
Both branches then fail modulo \(p\) at every full return.
Equivalently the two original index residues are \(6,-7\bmod h\)
and \(v_2(h)=2\); neither residue is \(0\bmod4\).
The same obstruction holds for every actual \(M\) with
\(4\mid\operatorname{ord}_M(T)\), including multiples of 12
and the \(2^a29^b47^c\) family with \(b,c\ge2\).
It eliminates this prime as witness on those moduli.
It gives no conclusion about other primes or even depths
at different moduli.

The previously certified \(1187\) plus mark has odd order 99
and the opposite mark has odd order 27, so the 2-primary
test places no restriction on their full-return clocks.
Its genuine depth-one witness at the common full return
modulo \(3804710912\) is preserved in the replay.
Adjoining 27 loses both marks because of the **odd** clock,
consistent with the same 2-primary behavior.

At \(12774719\), the split torus has \(w=1\) and the old
order-17 mark is odd, hence it passes the full 2-primary
test. But the actual scalar order divides 375727, prime
to 17. Neither sign can meet the original equation there,
and no lift can repair a miss modulo \(p\).

## Replay and sources

Run python3 -I -B -O replay.py. The new fixture is a single
original residual at index 6 with a prime and exact valuation
certificate. The replay also exhausts the elementary cyclic
2-primary comparison through order 64, and tests the nested
radical and direct character methods at the new prime.
The proof, rather than these finite controls, supplies the
uniform clock statements. Odd depth always needs a separate
calculation on the original residual.

Predecessor JR3_primitive_Frobenius_return_bounds.zip,
SHA-256 62c16382e401c60976f9b6f8a0b7ca1d6b119de2d37a6c2fb674666770b1b6e3.
For the standard cyclic finite-field and Frobenius facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Public Frobenius input: [#3644](https://github.com/Samsen879/a303656/blob/c66fd1bfb4cf502840a7834db3b98ecef9e65725/analysis/jr3-primitive-frobenius-clock-bounds/PROOF.md).
