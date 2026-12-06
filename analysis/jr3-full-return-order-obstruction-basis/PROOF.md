# Exact order normal form for a finite native witness panel

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t,\ n_j=70u_j^2+4,\ R_b(j)=n_j-b\).
Write \(\lambda=4+\sqrt{15}\) and
\(Y_j=\lambda^{2j+1}\). The original identity is
\(R_b(j)=18-b+7(Y_j+Y_j^{-1})\).
For shifts \(b=2,6,10\) the scalar targets
\(\beta_b,\beta_b^{-1}\) solve \(7Y^2+(18-b)Y+7=0\).
We work with actual scalar addresses at good inert witness
primes \(p\equiv3\bmod4\) away from \(2,3,5,7,11,13\).
For each chosen prime its two phases are
\(a,-1-a\bmod h\), \(h=\operatorname{ord}_{p}(\lambda^2)\),
and the targets are distinct. In particular \(p\nmid h\).
The selected witness primes for distinct shifts are distinct.
The return order \(k\) always means the full matrix order
\(\operatorname{ord}_M(T)\) for an actual modulus \(M\).

## 1. An oriented scalar choice gives explicit exponent caps

Choose one actual witness and one phase per role from a
fixed finite panel. First use the selectable-orientation CRT
on the witness clocks alone, with no return anchor.
If incompatible, discard the choice. Otherwise it gives
\(j\equiv e\bmod H\), \(0\le e<H\), where \(H\) is the
least common multiple of the selected scalar periods.
The scalar full-return test is exactly
\(\gcd(k,H)\mid e\). For each \(q\mid H\), this imposes
\(v_q(k)\le v_q(e)\) when \(v_q(e)<v_q(H)\). Use
\(v_q(0)=+\infty\). It imposes no constraint at
a prime where \(v_q(e)\ge v_q(H)\).

Here is an exact way to add the odd-depth restrictions.
At a selected witness \(p\) with shift \(b\), period \(h\),
and chosen phase \(a\), put \(w=v_p(y_{2h})\ge1\), where
\(\lambda^m=x_m+\sqrt{15}y_m\). Let \(c=v_p(H)\).
The exact residual step identity on its root class is
\[
 v_p(R_b(j+h r)-R_b(j+h r'))=w+v_p(r-r')\quad(r\ne r').
\]
To see this, the norm equation forces the real part of
\(\lambda^{2h}-1\) to have depth \(2w\), and the leading
imaginary term acquires \(v_p(r-r')\) under odd-prime binomial
lifting. In the original residual its multiplier is
\(7\sqrt{15}(Y-Y^{-1})\), a scalar unit by distinctness of
the targets and \(p\nmid 30\). Negative differences use
the inverse, which negates the leading term.
Consequently, on the common scalar progression of step
\(L=\operatorname{lcm}(H,k)\), any valuation below
\(w+v_p(L)\) is frozen. If the residual is zero at that
precision, its quotient by \(p^{w+v_p(L)}\) is an isometry
in the step parameter and is bijective on each finite
\(p\)-power residue ring. One can prescribe a unit or a
value of depth one in that quotient to obtain finite odd
valuation. The choices for distinct witness primes
combine by CRT.

There are two possibilities at the witness.

* If \(v_p(e)<c\), the scalar constraint already forces
  \(v_p(k)\le v_p(e)\). The lift truncation is \(w+c\)
  at the fixed witness-only address \(e\). Discard the
  branch if \(R_b(e)\) has a smaller even valuation.
  Otherwise this witness adds no bound.

* If \(v_p(e)\ge c\), put \(s=\max(c,v_p(k))\).
  The truncated residual for every scalar full return
  equals that at the unique local class
  \(j_s\equiv a\bmod h,\ j_s\equiv0\bmod p^s\), computed
  modulo \(p^{w+s}\). This uses \(p\nmid h\) and the
  step identity. As \(s\) increases these classes nest.
  There is a finite terminal depth \(t\) in these
  truncations, with the following explicit bound.

For the bound define the nonzero integer
\[
 K_{b,h}=7^h\bigl(\lambda^h+\lambda^{-h}
                    -\beta_b^h-\beta_b^{-h}\bigr).
\]
It is integral by the trace recurrences for the two
pairs \(7\lambda,7\lambda^{-1}\) and \(7\beta_b,7\beta_b^{-1}\),
with product 49 and traces 56 and \(b-18\).
It is nonzero by the factorization
\[
 K_{b,h}=(7\lambda)^h
 \bigl((\beta_b/\lambda)^h-1\bigr)
 \bigl((\beta_b^{-1}/\lambda)^h-1\bigr).
\]
Neither ratio is a root of unity: otherwise \(\beta_b\)
and its inverse would be integral units and their rational
trace \((b-18)/7\) would be an integer.

Let \(B=v_p(K_{b,h})\).
For any \(t'\le w+s\), if \(p^{t'}\mid R_b(j_s)\) then
\(p^{t'}\mid K_{b,h}\). In fact
\(\lambda^{2h j_s}\equiv1\bmod p^{w+s}\) by binomial
lifting, so \(Y_{j_s}^h\equiv\lambda^h\) at that precision.
Meanwhile \(Y_{j_s}+Y_{j_s}^{-1}\equiv
\beta_b+\beta_b^{-1}\bmod p^{t'}\).
Taking the \(h\)-th trace polynomial in this last equality
gives the claim. Thus at
\(s_0=\max(c,0,B+1-w)\) the truncation is nonzero and has
valuation \(t\le B\). The step identity makes \(t\)
the terminal depth and determines all smaller truncations.

If this terminal depth is odd, it adds no constraint.
If it is even, the necessary and sufficient condition
is \(w+\max(c,v_p(k))\le t\): at greater precision the
even valuation freezes, and up to that precision one
can lift. If \(w+c>t\) discard the branch, and otherwise
impose \(v_p(k)\le t-w\).

These tests prove an exact normal form: **each surviving
oriented choice is feasible for a box of return orders
described by finitely many upper bounds on prime
exponents**. Only clock primes and selected witness
primes can occur in its bounds. Its criterion includes
all odd lifts, by the parameter CRT on the chosen
scalar progression. Neither a trace-only target nor a
return period in a scalar projection is used in place
of the original inputs.

## 2. Uniform finite obstruction basis

A cap \(v_q(k)\le C\) amounts to forbidding divisibility
by \(q^{C+1}\). For each surviving oriented choice let
\(F\) be its finite set of forbidden prime powers.
Its failure is the union of the conditions \(f\mid k\),
\(f\in F\). The whole panel fails exactly if \(k\) is
divisible by an lcm formed by taking one forbidden
power from each surviving choice. Retain only minimal
lcms under divisibility. This produces a finite
obstruction basis. The computation is composable:
start at \(\{1\}\), take lcms with the next set \(F\),
and remove multiples after each step. A discarded
multiple can never contribute a new minimal lcm later.
An unconstrained surviving choice gives an empty
obstruction basis, while zero surviving choices give
the basis \(\{1\}\). The result is exact for all actual
return orders. The argument does not assert a
polynomial bound on the number of orientations or
minimal lcms.

## 3. Five minimal obstructions for the existing native menu

Keep the existing candidates, without adding primes:
\[
 S_2=\{211,179\},\qquad S_6=\{97843\},\qquad
 S_{10}=\{107,1187,283\}.
\]
Their actual scalar phases and prime-square digits are:

| Shift | Prime | Period \(h\) | Two actual addresses | Units at the addresses with \(j=0\bmod p\) |
|---:|---:|---:|---|---|
| 2 | 211 | 106 | 56,49 | 92,178 |
| 2 | 179 | 89 | 32,56 | 37,32 |
| 6 | 97843 | 48921 | 48645,275 | 47538,73724 |
| 10 | 107 | 27 | 1,25 | 13,101 |
| 10 | 1187 | 297 | 21,275 | 236,597 |
| 10 | 283 | 141 | 42,98 | 122,117 |

The replay certifies all scalar orders, root addresses
and exact units. Across different shifts no selected
prime divides another selected scalar period. Hence
\(j=0\bmod p\) at each selected witness can always be
added to an already compatible scalar/full-return
solution. It preserves the verified residual digit
and gives exact depth one for every admissible
return order, even if \(k\) contains high powers of
the witness prime itself.

The exact arbitrary-order classification can also be
read directly from these phases:

- At shift 2, 211 is usable precisely when \(53\nmid k\),
  by its even address, and 179 precisely when \(89\nmid k\).
  These scalar periods are coprime to the periods of
  the other two shifts. Thus \(53\cdot89\mid k\) blocks
  shift 2.
- The shift-6 phase 48645 is available precisely when
  \(709\nmid k\). Its reflected phase 275 furthermore
  requires \(3\nmid k\) and \(23\nmid k\).
  Their residues modulo 3 are respectively 0 and 2.
- Both 107 phases are \(1\bmod3\), so this prime can
  never coexist with 97843 regardless of \(k\).
  Both remaining shift-10 periods have gcd exactly 3
  with 48921. For 1187, the 21 branch pairs with
  48645 and requires \(9\nmid k,\ 11\nmid k\).
  Its 275 branch pairs with the reflected shift-6
  branch and requires \(3\nmid k,\ 23\nmid k\).
  For 283, phase 42 pairs with 48645 whenever
  \(47\nmid k\); the reflected pair adds no coverage.

Thus the panel succeeds at the full order \(k\) if
and only if **none of**
\[
                     423,\quad709,\quad1551,\quad4717,\quad11891
\]
divides \(k\). The three mixed shift-6/10 failures are
\(47\cdot9,\ 47\cdot3\cdot11,\ 47\cdot11\cdot23\);
the other two are \(709,\ 53\cdot89\).
This is the five-element minimal antichain, also
computed independently from the generic normal form.
In particular on orders divisible by \(11\cdot23\),
the repaired panel succeeds exactly when
\(47\nmid k,\ 709\nmid k,\ 53\cdot89\nmid k\).
The obstruction \(47\cdot11\cdot23\) is a uniform
limit to that repair throughout the entire mixed
order class. Other witness primes are outside this
finite-panel conclusion.

Every listed minimal obstruction is attained by an
actual full order with no other minimal obstruction
active: for an entry \(d\) take \(M=y_d\).
Indeed the order modulo \(y_d\) is \(2d\) for \(d\ge2\).
The norm-one identity gives a return at \(2d\);
a proper order divides \(2d\) and is at most \(d\).
An order \(v<d\) would force \(y_d\mid y_v\) from the
two off-diagonal entries (3 and 5 are coprime).
At \(d\), \(3y_d<x_d-1<4y_d\) excludes a return.
All five divisors are odd and incomparable, so these
actual controls prove that no item is redundant on
the space of real full-return orders.
Three positive controls isolate the three routes:
\(k=282\) uses 1187 at phase 21, \(k=1034\) uses
1187 at phase 275, and \(k=506\) uses 283 at phase 42.
Each is realized by \(M=y_{k/2}\) and the replay
checks exact original depth one at the three shifts.

## Replay and sources

Run python3 -I -B -O replay.py. It builds the
obstruction basis from all checked orientations and
finite terminal-depth computations, independently
checks the five negative actual orders, and replays
the three positive routes. It uses only the listed
known primes. Predecessor
JR3_selectable_witness_compatibility.zip,
SHA-256 cd024a537cb0ce72dc2d7f2ac6c3d2e0e0959fd17c9b96c4dbb14d23efbe2ed8.
For standard cyclic finite-field facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Public immutable predecessor: [#3658 selectable witness graph](https://github.com/Samsen879/a303656/pull/3658). Separate finite compiler cross-check: `python3 -I -B independent.py` compares direct pairwise CRT on 25,000 orders. This sweep is not the proof of the unrestricted-order claim.
