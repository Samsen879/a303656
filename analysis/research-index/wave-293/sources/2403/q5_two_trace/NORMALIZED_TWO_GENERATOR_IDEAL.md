# Exact full-B two-generator ideal after removing the square and conductor

This is an exact ideal identity on the frozen original input. It supplies a
cleaner certificate interface, but **does not supply its missing unit
certificate**. The original `H_B` remains unknown.

## Statement, including all inverse-index shifts

Retain the original `E,S,g=600836544,B=S/g,e=E/g`, and
`R=Z[T]/(T^2+356T+49284)`. The original `B` is odd with `v_5(B)=2`.
For every integer `c` satisfying `ec=1 mod B`, put `k=(ec-1)/B`.
Write

\[
 C_n(T)=1+\sum_{i=1}^{(n-1)/2}D_i(T)\qquad(n\text{ positive odd}),
\]

so `D_n(T)-2=(T-2)C_n(T)^2`. The two generators are

\[
 q_B(T)=C_B(T)/25\in R,\qquad h_c(T)=D_c(T)-T_g.
\]

Then the following is an equality of **integral ideals in the original
nonmaximal order R**:

\[
 \boxed{\quad(q_B,h_c)=(H_B,T-T_E),\qquad
       H_B=\gcd(W(Z_E),Z_S).\quad} \tag{1}
\]

In particular,

\[
 [R:(q_B,h_c)]=H_B,\qquad
 R/(q_B,h_c)\simeq\mathbf Z/H_B\mathbf Z. \tag{2}
\]

The equality is independent of the choice of inverse representative
`c+jB`. The coefficient target is now exactly `1`:

\[
 H_B=1\iff
 \exists a,b,d,e_1\in\mathbf Z:
 (a+bT)q_B+(d+e_1T)h_c=1\quad\text{in }R. \tag{3}
\]

Unlike the unnormalized inverse-index pair, its local index has neither
the conductor factor `10000` nor extra thickening.

## Main proof: exact integer polynomial elimination

The following stronger proof avoids local simplicity hypotheses entirely.
For any positive odd B, integers c,e with `ec=1 modB`, and any integer t,

\[
 (C_B(T),D_c(T)-t)=(C_B(t),T-D_e(t))\quad\text{in }\mathbf Z[T]. \tag{E}
\]

To prove (E), the roots of the monic squarefree polynomial `C_B` are
`alpha+alpha^{-1}`, with `alpha^B=1, alpha!=1`, identifying inverse
pairs. `D_c` permutes those roots, and `D_e` is its inverse because
`ec=1 modB`. Thus `C_B` divides both `C_B(D_c(T))` and `D_(ec)(T)-T`,
with **integer polynomial quotients** because `C_B` is monic. The
analogous statements hold with c,e interchanged. Subtracting evaluations
at t proves both ideal containments. Explicit division-free short
quotients and all four containment witnesses are provided in
`SHORT_COMPOSITION_QUOTIENT_PROOF.md`.

Specialize `t=T_g`. Then

\[
 C_B(T_g)=Z_S/Z_g,\qquad D_e(T_g)=T_E.
\]

Adding the relation F yields the exact ideal in R

\[
 (C_B,D_c-T_g)=(\gcd(10000W(Z_E),Z_S/Z_g),T-T_E).
\]

Here `gcd(W(Z_E),Z_g)=1`, because `W(Z_E)=5 mod Z_g` and the
original W is prime to 5. The original valuations give
`v_2(Z_S/Z_g)=0` and `v_5(Z_S/Z_g)=2`; thus the scalar gcd is
`25 H_B`. Consequently

\[
 (C_B,D_c-T_g)=(25H_B,T-T_E). \tag{E2}
\]

The unit calculation modulo 5 below shows `(q_B,h_c)+5R=R`. Moreover
`25(q_B,h_c)` is contained in the ideal in (E2), while the ideal in
(E2) is contained in `(q_B,h_c)`. Since 5 is invertible modulo the latter
ideal, it is exactly the 5-saturation of (E2). That saturation is
`(H_B,T-T_E)` because `5` is prime to H_B. This proves (1), globally
and at every exact thickness. The good-prime argument below remains an
independent check that explicitly identifies the true depth.

## An explicit division-free circuit for q_B

Put `m=B/25`, which is odd and satisfies `m=4 mod5`.
Polynomial trace identities give

\[
 C_{ab}(T)=C_a(T)C_b(D_a(T))\quad(a,b\text{ positive odd}).
\]

In `R`, direct degree-five arithmetic gives

\[
 \begin{aligned}
 P&=C_5(T)/5=-9857-71T,\\
 D_5(T)&=494122763952-247631975T,\\
 K&=C_5(D_5(T))/5\\
  &=48227026473197672203951
       -53310335939025476975T.
 \end{aligned}
\]

Thus

\[
 \boxed{q_B=P K C_m(D_{25}(T)).} \tag{4}
\]

This proves integrality of the quotient and constructs it without dividing
an enormous integer. The two displayed divisions by 5 have already been
performed on fixed small-degree integer expressions, and their quotients
are literal integers. `D_25` is a fixed trace polynomial. To evaluate
`C_m`, use `C_m=U_{(m+1)/2}+U_{(m-1)/2}`, where
`U_0=0,U_1=1,U_{n+1}=TU_n-U_{n-1}`. Binary powering constructs (4) using
`O(log B)` addition and multiplication gates with integer literals only.

## The conductor primes are handled in R itself

Modulo 2, `F(T)=T^2`, and `C_B` has constant coefficient 1 because `B`
is odd. Thus `q_B=C_B/25` is a unit in `R/2R`.

Modulo 5,

\[
 R/5R=\mathbf F_5[T]/((T-2)^2),\quad
 P=3+4T,\quad K=1,\quad D_{25}(T)=2.
\]

Therefore

\[
 q_B=(3+4T)C_m(2)=4(3+4T)=2+T\pmod5.
\]

Its value at the repeated root `T=2` is 4, so it is a unit in this
nonreduced ring. Consequently the ideal in (1) has index valuation zero
at both 2 and 5. This argument does not replace R by its maximal order.

## Good-prime support and exact depth, without p-adic logarithms

The original compact guard proves `gcd(W(Z_E),S)=1`, so every `p|H_B`
is prime to S; 11 divides S and is excluded. The original `W(Z_E)` is
prime to 10.

For `p` prime to `10S`, a common residue root of `F,q_B,h_c` can be
written `alpha+alpha^{-1}=tau`. Since `F(2)=50000`, `alpha!=1`.
The first generator forces `alpha^B=1`; the second forces
`alpha^c=beta^{g}` or `beta^{-g}`. Since `ec-Bk=1`, this implies
`alpha=beta^{E}` or `beta^{-E}`, and also `beta^S=1`. Hence the common
trace is exactly `T_E`, and such a root occurs precisely when `p|H_B`.
The same field argument works for any prime not dividing 10; the original
guard then excludes the primes dividing S. At 11 it also excludes a
common root. Thus no other prime can enter the index.

For `p|H_B`, put

\[
 a=v_pW(Z_E),\qquad h=v_pZ_S,\qquad d=\min(a,h).
\]

The F-root `tau` congruent to `T_E` is simple. Choose the root `alpha`
of `X^2-tau X+1` congruent to `beta^E` in the unramified extension of
`Q_p` containing `sqrt(250)`. Both `alpha` and `beta^g` are noncentral:
their residue orders divide the odd number B, and order one would force
`F(2)=0 modp`. In particular the denominators and complementary factors
below are units.

Set

\[
 u=\alpha\beta^{-E},\quad v=\beta^S,\quad
 A=\alpha^B=u^Bv^e,\quad C=\alpha^c\beta^{-g}=u^cv^k.
\]

The unimodular exponent matrix has inverse

\[
 u=A^{-k}C^e,\qquad v=A^cC^{-B}.
\]

For units, `x^n-1` is an integer Laurent-polynomial multiple of `x-1`
for every integer n. Consequently this gives the exact ideal equality

\[
 (A-1,C-1)=(u-1,v-1). \tag{5}
\]

On this branch,

\[
 C_B(\tau)=\alpha^{-(B-1)/2}
                 \frac{\alpha^B-1}{\alpha-1}
\]

is a unit multiple of `A-1`, while

\[
 D_c(\tau)-T_g=(\alpha^c-\beta^g)
                     (1-\alpha^{-c}\beta^{-g})
\]

is a unit multiple of `C-1`. Dividing the first by 25 is also a local
unit operation. The simple-root identity for
`X^2 F(X+X^{-1})` gives `v_p(u-1)=a`; the Pell identity gives
`v_p(v-1)=h`. Thus (5) proves the exact index depth `d`, including all
finite thicknesses. The other F-branch is a unit branch. No logarithmic
series or unspecified lifting precision is needed in this argument.

## From local index to the integral ideal identity

The preceding calculations give index exactly `H_B`. It remains to check
containment in the right side of (1), which is direct. The identity

\[
 C_B(T_E)Z_E=Z_{BE}=Z_{eS}
\]

shows that `H_B` divides `C_B(T_E)`, because `Z_E` is a unit modulo
`H_B`; then `H_B` divides `q_B(T_E)` because 25 is also a unit there.
The other generator satisfies

\[
 h_c(T_E)=T_{g+kS}-T_g
        =1000 Z_{kS}Z_{2g+kS},
\]

which is divisible by `H_B`. Therefore `(q_B,h_c)` is contained in
`(H_B,T-T_E)`. The latter quotient is `Z/H_B Z` because
`F(T_E)=10000W(Z_E)=0 mod H_B`. Equal finite indices prove (1).

## Controls and what is still missing

`verify_normalized_two_generator.py` uses an independent companion-matrix
kernel. It verifies the literal P,K constants, actual original conductor
unit residues, five exact small Pell unit cases, and the exact nonunit
case `(E,S)=(4,575)`, where the index and scalar gcd are both 137.
It also retains the actual protected 66587 subfamily: all four inverse
shifts, including the shift that thickens the old pair to exponent two,
have normalized exponent exactly one.

To finish Q5 one must still give the four integer coefficients in (3),
with a valid exact representation, or produce a true common divisor of
the original `W(Z_E),Z_S`. Formula (4) and identity (1) do not determine
which alternative holds. They remove artificial conductor and square
multiplicities from the certificate interface.

## Further actual factor removal, with exact division-free certificates

The two fixed factors P,K in (4) can be removed from this **actual full-B**
ideal. For each Q=P,K, let n=N(Q), let V be the actual integer pair below,
and put `f=D_c-T_g` for the least positive original inverse c:

|Q|n|V coordinates in basis 1,T|
|---|---:|---|
|P|96455561|(91652624,83270570)|
|K|3381186449944871235163229260017039467195461001|(2050012024384711874675024642278696923921250376,2997990258864936640632289411106574313966910860)|

Direct modular powering of the original c,g proves `Vf=1 mod n` in R.
Hence the following is an actual integral certificate, with both quotient
coordinates certified divisible by the fixed integer n:

\[
 A_Q=\overline Q\,(1-Vf)/n,\qquad A_Q Q+Vf=1.
\]

`factor_unit_division_free.py` now compiles these fixed divisions away by
the per-node residue-carry rule. Its canonical checker binds the actual
matrix powers to c and 2g, proves every carry identity over the integers,
and binds the exported coefficient A_Q to the quotient outputs. The
actual combined circuit has 816884 integer nodes, with literal constants
of at most 152 bits. It is not relying on modular fingerprints to infer
the final integer identities. Small literal controls and changed-output
controls are included.

Therefore the final two-generator entry may be written

\[
 \boxed{(C_{B/25}(D_{25}(T)),D_c(T)-T_g)
          =(H_B,T-T_E).}
\]

It also holds for every `c+jB`: the difference between its second
generator and the j=0 generator is divisible by the monic `C_B`, hence
by the first generator `C_(B/25)(D_25)`. These proper-factor unit
certificates are actual full-input positive controls. They do not prove
that the remaining ideal is a unit ideal.
