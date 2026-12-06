# Joint shift-6 and shift-10 clocks on the original Pell orbit

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t,\ j\ge0\), and
\(n_j=70u_j^2+4=42v_j^2+32\).
Put \(s=\sqrt{15},\lambda=4+s,\ Y=\lambda^{2j+1}\).
Multiplication by \(\lambda\) acts as \(T\) on the coordinates of
\(5u_j+s v_j\), and \((5+s)^2=10\lambda\). Thus
\(n_j=18+7(Y+Y^{-1})\).
An inert witness means a rational prime \(p\equiv3\bmod4\) of
finite odd valuation in the given residual.

## 1. The targets and their distinct local tests

For residual \(R_b(j)=n_j-b\), \(b\in\{6,10\}\), the target
equation is \(7Y^2+(18-b)Y+7=0\). In particular
\[
 \beta_6=(-6+\sqrt{-13})/7,\qquad
 \beta_{10}=(-4+\sqrt{-33})/7
\]
give the two respective pairs \(\beta_b,\beta_b^{-1}\).
Use good primes, here \(p\nmid2\cdot3\cdot5\cdot7\cdot11\cdot13\).
For an actual hit the signs
\((15/p)\) and \((-13/p)\) for shift 6, or \((-33/p)\) for
shift 10, must agree. Otherwise Frobenius would send equality
of \(Y\) and a target to equality of that target and its inverse.
They are distinct at good primes. Denote the common sign by
\(\epsilon_b\), and work in the cyclic torus \(G_b\) of order
\(N_b=p-\epsilon_b\), either the split multiplicative group
or the nonsplit norm-one group.

For \(x\ne-1\) in such a torus, \(x\) is a square in the torus
if and only if \(x+x^{-1}+2\) is a square in the ground field.
If \(a^2=x+x^{-1}+2\), the root is \((x+1)/a\) with trace \(a\);
in the nonsplit case it has norm one. Conversely any torus
square root gives that ground-field square. The radicands
for \(\lambda,\beta_6,\beta_{10}\) are \(10,2/7,6/7\),
respectively. Therefore the required square character of
\(\beta_b/\lambda\) is \((35/p)=1\) for shift 6 and
\((105/p)=1\) for shift 10. This difference comes from the
two original target quadratics.

For example, at a good inert shift-6 hit with \(13\mid N_6\),
one necessarily has \(\epsilon_6=-1\). In fact
\((13/p)=(p/13)=(\epsilon_6/13)=1\) and
\((-13/p)=-1\). If also \(3\mid N_6\), then
\((3/p)=-\epsilon_6\), hence \((5/p)=-1\) and
\((7/p)=-1\) by the square condition. This excludes \(7\mid N_6\)
on this subclass, since \((7/p)=-(\epsilon_6/7)\) would then be
\(+1\). It does not exclude a 7-clock for all shift-6 primes.

## 2. Exact joint primary and scalar transfer

Consider a prime for each shift, with the corresponding
\(\lambda,\beta_b,G_b\) reduced at that prime.
For each \(b\) let \(\lambda_{b,2},\beta_{b,2}\) denote their
2-primary projections, and write \(2^{A_b}\) for the order
of \(\lambda_{b,2}\). If \(\beta_{b,2}\) and \(\lambda_{b,2}\)
have unequal orders no sign can hit even this projection.
If the orders agree and \(A_b=0\) the 2-primary test is empty.
If \(A_b>0\), cyclicity gives a unique odd
\(\rho_b\bmod2^{A_b}\) with
\(\beta_{b,2}=\lambda_{b,2}^{\rho_b}\).
At a marked target \(\beta_b^{\sigma_b}\) the complete
2-primary address is then
\[
       j\equiv(\sigma_b\rho_b-1)/2\bmod2^{A_b-1}.
\]
Choose an odd representative before dividing by 2.
For a literal full return modulo \(M\), put
\(k=\operatorname{ord}_M(T)\). The joint 2-primary test is
exactly the compatibility of these address congruences
with \(j=0\bmod 2^{v_2(k)}\). For example, the addresses for
the chosen signs agree modulo the smaller of their two
power-of-two moduli, and each agrees with zero modulo the
intersection with the return clock.

A convenient ground-field comparison applies when each
\(\lambda\) and \(\beta_b\) is nonsquare in its torus and
\(8\mid N_b\). Put
\[
 X_b=\lambda^{N_b/8},\quad B_b=\beta_b^{N_b/8},\qquad
 \delta_b=\frac{B_b+B_b^{-1}}{X_b+X_b^{-1}}\in\{1,-1\}.
\]
Both are primitive eighth roots. Their traces are nonzero
and the square of each trace is 2, so the ratio is defined
in its own ground field and is a rational sign.
If \(\delta_b=+1\), the complete allowed residues modulo 4
for the octic projection are \(\{0,3\}\); if \(\delta_b=-1\)
they are \(\{1,2\}\). Indeed \(X_b^{2j+1}=B_b^{\pm1}\), and
\(B_b=X_b^{\pm1}\) for trace \(+X_b+X_b^{-1}\), or
\(B_b=X_b^{\pm3}\) for the negative trace.
Thus **opposite normalized signs preclude a common index**,
independent of the two odd periods and of the full return
modulus. With \(8\) exactly dividing each \(N_b\), equal signs
give the whole unmarked 2-primary intersection. The return
clock must still admit an element of that intersection.

To check the actual equation, not merely the 2-primary
projection, put \(h_b=\operatorname{ord}(\lambda^2\bmod p_b)\).
If \(\beta_b\in\lambda\langle\lambda^2\rangle\), choose
an address \(a_b\) for it. Then the complete address set
is \(\{a_b,-1-a_b\}\bmod h_b\), by reflection and the two
distinct roots. If \(\beta_b\) misses this coset so does
its inverse. A joint scalar hit at a full return is
equivalent to finding one address \(\widetilde a_b\) from each
set such that
\[
 \gcd(k,h_b)\mid\widetilde a_b,\qquad
 \widetilde a_6\equiv\widetilde a_{10}\bmod\gcd(h_6,h_{10}).
\]
These are the pairwise congruence conditions for the
generalized CRT. In using the separate 2-primary and odd
projections, one must use the same two branch choices.

## 3. Lifting after a common scalar solution

Suppose the same two chosen branches have a CRT solution
\(j=j_0+Lt\) with \(j_0\ge0\) and
\(L=\operatorname{lcm}(k,h_6,h_{10})\).
At a good witness prime \(p_b\) write
\(\lambda^{2L}=X+sZ\) in the integer quadratic ring and
\(d_b=v_{p_b}(Z)\ge1\). Then for distinct nonnegative
parameters \(t,t'\),
\[
 v_{p_b}(R_b(j_0+Lt)-R_b(j_0+Lt'))
          =d_b+v_{p_b}(t-t').
\]
To prove it, \(X\equiv1\bmod p_b\) and
\((X-1)(X+1)=15Z^2\) imply
\(v_{p_b}(X-1)=2d_b\).
An odd-prime binomial lift of \((X+sZ)^{t-t'}\) has
first nonzero term \(p_b^d s z\), \(z\) a unit and
\(d=d_b+v_{p_b}(t-t')\). Indeed powers prime to \(p_b\)
multiply the leading coefficient by a unit, and a
\(p_b\)-th power raises the depth by one. Inverting
changes the sign of the leading coefficient, and so also
handles negative differences. The leading difference of
the actual residual is \(7p_b^d s z(Y-Y^{-1})\).
In the residue algebra the chosen root has
\(Y-Y^{-1}=2s y\) with \(y\) a unit by distinctness.
Thus \(s(Y-Y^{-1})=30y\) is a scalar unit.

If the initial depth is less than \(d_b\), it is frozen on
that branch and must be odd. Otherwise the normalized residual
\(R_b(j_0+Lt)/p_b^{d_b}\) induces a bijection of the residues
modulo every power of \(p_b\), by the displayed isometry.
Choose the normalized value \(1\bmod p_b\) if \(d_b\)
is odd, or \(p_b\bmod p_b^2\) if \(d_b\) is even.
For two distinct witness primes, the required parameter
digits combine by CRT. This describes the exact odd lifting
test for an already chosen common scalar branch. It does
not supply a scalar solution.

## 4. Native pair with compatible odd clocks and disjoint dyadic clocks

Use the literal residuals
\[
 R_6(3)=13124228=3767\cdot3484,\qquad
 R_{10}(6)=3125427046624=97669595207\cdot32 .
\]
The two displayed witness primes are prime and \(3\bmod4\).
Both depths are one. They have distinct original targets
in their two nonsplit tori. The complete modular data are:

| Shift | Prime | Exact order of \(\lambda\) | \(h_b\) | Scalar addresses | Octic traces of \(\lambda,\beta_b\) |
|---:|---:|---:|---:|---|---|
| 6 | 3767 | 3768 | 1884 | \(3,-4\) | \(3374,3374\) |
| 10 | 97669595207 | 97669595208 | 48834797604 | \(6,-7\) | \(81149392331,16520202876\) |

For the shift-6 place take \(s\sqrt{-13}=2753\bmod3767\),
giving \(\beta_6=(3228,959)=\lambda^7\) in the basis \(1,s\).
For shift 10 at \(97669595207\) take
\(s\sqrt{-33}/3=64062579415\), giving
\(\beta_{10}=(27905598630,57641556673)=\lambda^{13}\).
The other target in each case is the inverse.
Both torus orders have 2-depth three. The normalized
octic signs are respectively \(+1\) and \(-1\), so
\(j\bmod4\) must lie in \(\{0,3\}\) and \(\{1,2\}\)
simultaneously. This is impossible even before lifting.

The odd clocks genuinely agree for the positive sign
at both places. Their periods are \(471,12208699401\)
and their gcd is 3. Addresses 3 and 6 are compatible,
with odd CRT address \(817982859873\bmod1916765805957\).
For the nontrivial actual modulus \(M=3\), the full
order is \(3\), and \(j=3,6\) are separate full returns
carrying the exact witnesses. Thus the odd part of the
full-return test succeeds jointly for these chosen signs.

In fact this behavior persists for **every \(M=3^a\),
\(a\ge1\)**. The full order is \(3^{\max(1,a-1)}\):
\(T^3\) has matrix depth 2 at 3 and a nonzero first digit,
so binomial lifting gives all higher orders.
The odd CRT period above has 3-depth one and its address
is divisible by 3. It still combines with zero modulo the
full order for every \(a\). Individually choose the residue
class of 3 modulo \(3767\cdot1884\) or of 6 modulo
\(97669595207\cdot48834797604\), as appropriate, together with
zero modulo the full order. Each pair of congruences is
compatible and preserves its original residual modulo \(p_b^2\),
because \(\lambda^{2p_bh_b}=1\bmod p_b^2\) by binomial lifting.
There remains no joint index for these two primes.
This excludes the specified pair, without any inference
about pairs of other witnesses.

As a separate positive control, the older primes
\(97843,1187\) for shifts 6 and 10 give exact depth one
at the same full return modulo \(3804710912\).
Their units there are \(47538,236\).
The replay checks the exact original residuals and
matrix return rather than merely the target traces.

## Replay and sources

Run python3 -I -B -O replay.py. The certificate tests the
two exact local orders, the opposite octic signs, the odd
CRT, native full returns at several \(3^a\), the two original
depth-one locks, and the positive older pair.
The proofs supply the infinite clock and lifting statements.

Predecessor JR3_marked_quartic_octic_return.zip,
SHA-256 7b2d788464f224ac22a9cbe86877ab450a8f7b4fcde4a231b2089403bbea2993.
For the standard finite-field facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Pinned public 2-primary input: [#3648](https://github.com/Samsen879/a303656/blob/0e4ae1261ab6791e2826e997721ccc4d210de0b9/analysis/jr3-marked-quartic-octic-clock/PROOF.md).
