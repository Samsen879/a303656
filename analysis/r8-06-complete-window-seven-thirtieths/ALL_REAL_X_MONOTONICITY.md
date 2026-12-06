# R8-06: transport of a fixed complete certificate to every real X

This note proves the all-real-X part of the current scalar assembly. It does
not recalculate the physical head, the inherited raw AP theorem, or any R7
Gauss endpoint constant. It is a new check of the monotonicity and length
guards needed to apply those interfaces, the new complete band norms and the
independent Poisson endpoint theorem uniformly on a half-line.

The elementary transport theorem below is conditional only on the stated
pointwise physical/raw/band interfaces. In the complete R8 certificate those
interfaces are proved or identified separately. No statement of monotonicity
of the literal finite-prefix discrepancy is made.

## 1. Objects frozen once, and objects which vary

Fix an integer `2^55 <= Z < 2^76`, the two integers

```
H3=floor(Z^(1/4))^2, H5=floor((9Z/100)^(1/4))^2,
Q=lcm(lcm(1,...,Z), lcm_{j<=H3}(3^j-1), lcm_{j<=H5}(5^j-1)).
```

Keep the complete `Q_I`, low period `M`, original phase chooser, original
shared-exponent eventual law, constant-mean marker, all conductor bands,
their positive histograms, their overflow masses, and the complete terminal
band fixed. Also fix `w`, `Cstar`, `t`, the threshold and all test tail caps
`R_i`. They may depend on the selected left endpoint, but they are not
reselected as X grows. In particular the CLI convention relating Z to the
reference exponent is **not** used to vary Z on the half-line.

For every real X define

\[
C=\log X,\quad c=\frac{99}{100}C,\quad
\ell_b(X)=\left\lfloor\frac{c-\log4}{\log b}\right\rfloor+1
\quad(b=3,5).
\]

The physical multiset remains all the occurrences `3^u+5^v` for
`0<=u<ell_3(X)`, `0<=v<ell_5(X)`. At this X the same occurrence is used
at the two physical endpoints `X-sigma` and `2X-sigma`, and the denominator
is always `N_X=floor(2X)-floor(X)`. These finite prefix lengths and the
associated finite profile change with X. The eventual law and its common
underlying exponent variables do not change.

Let a rational surrogate `C0<=log X0` be fixed, and let `c0=.99 C0`.
Assume the initial numerical certificate validates `c0>Z/2`, its positive
tail and Euler bounds, its signed norm interface, its endpoint/AP gates and
the finite sector comparison discussed in Section 5. Then the same scalar
upper bound is valid for every real `X>=X0`.

## 2. Directed logs can be transported without a rounding assumption

Let the exact initial enclosures be

\[
\ell_0\le\log c_0\le u_0,\qquad L\le\log Z\le U.
\]

For the proof, extend them analytically by

\[
\ell(c)=\ell_0+\log(c/c_0),\qquad
u(c)=u_0+\log(c/c_0),\qquad c\ge c_0.
\]

They remain valid enclosures of `log c`, with exactly the original
initial values. Thus no monotonicity of independently rounded future
logarithms is assumed. Define the same directed upper bound and fixed
directed lower bound used in `research_root/signed_compression.py`:

\[
G(c)=\frac{891}{500}\left(2u(c)+\frac1{4\ell(c)}\right),
\qquad
S_- =\frac{89}{50}\left(L-\frac1{2L}\right)
       \left(1-\frac3{\lfloor\sqrt Z\rfloor}\right).
\]

Here `ell(c)>37` and `u(c)>37`. In particular

\[
cG'(c)=\frac{891}{500}\left(2-\frac1{4\ell(c)^2}\right).
\]

Consequently `G(c)/c` and `G(c)/c^2` strictly decrease. Also
`(1+2u(c))/c` strictly decreases, since its derivative is
`(1-2u(c))/c^2`. These facts prove all the easy logarithmic monotonicities
in the raw ledger.

## 3. The subtractive high-smooth term: explicit derivative and sign

The nontrivial term is

\[
M_H(c)=\frac5{37}G(c)-\frac2{15}S_-,\qquad
E_H(c)=\frac{50}{9}\frac{M_H(c)}c+
       \frac{125}{444}\frac{G(c)}{c^2}.
\]

Write `LZ=log Z`, `A=891/1850`, `B=89/375`. Since
`S_- <= (89/50)LZ`, `u(c)>=log c>=LZ-log2`, and `log2<7/10`,

\[
M_H(c)\ge A(L_Z-\log2)-B L_Z
> (A-B)38-\frac7{10}A
=\frac{496493}{55500}>0.                 \tag{1}
\]

The strict positive lower bound is useful: taking square roots of the
directed high-smooth envelope is legitimate throughout the half-line.
For the derivative, the negative terms in `cG'-G` can be discarded:

\[
\begin{aligned}
c^2\frac{d}{dc}\frac{M_H(c)}c
 &=\frac5{37}(cG'(c)-G(c))+\frac2{15}S_-\\
 &\le A(1-u(c))+B L_Z\\
 &\le A\left(\frac{17}{10}-L_Z\right)+B L_Z\\
 &<\frac{17}{10}A+(B-A)38
 =-\frac{469763}{55500}<0.              \tag{2}
\end{aligned}
\]

The substitution `LZ>=38` has the correct direction because `B-A<0`.
Together with the already decreasing `G/c^2`, this proves `E_H>0` and
strictly decreasing. The frozen positive `B_H` therefore gives a
nonincreasing high contribution

\[
(\sqrt{B_H}+\sqrt{E_H(c)})^2+26(1+2u(c))/c.
\]

For the low term, the only variable factors in `E_L` are positive
combinations of `G/c` and `G/c^2`; `T_L` is fixed. For each omitted 5/17
tower, its depth and tail are fixed, and the variable prefactor is a
positive multiple of `G(c)(1/c+e/c^2)`. Its logarithmic remainder is a
positive multiple of `(1+2u(c))/c`. Thus all these contributions decrease.

`S_Q`, `W_I`, `V`, `Cstar`, `t`, `Delta`, and `D_test` are fixed. The
complete raw `Phi` is a positive combination of `1/c` and `1/c^2`, because
the directed `S_Q` is strictly larger than `L`. Its initial condition
`0<Phi(c0)<1/16` persists. The diagonal term is exactly

\[
512C/c^2=512/(.99c),
\]

so it too decreases. The complete signed terminal bound is

\[
\left[
\sqrt{\min\left\{\frac34 W_I\left(\frac{50}{9c}
                   +\frac{80}{27c^2}\right),
                    \frac{7W_I}{5(.621)c}\right\}}
 +\frac{\sqrt{3W_I/2}}{(.91)c}
\right]^2,
\]

which is nonincreasing: both alternatives in the minimum decrease, and
all square-root arguments are nonnegative. Every coefficient in the
remaining ledger is nonnegative. Directed initial root roundings can
simply be retained as upper bounds; no subsequent rounding claim is needed.

## 4. Every signed row and the frozen feasible dual

Set `a=.91c`, `b=.621c`, and

\[
h(x)=\max\{\min(x/4,171573/10^6),1-1/x\},\quad x>0.
\]

The three exact branches show that h is nonnegative and nondecreasing.
Every non-overflow cycle argument in the compressed positive rows is a
fixed nonnegative constant divided by `a-3` or b. Every overflow argument
is paid by the fixed bound h=1. Hence every cyclic weight decreases with c.
The row takes the minimum of two bounds of the form

\[
\frac{140}{27b}+\frac{20}{3a^2},\qquad
\frac32\left[\frac{100h(x_3)}{27a}+\frac{40}{9a^2}
       +\frac5{2b}\sum_{k=0}^3\frac{h(x_{5,k})}{3^k}\right].
\]

Both are nonincreasing. A positive weighted histogram sum remains
nonincreasing, as does the row's full squared norm

\[
d_i(c)=\left(\sqrt{\text{cyclic energy}_i(c)}
       +\frac{\sqrt{(50/9)\text{mass}_i}}a\right)^2.
\]

This also covers the absorbed low3 clocks, further fixed smooth-prime
compression, and high-band capacity minima: all those parameters and
positive masses are frozen, and they only replace the constants in the
nonincreasing arguments. No particular minimizing branch is held fixed.

For completeness, the feasible-dual principle does not require any
monotonicity of the actual band energies. If their test energies are `x_i`,
the original fixed constraints are `sum_{j>=i}x_j<=R_i`, `x_i>=0`.
For any nondecreasing positive numbers `alpha_i`, Young's inequality gives

\[
2\sum_i\sqrt{d_i(c)x_i}
\le\sum_i\left[\alpha_i(R_i-R_{i+1})+d_i(c)/\alpha_i\right]. \tag{3}
\]

The initial adjacent-pool allocation supplies such an alpha. On a pool
with total mass m and initial weight d, it is `sqrt(d/m)`; merged adjacent
pools enforce nondecreasing alpha, and its contribution is `2sqrt(md)`.
Zero-mass endpoint pools can be treated by the usual limiting positive
dual or omitted. Freeze any feasible initial dual. Since each `d_i(c)`
decreases, its bound (3) cannot grow. This preserves all tails and the
complete terminal band at once.

The split5 mean term, the centered sector term, and their separately paid
transients have fixed nonnegative multipliers; the two new transient
amplitudes are proportional to `1/c`. Thus the complete signed payment is
bounded by its initial certified payment, provided its **initial physical
one-step length factor** is paid as below.

## 5. A real earlier-endpoint seam: the one-step length factor

The exact sufficient comparison is

\[
f_\ell(c)=\left(\frac{(.621)c}{(.621)c-1}\right)^6
\le\left(\frac{(.6)c}{(.6)c-1}\right)^6=:\bar f_\ell(c), \tag{4}
\]

and the right side decreases with c. The original sector theorem's
auxiliary replacement `f_ell<=1+10^-18` must be checked anew if the
reference endpoint is moved. It is **false** near the proposed s56
reference, where `bar f_ell-1` is about `2.0*10^-16`. This does not make the
sector theorem false; it identifies a strict numerical guard which cannot
be transferred without payment.

For an exact sector norm cost `Csec^2` and the retained rational scalar q,
the correct sufficient test is instead

\[
C_{\rm sec}^2\,\bar f_\ell(c_0)<q^2.                \tag{5}
\]

The companion replay checks (5) for both the original eight-sector factor
`165616213/10^10` and the new joint selector factor
`81565607/(5*10^9)`, at s56 and at the earlier reference
`E0=(2487/2500)2^56`. It reconstructs each cost from the complete exact
180-history energy rows; the provenance and independent verification of
the physical rows remain in their separate selector certificates. Both
factors have enough rational rounding slack for (5). Thus the displayed
factors need not change at these earlier references, but the false
`1+10^-18` length claim must be removed from that application.

The split5 factor `2/5` only needs `f_ell<101/100`, which holds already for
`b>=1200`. Its two separate new preperiod payments retain the conservative
physical denominator `.6c`. The outside factor `1+10^-18` in the complete
ledger is a different bound, for the actual integer-denominator bridge;
it is not being used as a one-step length factor here.

## 6. Literal prefixes, integer floors, and endpoint gates

There are exact rational upper bounds

\[
\log3<1098613/10^6,\quad\log5<1609438/10^6,
\quad\log4<1386295/10^6.
\]

In particular

\[
1-.91(1098613/10^6)=26217/10^8>0,
\quad
1-.621(1609438/10^6)=269501/(5\cdot10^8)>0.
\]

For `c>=2^54`, these margins imply
`(c-log4)/log3>.91c+4` and `(c-log4)/log5>.621c+4`.
They therefore prove the needed physical prefix lower bounds, including
the actual preperiod losses, for every real X in the half-line.
Also

\[
\frac{.91}{.621}-\frac{35}{24}=\frac{35}{4968},
\]

so `(a-3)/b>35/24` follows as soon as `c>4800/7`, and remains true if b
is shortened to b-1. The companion opposite ratio `b/a<137/200` also
holds. The inherited finite-prefix guards `c>Z/2`, `c>2log Z+140`, and
`c^2>9Z` become stronger as c increases. All frozen Z-dependent order,
tail and Euler conditions stay exactly the same.

Write `X=n+theta`, `0<=theta<1`. Then
`N_X-X=floor(2theta)-theta`, so `|N_X-X|<=1/2`. Consequently

\[
X/N_X\le X/(X-1/2),
\]

whose right side decreases. At all reference points here it is smaller
than `1+10^-18`. For every integer label sigma, including duplicated
numerical shifts counted with their original occurrences,

\[
\lfloor2X-\sigma\rfloor-\lfloor X-\sigma\rfloor
=\lfloor2X\rfloor-\lfloor X\rfloor.
\]

The independent Poisson mixed-error terms decrease with X for fixed Q,M,t.
Every one of the four scalable endpoint gates has a fixed right side and
a left side log X. The inherited AP envelope likewise decreases. These
facts retain the original two physical endpoints and all normalization
charges for every real X. The explicit reserve and original two ticks
are retained; no continuity of any literal finite-prefix error is needed.

## 7. Near-s56 gate: what is established and what is not

At the smallest permitted integer `Z=2^55`,

```
H3=189805729, H5=56942116,
LQ=(1001/1000)Z+(167/500)H3^2+(49/100)H5^2
  =24843179893882023351/500.
```

This `LQ` is the full-Q upper bound used by the gate, not an identification
of the actual log Q. It is nondecreasing in Z. Thus any certificate that
uses this same qbar gate and `Z>=2^55` has a basic barrier `C0>LQ_min`.
This is a barrier to that sufficient certificate, not a lower bound on the
true exceptional density or on all possible analytic methods.

The scalable four-gate calculation, with the same complete low period M
and epsilon=`2^-220`, closes at the clean reference

\[
E_0=\frac{2487}{2500}2^{56},\qquad X_0=2^{E_0},\qquad Z=2^{55},
\]

for both `w=2/25` and `w=13/100`, using the literal lower surrogate
`C0=(693147/10^6)E0`. Its smallest natural-log gate slack exceeds
`423518968310`. The earlier factor `.9947` of s56 fails the first same
sufficient gate. The simpler fixed-power Poisson guard also fails at the
clean `.9948` point; the scalable bound is doing essential work there.

The replay reports both the elementary gate-family lower exponent and
the exact integer onset sufficient for the explicit four directed gates
at each w. These locate a narrow gate threshold near s56. They are not a
complete Pareto point: the separate full scalar ledger must still be
priced, including the high-smooth tail, signed term, head, and both
transients. No minimum over every w, all Z-dependent tail bounds, or every
possible endpoint theorem is claimed.

## Replay and dependency boundary

Run from this directory:

```
python3 -I -B verify_all_real_gate.py
```

The script uses standard-library rational arithmetic and the separate
directed-log/root helper in `verify_scalable_gate.py`. It reads the exact
sector-history receipts to reprice their length factors, but it imports
neither the original R7 scaler nor the current whole-ledger pricing engine.
Its output is `all_real_gate_receipt.json`; the proof of monotonicity is
the elementary argument in Sections 2--6, not a numerical sample in c.

**Status:** new all-X transport proof and exact gate/one-step checks;
inherited physical head, raw AP and raw finite-prefix interfaces;
independently supplied complete band and selector norm theorems; no new
Gauss theorem assumed and no new complete cap asserted in this note.
