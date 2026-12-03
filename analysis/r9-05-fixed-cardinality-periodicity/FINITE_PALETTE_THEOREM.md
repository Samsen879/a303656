# R9-05: fixed finite palette, all depths, explicit conductor and activation

## Status and exact claim

This is an elementary theorem about the **same ordinary integer** in all original
rows. It does not prove A303656. It does not say that a residual avoiding a finite
prime palette is a sum of two squares. It does give a finite, explicit structural
classification of every unbounded branch whose failure certificates use only a
fixed finite palette, with the Q4 shortcut allowed at every depth.


Let `P` be any finite set of primes `p=3 mod4`; it may contain 3. For a nonzero
signed integer r, write `v_p(r)=v_p(|r|)` and
`oddpart(r)=r/2^{v2(r)}` **with its sign retained**. Set `v_p(0)=infinity`.
Define

\[
 B_P(r)=[r\ne0\text{ and }\operatorname{oddpart}(r)\equiv3\pmod4]
 \ \lor\ \bigvee_{p\in P}[v_p(r)\text{ is finite and odd}].
\]

For `r>0`, this is a sound failure certificate for two squares. For negative r it
is only a signed auxiliary predicate; such a residual is never an active row.
`B_P(0)=false`, so zero residual always remains success.

For each original integer `n>1` the complete active menu is

\[
 D(n)=\{(c,d)\in\mathbf Z_{\ge0}^2:3^c+5^d\le n\},
 \qquad
 F_P(n)\iff\forall(c,d)\in D(n),\ B_P(n-3^c-5^d).
\]

Every `F_P(n)` would be a genuine original counterexample, because every active
residual is positive and has a certified obstruction. The converse need not hold:
an actual counterexample may require primes outside P.

### Theorem

The set `{n>1:F_P(n)}` is eventually periodic with an **explicit** modulus and
activation bound below. Its periodic part is precisely a finite set of residue
classes that, if nonempty, are entire arithmetic progressions of genuine original
counterexamples. If that finite residue set is empty, then beyond the explicit
activation bound every original candidate has an active residual that is safe at
Q4 and has even valuation at every p in P. A genuine failure of that row must then
use at least two distinct odd-valuation inert primes outside P.

The last statement is an escape condition, not a representation theorem.

## 1. Explicit conductor

For `P` nonempty put

\[
 o_p=\operatorname{ord}_p(5),\quad
 L_0=\operatorname{lcm}_{p\in P}o_p,\quad
 a_p=v_p(5^{L_0}-1),
\]
\[
 L=L_0\prod_{p\in P}p^{a_p\bmod2},\qquad
 h_p=v_p(5^L-1)=a_p+(a_p\bmod2).
\tag{1}
\]

Every `h_p` is a positive even integer. For `P` empty take `L0=L=R=1`.
In general define

\[
 R=\prod_{p\in P}p,\qquad h_2=2+v_2(L),\qquad
 M=2^{h_2}\prod_{p\in P}p^{h_p}.
\tag{2}
\]

No Wieferich assumption is used. The exact `a_p` include any base-5 Wieferich
depth and every p-primary factor in the orders of the other palette primes.

Define a bounded-depth predicate

\[
 b_P(r)=
 [v_2(r)\le h_2-2\text{ and }\operatorname{oddpart}(r)\equiv3\pmod4]
 \ \lor\ \bigvee_{p\in P}[v_p(r)<h_p\text{ and }v_p(r)\text{ odd}].
\tag{3}
\]

The first term is false for r=0, as are the others. This entire predicate depends
only on r modulo M. For the binary term, its deepest allowed valuation is h2-2,
so the unit modulo4 requires at most 2^h2. For p in P, a valuation below hp is
determined modulo p^hp.

## 2. Explicit smoothing lemma (including zero and signed residuals)

**Lemma.** Fix any integer n and nonnegative c,d, and write
`r=n-3^c-5^d`. If `b_P(r)=false`, there exists an ordinary integer

\[
 0\le t<4R
\]

such that, for

\[
 d'=d+Lt,\qquad r'=n-3^c-5^{d'},
\]

all of the following hold:

\[
 r'\ne0,\qquad v_p(r')\le h_p\text{ and even for every }p\in P,
\]
\[
 v_2(r')\le h_2,\qquad\operatorname{oddpart}(r')\equiv1\pmod4.
\tag{4}
\]

In particular `B_P(r')=false`. The lemma by itself does **not** assert r'>0;
the exact activation guard is supplied in Section 4.

**Odd-prime proof.** Write `5^L=1+p^{h_p}u_p` with `p` not dividing `u_p`.
The binomial expansion gives, for every nonnegative t,

\[
 5^{Lt}-1\equiv t p^{h_p}u_p\pmod{p^{h_p+1}}.
\tag{5}
\]

If `e=v_p(r)<h_p`, it is even by the hypothesis, and the perturbation is more
divisible by p, so the valuation remains e. In this case we may require any
nonzero t modulo p.

If `v_p(r)>=h_p`, including r=0, put `z=r/p^{h_p}`. Require

\[
 t\not\equiv0\pmod p,\qquad
 t\not\equiv z(5^d u_p)^{-1}\pmod p.
\tag{6}
\]

At most two residues are forbidden, and p>=3, so at least one residue remains.
Then `v_p(r')=h_p`, a positive even integer. Notice that this argument uses the
actual next digit of the same n, not an independently selected row representative.

**Binary proof.** Write `5^L=1+2^{h_2}u_2`, with u2 odd and h2>=2. Modulo
`2^{h_2+2}` the quadratic binomial term vanishes, hence

\[
 (5^{Lt}-1)/2^{h_2}\equiv u_2t\pmod4.
\tag{7}
\]

Also `5^d=1 mod4`. There are three exhaustive cases:

* If `k=v2(r)<=h2-2`, the hypothesis gives oddpart(r)=1 mod4, and every t
  preserves that odd part because the perturbation is divisible by `2^{k+2}`.
* If `k=h2-1`, let `z=r/2^k`, which is odd. Choose the parity of t so that
  `z-2u2t=1 mod4`. Then `v2(r')=k` and its odd part is 1 mod4.
* If `k>=h2`, including r=0, let `z=r/2^h2` and select
  `t=u2^{-1}(z-1) mod4`. Then `r'/2^h2=1 mod4`, so its valuation is exactly h2.

These binary conditions leave at least one residue modulo4. Combine one such
residue with one allowed residue (6) at each p by ordinary CRT. A representative
lies in `[0,4R-1]`. Every p is odd, so there is no compatibility conflict. All
claimed finite valuations follow, proving (4).

This is also why one cannot simply throw away high valuation tails: one must
move the **same actual exponent d** by a common L and pay the activation cost.

## 3. Full all-exponent cover is exactly a finite low-depth cover

For every ordinary integer n,

\[
\boxed{
 \bigl[\forall c,d\ge0\;B_P(n-3^c-5^d)\bigr]
 \iff
 \bigl[\forall c,d\ge0\;b_P(n-3^c-5^d)\bigr].}
\tag{8}
\]

The reverse implication is immediate because b implies B. For the forward
implication, if one row has b false, the smoothing lemma supplies another actual
nonnegative exponent pair with B false, contradicting the asserted all-exponent
cover. This proof is over ordinary integers and does not use profinite compactness.

### Finite phase rectangle, including the nonunit base at p=3

Let

\[
 \gamma=v_3(M),\qquad O=\operatorname{ord}_{M/3^\gamma}(3),\qquad C=\gamma+O,
\tag{9}
\]

with order modulo1 defined to be1. Every residue `3^c modM`, c>=0, is attained
with `0<=c<C`: retain c<gamma exactly; for c>=gamma replace it by
`gamma+((c-gamma) modO)`. This preserves the full p=3 zero tail and every other
prime-power coordinate.

Moreover

\[
 \operatorname{ord}_M(5)=L.
\tag{10}
\]

To see this, put `w_p=v_p(5^{o_p}-1)`. Odd-prime lifting gives
`ord_{p^{h_p}}(5)=o_p p^{h_p-w_p}=o_p p^{v_p(L)}`. Their lcm is L: factors
already in L0 occur in the original o_p, and every extra palette-prime power is
retained in its own local lifted order. The binary local order is
`ord_{2^{h2}}(5)=2^{v2(L)}`, which divides L. The empty-palette case is direct.

Thus define the exact finite residue set

\[
 \mathcal C_P=\{r\in\{0,\ldots,M-1\}:\ 
 b_P(r-3^c-5^d)\ \forall\ 0\le c<C,\ 0\le d<L\}.
\tag{11}
\]

Then the all-exponent full cover in (8) holds iff `n modM` belongs to CP.
There is a deterministic finite computation for CP with no unbounded search or
assumed valuation cutoff. It can be very expensive; no useful complexity bound
is claimed.

## 4. Exact activation and eventual periodicity of original candidates

Take

\[
 \boxed{H_P=3^{C-1}+5^{4LR-1}.}
\tag{12}
\]

**The exact transfer theorem** is

\[
 \boxed{n\ge H_P\quad\Longrightarrow\quad
 F_P(n)\iff(n\bmod M)\in\mathcal C_P.}
\tag{13}
\]

If the residue is in CP, every original exponent pair is B-blocked by (8);
in particular every active row is blocked. Such an n cannot equal an original
shift because B(0) is false. It is a genuine original counterexample.

Conversely, if the residue is outside CP, choose a finite phase pair
`0<=c<C,0<=d<L` with b false. The smoothing lemma gives t<4R and hence

\[
 c\le C-1,\qquad d'=d+Lt\le4LR-1,
\]

so `3^c+5^{d'}<=H_P<=n`. Thus this is an active original row of the **same n**,
and it is not B-blocked. This contradicts F_P(n). No density or small-height
extrapolation appears in this argument.

In fact, every residue in CP gives genuine original counterexamples at **all**
ordinary n>1 in that class, not merely past HP. The eventual restriction is only
needed for the converse, because an escape shift could otherwise exceed n.

### Exact interval form

For any actual integer endpoints A<=B with A>=HP,

\[
 \{n\in[A,B]:F_P(n)\}=
 \bigcup_{r\in\mathcal C_P}
 \left\{r+Mj:
 \left\lceil\frac{A-r}{M}\right\rceil\le j\le
 \left\lfloor\frac{B-r}{M}\right\rfloor\right\}.
\tag{14}
\]

For an interval crossing HP, use (14) on `[max(A,HP),B]` and retain the literal
finite interval `[A,min(B,HP-1)]` separately. No endpoints are rounded away.

## 5. Meaning for the infinite same-n failure intersection

If CP is nonempty, the entire original conjecture is false, with a finite
all-exponent congruence obstruction. If CP is empty, P+Q4 cannot support an
unbounded original failure sequence: F_P has no point at or above HP.

Suppose CP is empty and n>=HP is nevertheless an original counterexample. The
row supplied in Section 4 has positive residual, odd part1 modulo4, and even
valuation at every p in P. Since it is still a nonnorm, the number of its distinct
odd-valuation inert primes is a positive even number. Therefore it has at least
two such primes outside P. This is a rigorous same-integer escape statement.

It does not prove those two primes cannot exist. The task's remaining global
gate is to control that escaping support while keeping the generated exponent
active; a fixed-palette argument alone cannot be rebranded as completion of the
whole failure intersection.

This also exposes the correct quantifier distinction. Separate anti-covers for
each fixed P do not give one original pair that survives the union of all P.
The present theorem supplies a quantified, explicit activation cost HP, rather
than replacing that missing interchange with a compactness assertion.

## 6. Actual controls and shortest replay

`python3 -O -B finite_palette.py` verifies the formulas and 2,560 smoothing
instances, including signed residuals and both zero labels. This is a proof-tool
replay, not an expanded finite A303656 search.

For `P={3,7}` the data are

\[
 L_0=6,\quad L=42,\quad h_3=h_7=2,\quad h_2=3,
 \quad M=3528,\quad C=44.
\]

The finite phase classifier has CP empty. A separate, smaller robust certificate
uses modulus

\[
 \widetilde M=32\cdot27\cdot343=296352
\]

and 20 distinct original shifts (21 original labels, because 28 has two). It
proves directly, for every ordinary n>=3126, that one of those shifts has a
positive residual with Q4 safe, v3 in{0,2}, v7 in{0,2}. Its independent verifier
uses literal residue sets, not producer valuation or bitset code:

```
python3 -O -B verify_robust_certificate.py
```

This unbounded local escape certificate still does **not** assert original
representability. It is a finite residue proof for a uniformly quantified local
property. It is separate from the general HP bound and makes no optimality claim.

**Positive smoothing control with activation.** Let

\[
 n=2+2^3 3^3 7^3 5^{169}.
\]

At `(c,d)=(0,0)` the residual has v2=v3=v7=3. Selecting t=4 gives the actual
new row `(0,168)`, which still lies below the same n; the new valuations are
`v2=3,v3=v7=2`, and the odd part remains1 mod4. Both high odd depths were
eliminated by one common exponent change.

**Local-safe is not norm.** At n=211, shift2 has residual
`209=11*19`. It is Q4-safe and has v3=v7=0, but is not a sum of two squares.
The same n actually has the original representation
`211=3^2+14^2+3^0+5^1`. Thus local escape cannot be mislabeled a representation
or a counterexample.

**Zero and activation negative control.** At n=28 both `(1,2)` and `(3,0)`
give zero success. The smoothing construction applied formally to those rows
produces `(1,44)` and `(3,42)` with negative residuals. They are valid signed
arithmetic controls, but inactive original rows. This is an exact countercontrol
to omitting the height guard.

## 7. Relation to inherited work and remaining audit

The two-square criterion, binomial lifting, ordinary CRT, and finite modular
power periods are elementary inherited inputs. R8's finite DAG and same-n
intersection are not repeated as a claimed unbounded theorem. The result here is
the explicit common-d smoothing and finite-conductor/activation classification
for every fixed P with all depths included.

No historical-first claim is made. The frozen repository has existing finite
p² anti-cover and finite-prime cardinality results. A later common-Wieferich
lower-bound theorem may imply empty CP for broad palettes, but it is not used
without independent verification. There is no conflict: the present theorem
does not assert CP is empty for arbitrary finite P.

The suggested independent implementation should compute `op`, exact `ap`,
the conductor and every phase from the frozen specification; separately verify
the smoothing congruences and the exact interval formula. It must reject claims
that CP empty proves A303656 or that an unbounded palette inherits the same HP.
