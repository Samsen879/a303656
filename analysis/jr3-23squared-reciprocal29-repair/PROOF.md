# Reciprocal conductor test and the order-29 repair beyond \(23^2\)

Let \(T=\begin{pmatrix}4&3\\5&4\end{pmatrix}\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4\),
\(\lambda=4+\sqrt{15}\), \(g=\lambda^2\), and
\(\beta=(-6+\sqrt{-13})/7\).
The original shift-6 equation is
\(n_j-6=12+7(Y+Y^{-1})\) at \(Y=\lambda^{2j+1}\).
Thus its two roots are \(\beta,\beta^{-1}\).
At a good inert rational prime \(p\equiv3\bmod4\)
away from \(2,3,5,7,11,13\), a hit requires
\((15/p)=(-13/p)=\epsilon\) by Frobenius.
The two targets and \(\lambda\) are then in
the same cyclic torus of order \(N=p-\epsilon\).
An oriented mark \(\eta=\beta/\lambda\) is actual
when \(g^a=\eta\) for a literal scalar address \(a\).
Its mate \(\eta'=\beta^{-1}/\lambda=g^{-1}\eta^{-1}\)
has the reflected address \(-1-a\).
Every return order \(k\) below is a full matrix order.

The even cofinal slice under discussion has
\[
 2\cdot3\cdot5\cdot23^2\cdot47\cdot89\cdot709\cdot698471\mid k,
 \qquad 9\nmid k,\quad11\nmid k,\quad53\nmid k .
\]
The retained phases are \(j=56\bmod106\) and
\(j=21\bmod297\), equivalently \(j=20514\bmod31482\).
In particular the even full return selects the
56 rather than 49 branch of 211.

## 1. Exact higher-conductor and terminal tests from the mate

Let \(h=\operatorname{ord}(g)\), \(m=\operatorname{ord}(\eta)\)
and \(m'=\operatorname{ord}(\eta')\) at an actual mark.
For any \(\ell\mid m\) put \(u=v_\ell(m)>0\).
To tolerate \(v_\ell(k)=b\ge1\) the necessary and
sufficient \(\ell\)-local return condition is
\[
       v_\ell(h)\ge u+b
       \quad\Longleftrightarrow\quad
       v_\ell(m')\ge u+b .
\]
The left side follows since
\(u=v_\ell(h)-v_\ell(a)\).
For the equivalence use \(g^{-1}=\eta\eta'\):
if one order has strictly larger \(\ell\)-part,
the product has that part; if both parts are
less than \(u+b\), so is the product.
This is an exact higher-conductor test **from the
opposite marked order**. It extends to each prime
of a mixed selected label. With only the ambient
torus order available, it rejects if \(v_\ell(N)<u+b\).
Otherwise it is the power test
\[
             (\eta')^{\,N/\ell^{u+b-1}}\ne1 .
\]
It does not factor the prime-to-\(\ell\) part of \(N\).
The other scalar phases and original odd lift
still require their own checks. In particular if
both marks have the same \(\ell\)-part \(\ell^u\),
neither can pay even one \(\ell\) in an actual return.
This rules out an entire tied-conductor class,
regardless of prime height.

There is also an exact parity rule when both actual
marks have the **same full order \(m\)**. In that
case \(h=m\): the product order divides \(m\) and
each mark order divides \(h\). Put \(w=v_p(g^h-1)\),
\(\tau=v_p(\eta^m-1)\), \(\tau'=v_p((\eta')^m-1)\),
at the marked unramified place. Let
\[
 C_d=7^d(\lambda^d+\lambda^{-d}-\beta^d-\beta^{-d}),
 \qquad
 P_m=(7\lambda)^{\varphi(m)}\Phi_m(\eta)\Phi_m(\eta').
\]
The \(C_d\) are trace integers with initial traces
56 and \(-12\), and product 49 in each recurrence.
The Möbius product of the \(C_d\) over divisors of
\(m\) gives \(P_m\), and for the prime label used
below \(P_m=C_m/C_1\).
At our good prime both selected cyclotomic factors
have valuations \(\tau,\tau'\), since at exact order
\(m\) all lower factors are units. With
\(D=v_p(P_m)=\tau+\tau'\), the unordered depths are
exactly
\[
 \{\tau,\tau'\}=
 \begin{cases}
 \{D/2,D/2\},&D\le 2w,\\
 \{w,D-w\},&D>2w.
 \end{cases}
\]
In fact \((1+(\eta^m-1))(1+((\eta')^m-1))=g^{-m}\).
If the two depths differ, the lower is \(w\);
if equal, their common depth is at most \(w\).
This proves both cases. The even valuation of a
rational primitive factor can therefore certify
two **odd** terminal depths. In the unequal case
one must still determine orientation if the two
parities differ.

## 2. Exact order-29 factor and a real witness

We use one structurally chosen prime label, 29.
The literal \(R_6(8)\) contains 59, whose actual
shift-6 mark has order 29. Its scalar period is
coprime to the retained phases, so this is an
independent exterior clock for the \(23^2\)
remainder. The primitive factor also tests whether
this label can pay even one 29, using the higher
conductor criterion rather than a prime scan.

The exact factorization is
\[
 P_{29}=59^2\cdot10499\cdot195923593\cdot82394618287
                         \cdot7807955985265670090369 .
\]
The replay certifies the large prime by a full
Lucas certificate and the others by trial division.
The only good inert prime factors are 59, 10499 and
82394618287. All three have split tori, each with
\(v_{29}(p-1)=1\). Thus **no good inert primitive
order-29 mark can pay a factor of 29** in the
full return, independently of higher lifts.
At 10499 the actual scalar order is 181,
so its primitive factor does not occur in the
original orbit. At 82394618287 the actual period is
41197309143 and phase 35514921675 has marked order
29; it likewise has no higher 29-conductor.

At 59 the exact scalar period is 29 and the
shift-6 addresses are \(8,20\bmod29\).
Both marks have order 29. The rational primitive
valuation is \(D=2\), and \(g^{29}=\lambda^{58}\)
has \(w=1\), certified at \(59^2\).
The rule above gives \(\tau=\tau'=1\).
This genuinely uses both marked branches: treating
\(v_{59}(P_{29})=2\) as the selected parity would
reject the witness incorrectly.
At \(j=0\bmod59\) the original units are 21 and
30, respectively, both at depth one.

## 3. Actual repair and minimized basis

On the even \(5\cdot698471\cdot23^2\)-divisible
cofinal slice, 59 in its shift-6 role repairs
**every actual order with \(29\nmid k\)**. It
pairs with the unchanged 211 and 1187 phases via
\[
 j=0\bmod k,\quad j=56\bmod106,\quad
 j=8\bmod29,\quad j=21\bmod297,\quad
 j=0\bmod211,59,1187 .
\]
The new period is coprime to both retained
periods, and the new digit is independent.
These lock all three original prime-square residues.

For a literal full-return control put
\[
 M=\operatorname{lcm}(y_3,y_5,y_{529},y_{47},y_{89},
                            y_{709},y_{698471}),\qquad
 \lambda^d=x_d+y_d\sqrt{15}.
\]
The full order at \(y_d\) is \(2d\) for \(d\ge2\):
the norm identity gives that return; a proper
order divides \(2d\) and is at most \(d\).
Below \(d\), \(y_d\mid y_v\) would contradict
monotonicity, and at \(d\) the inequality
\(3y_d<x_d-1<4y_d\) excludes identity.
Consequently the actual full order here is
\(k=32874518889923190\).
At \(j=72278574520603742910360000390\) the actual
units at shifts \(2,6,10\) are \(92,21,236\),
all at exact depth one. Adjoining \(y_{29}\)
gives actual order \(29k\), where both phases
of 59 fail the scalar return.

The previous basis was
\(\{423,1551,4717,50633235,14014154265,184688308370355\}\).
For all actual full orders, 59's new shift-6
role works whenever \(29\nmid k\) and the two
unchanged shift menus are individually feasible.
Its period and witness digit are coprime to their
periods and digits, and it imposes no other order
constraint. The unchanged shift-2/10 menu alone
has obstruction basis \(\{423,1551,4717\}\):
shift 2 fails at \(53\cdot89\mid k\), while
shift 10 succeeds if \(3\nmid k\), \(47\nmid k\),
or \(9\nmid k\) and \(11\nmid k\).
The original phase and digit checks are in the replay.
Consequently the exact minimized replacement basis is
\[
 \boxed{\{423,\ 1551,\ 4717,\ 1468363815,\
               406410473685,\ 5355960942740295\}} .
\]
The last three terms are 29 times the previously
nonintrinsic obstructions and remain incomparable.
The 29-divisible part of the stated slice remains
outside this repair, as do other possible witness
primes outside the finite menu.

## Replay and sources

Run python3 -I -B -O replay.py. It certifies the
primitive factor, exact marked parity, physical
full-order and depth-one controls, and the minimized
basis by the complete oriented menu. It performs
no prime search.
Predecessor JR3_698471_5_higher23_conductor.zip,
SHA-256 89de733697686e9cccf2a65677042567c644b7039f9c62a90a8ffb5a43c3250e.
For finite-field and cyclotomic background see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

[Immutable #3689 predecessor](https://github.com/Samsen879/a303656/blob/33cce3418addf80130555562ee1520eab7d98e0d/analysis/jr3-698471-5-higher23-conductor/PROOF.md) and [the independent Lean native lcm-order tool #3688](https://github.com/Samsen879/a303656/blob/4894f9fba20b8e35045a73f4725ecc2c964410bd/analysis/lean-exact-pell-lcm-3676-phase/README.md).
