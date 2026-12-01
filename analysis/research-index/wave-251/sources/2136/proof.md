# A rational-denominator veto for the original k-cover residue classes

## Main theorem

Let

\[
W(Z)=100Z^4+36Z^2+5,\qquad
c=(k^2-9)/5,\qquad
\Delta_k(Z)=4k^2Z^2+5-c^2.
\]

The exact Gaussian identity is

\[
W(Z)=(10Z^2-c)^2+\Delta_k(Z).\tag{1}
\]

For a rational `k=A/B` in lowest terms, the notation

\[
k\equiv\pm3\pmod{25}
\]

means `5∤B` and `A≡3B` or `A≡−3B (mod25)`. Equivalently `k` is a 5-adic unit in one of those two residue classes. There is **no restriction on any other denominator prime or its exponent**.

**Theorem.** For every nonzero even integer `Z` with `Z≡±2 (mod5)`, every rational `k≡±3 (mod25)`, and every rational `Y`,

\[
\boxed{Y^2\ne\Delta_k(Z).}\tag{2}
\]

In particular this excludes every rational, not merely integer, member of the original `k≡±3 (mod25)` cover family at every true frozen point `Z=Z_(E+St)`, `t≥0`. Every such point has `Z≡8 (mod10)`.

There is no height bound, no bound on `t`, no bound on the numerator or denominator of `k`, and no positivity assumption on `k`, `Y` or the auxiliary factors. The integer proof is a short corollary. The theorem excludes this specified Gaussian-cover family; it does **not** imply that `W(Z)` has no other rational or integer two-square representation, nor does it exclude every signed certificate from PR #2054.

## Proof

Suppose, for contradiction, that `Y∈Q` satisfies the square equation. Define

\[
e=kZ-Y/2,\qquad f=kZ+Y/2,\qquad
M=(c^2-5)/4.
\]

Then

\[
ef=M,\qquad e+f=2kZ.\tag{3}
\]

These rational factors are nonzero, since a rational `c` cannot satisfy `c²=5`. Write `v_p` for the usual rational p-adic valuation, allowing negative integers.

### 1. The 2-adic condition forces v_2(k)=1

Put `r=v_2(k)`.

* If `r<0`, then `v_2(c)=2r`. In `Delta_k(Z)`, the term `−c²` has strictly smaller valuation than both other terms. After division by `2^(4r)`, the odd unit is `−1≡7 (mod8)`, not a square in `Q_2`.
* If `r=0`, `k` is an odd 2-adic unit, so `8|c` in `Z_2`. Since `Z` is an even integer, `Delta_k(Z)≡5 (mod8)`, again impossible for a rational square.
* If `r≥2`, then `c≡11 (mod16)` and `Delta_k(Z)≡12 (mod16)`, also impossible.

Hence `r=1`. In this case `c≡−1 (mod32)`, so `v_2(M)=0`, whereas `v_2(e+f)=v_2(2kZ)≥3`. If `v_2(e)` and `v_2(f)` were unequal, their smaller value would be negative (their sum is zero) and would be the valuation of `e+f`, contradiction. Therefore

\[
v_2(e)=v_2(f)=0.\tag{4}
\]

All statements here are about rational numbers; in particular the argument has explicitly disposed of even denominators of `k` rather than silently assuming their absence.

### 2. Every odd prime inert in Q(sqrt(5)) has even valuation in e and f

Let `p` be an odd prime with `(5/p)=−1`; in particular `p≠5`. Put `r=v_p(k)`.

If `r≥0`, then `c` is p-integral. The congruence `c²≡5 (modp)` is impossible, so `v_p(M)=0`. Also `v_p(e+f)=v_p(2kZ)≥0` because `Z` is an integer. The same unequal-valuation argument gives

\[
v_p(e)=v_p(f)=0.
\]

If `r<0`, then the term `k²` dominates 9 in `c=(k²−9)/5`, so `v_p(c)=2r` and `v_p(M)=4r`. On the other hand

\[
v_p(e+f)=v_p(2kZ)\ge r>2r.
\]

Were the valuations of `e,f` unequal, their smaller value would be strictly less than their average `2r` and would equal the valuation of their sum, contradiction. Thus

\[
\boxed{v_p(e)=v_p(f)=2r\quad(r<0).}\tag{5}
\]

Combining the two cases, `v_p(e)=v_p(f)=2 min(r,0)`, always even. This is the denominator control which extends the integer argument: an inert denominator prime can occur only to an **even negative valuation** in either factor.

### 3. The 5-adic factors must be 0 and 1 in valuation

The prescribed rational residue classes imply `v_5(k)=0` and `v_5(c)≥1`. Hence

\[
v_5(M)=1,
\qquad v_5(e+f)=v_5(2kZ)=0.
\]

The two factor valuations sum to one and cannot be equal. Their smaller value is the valuation of the sum, namely zero. Therefore

\[
\{v_5(e),v_5(f)\}=\{0,1\}.\tag{6}
\]

Let `u` be the 5-adic unit among `e,f`.

### 4. A global rational square-class calculation gives the contradiction

Factor the nonzero rational number `u` into its sign and prime powers. This is a finite product, with negative exponents permitted. Its sign contributes a square modulo 5 because `−1≡4 (mod5)`. The prime 2 has exponent zero by (4). Every odd prime with `(5/p)=−1` has even exponent by (5). For every remaining odd prime `p≠5`, quadratic reciprocity for 5 gives

\[
(p/5)=(5/p)=1.
\]

The prime 5 has exponent zero by the definition of `u`. Consequently the rational unit `u` reduces to a quadratic residue modulo 5:

\[
u\equiv\pm1\pmod5.\tag{7}
\]

The other factor is divisible by 5 in `Z_5`, so (3) gives `2kZ≡u≡±1 (mod5)`. Since `2k≡±1 (mod5)`, it follows that `Z≡±1 (mod5)`, contradicting the hypothesis. This proves (2).

## The shorter integer proof

For integer `k`, the odd and multiple-of-4 cases already fail the elementary 2-adic tests. Replacing `k,Z,Y` by signs as needed, take `kZ>0`. In the remaining case `|k|≥22`, so `c≥95` and `M>0`; the two factors `e,f` are then positive odd integers, exactly one is divisible by 5, and their product is `(c²−5)/4`. Their integrality follows from `c` being odd and `Y²≡0 (mod4)`.

For the 5-unit factor `u`, `c²≡5 (modu)` and `gcd(c,u)=1`. Thus `(5/u)=1`, and Jacobi reciprocity for 5 gives `(u/5)=1`. The contradiction `Z≡±1 (mod5)` follows immediately. This elementary version is in `INTEGER_K_COVER_VETO.md`; it is a corollary of the rational-denominator theorem, not a separate new positive result.

## Complete necessary classification when k is a rational 5-adic unit

The 2-adic and inert-prime arguments above never used the special hypothesis `k≡±3 (mod25)`. They apply to every rational cover with a nonzero even integer `Z` and nonzero rational `k`. Consequently, for **each** factor `a∈{e,f}`, its normalized 5-adic unit

\[
\overline a=5^{-v_5(a)}a
\]

always satisfies `overline a≡±1 (mod5)`. This conclusion uses global rational prime factorization; it does not hold for arbitrary 5-adic factors.

Now assume also `5∤Z` and `v_5(k)=0`.

If `k≡±1 (mod5)`, then `v_5(c)=−1` and `v_5(M)=−2`. Because `e+f=2kZ` is a 5-adic unit, necessarily `v_5(e)=v_5(f)=−1`. On the one hand,

\[
(5e)(5f)=25M\equiv1\pmod5.
\]

On the other hand `5e+5f≡0 (mod5)`, and both `5e,5f` belong to `{1,−1}` modulo 5 by the global factor argument. Their product is therefore `−1≡4 (mod5)`, a contradiction. Thus **all rational 5-unit classes `k≡±1 (mod5)` are excluded**, including arbitrary denominators away from 5.

The remaining possibility is `k≡±2 (mod5)`, so `c∈Z_5`. The same global argument gives the following exact necessary table.

| `c mod5` | Consequence for a rational cover with even `Z` and `5∤Z` |
|---|---|
| `0` | `Z≡±1 (mod5)` |
| `1,4` | Impossible |
| `2,3` | `Z≡±2 (mod5)` and `5\mid Y` in `Z_5` |

Indeed, for `c≡±1` both factors are 5-adic units with product `M≡−1`; their residues in `{1,−1}` must be opposite, contradicting the fact that `e+f` is a unit. For `c≡0`, the factor valuations are `{0,1}`, giving `2kZ≡±1` and hence `Z≡±1`. For `c≡±2`, both factors are units with product `M≡1`; their residues are equal, so `e+f≡±2`, `Z≡±2`, and `Y=f−e≡0 (mod5)`.

In particular, for an original frozen `Z≡8 (mod25)`, **every rational cover with `v_5(k)=0`** must satisfy

\[
v_2(k)=1,\qquad c\equiv12,18\pmod{25},\qquad
\boxed{k\equiv38,43,82,87\pmod{125}.}\tag{8}
\]

All congruences here mean rational 5-adic congruences: denominators are inverted modulo the stated power of 5. To prove the refinement, `5\mid Y` gives `\Delta_k(Z)≡0 (mod25)`, and `Z²≡14 (mod25)`, `k²=5c+9` give

\[
\Delta_k(Z)\equiv-c²+5c+9\pmod{25}.
\]

Its roots are `c≡12,18 (mod25)`. The square roots of `5c+9` modulo 125 are exactly the four residues in (8). This computation requires no ordinary integrality of `c` or `k`. For integer `k`, combining (8) with `k≡2 (mod4)` gives `k≡38,82,418,462 (mod500)`.

The branches **`v_5(k)≠0` are not classified or excluded by this table**.

For those branches, 5-adic feasibility is automatic. Put

\[
F_Z(k)=-k^4+(100Z^2+18)k^2+44=25\Delta_k(Z).
\]

For every fixed ordinary integer `Z` and every `k∈Q_5` with `v_5(k)>0`, `F_Z(k)≡4 (mod5)` has a Hensel square root `q`, giving `Y=q/5∈Q_5`. If `v_5(k)=−d<0`, write `k=5^(−d)u` with `u∈Z_5^×`. Then

\[
5^{4d}F_Z(k)\equiv-u^4\pmod5
\]

is also a nonzero square modulo 5, so Hensel again gives a local square coordinate. These local coordinates are not asserted rational or integral. In particular, arbitrarily deep 5-adic tests alone cannot exclude either nonunit branch.

There are also elementary global prime-factor gates for these open branches. Write `k=A/B` in lowest terms with `B>0`, and put `Q=5B²Y`. If the rational cover exists, then

\[
Q²=-A⁴+(100Z²+18)A²B²+44B⁴\in\mathbb Z.
\]

A rational square root of an integer is an integer, hence `Q∈Z`. For an odd prime `p|B`, reduction modulo `p` forces `(−1/p)=1`, so every odd denominator prime satisfies `p≡1 (mod4)`. The 2-adic argument excludes even denominators. For an odd prime `p|A`, `p≠11`, reduction gives `(11/p)=1`. The case `11|A` would give valuation exactly one to the right-hand side and is impossible; `11|B` is already impossible. Reduction modulo 3 gives `3∤AB` and `3|Z`. These conditions are universal necessary gates, not sufficient conditions or new frozen points.

### A genuine integer countercontrol in a surviving class

The surviving classes cannot be removed merely by extending the statement to all even integer `Z≡8 (mod25)`. There is an exact ordinary integer point

\[
\begin{aligned}
Z&=89522465495867681358,\\
k&=925661038,\\
c&=171369671454247487,\\
Y&=165734916670448125272998970610,\\
X&=80142718284588195438901552183918752994153.
\end{aligned}
\]

It satisfies `X=10Z²−c`, `k²=5c+9`, and exactly `X²+Y²=W(Z)`. Its residues are `Z≡8 (mod25)`, `k≡38 (mod500)`, `c≡12 (mod25)`. A short exact construction is

\[
s=53,\quad e=44299,\quad G(s)=32116775=25\cdot29\cdot44299,
\]

\[
k=(25e²-11)/s,\qquad
Z=(k³-18k+4s)/(200e),\qquad
Y=\frac{c²-5}{4e}-e.
\]

These displayed identities can be checked directly, so no general reconstruction lemma or factorization oracle is needed for this countercontrol. This `Z` is **not** a Pell-250 point: with `h=1415474463603884620067`,

\[
250Z²+1-h²=1274756444290241956512>0,
\]

\[
(h+1)²-(250Z²+1)=1556192482917527283623>0.
\]

It is therefore an actual integer countercontrol to an overbroad coefficient-family exclusion, and **not** an actual tenth term on the frozen H91 orbit.

## An all-depth local countercontrol in the remaining residue classes

The theorem does not exclude `c≡±2 (mod5)`. In fact **no amount of 5-adic refinement alone can exclude those remaining classes**.

Fix any one actual integer `Z` with `5∤Z`, including any fixed original frozen `Z`. For every `u∈Z_5`, put `Y=5u`. Then

\[
W(Z)-Y^2\equiv Z^2\not\equiv0\pmod5.
\]

Hensel lifting provides `X∈Z_5` with `X²=W(Z)−Y²`. Put `c=10Z²−X`. The quantity

\[
5c+9=50Z^2-5X+9\equiv4\pmod5
\]

also has a Hensel square root `k∈Z_5`. Therefore

\[
X^2+Y^2=W(Z),\qquad k^2=5c+9,
\]

and the original cover identity (1) holds in `Z_5`. At frozen `Z≡±2 (mod5)`, the two possible `X mod5` are `±Z`, so `c≡±2 (mod5)`, precisely outside the ruled-out class.

The quantifiers matter: `Z` here is a **fixed true integer**, while `X,k` are only 5-adic integers. They are not asserted to be rational or ordinary integers. This is a compatible all-depth local construction, not merely a finite panel.

For the particularly simple branch `u=0`, `Y=0` is an ordinary integer. Its 5-adic points still have **no integer or rational X** at any positive integer `Z`, since

\[
(10Z^2+1)^2<W(Z)<(10Z^2+2)^2\qquad(Z\ge1).
\]

Thus the same fixed integer `Z` has a full 5-adic `Y=0` lift but no ordinary rational `Y=0` lift. This is an explicit same-quantifier countercontrol against interpreting Hensel compatibility as a true positive.

## Exact next gate and limitations

The necessary gate (8) applies to all rational covers with `v_5(k)=0`, while `v_5(k)≠0` remains open here. The Hensel construction proves that advancing 5-adic precision indefinitely cannot, by itself, close the four surviving 5-unit classes. A genuine next construction needs global information or a different arithmetic family, and must still supply a literal original frozen index and actual rational or integer coordinates. The known auxiliary norm at `Z=60,k=542` remains an exact control outside the prescribed coefficient classes; no new frozen positive has been obtained.

## Independent calculation and nonvacuity controls

`rational_k_veto_verify.py` uses only Python's standard library and exact integer or rational arithmetic. It checks the cover identities, the finite residue calculation in (8), and compatible Hensel lifts at the literal frozen indices `t=0,1,205` through modulus `5^65`. The Hensel theorem above, rather than that finite precision, proves the all-depth claim.

It also constructs genuine rational points at ordinary nonfrozen integer `Z` by quadratic contact on

\[
q²=-k⁴+(100Z²+18)k²+44,\qquad q=5Y.
\]

One exact point at `Z=60` has

\[
k=\frac{2018197126188666856750}{7082826077537146373}.
\]

The denominator contains the inert prime `733`, and the verifier confirms `v_{733}(k)=−1`, `v_{733}(e)=v_{733}(f)=−2`. This explicitly tests the negative-valuation branch of (5) on an actual rational solution. A second exact rational control has `0<k<1`, `M<0`, and opposite signs for `e,f`; it verifies that the proof genuinely allows signed factors. These controls lie outside the simultaneous hypotheses of the theorem and are not claimed as frozen positives.
