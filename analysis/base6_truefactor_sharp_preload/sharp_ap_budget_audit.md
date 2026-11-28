# Sharp balanced count under an actual parameter-progression forcing budget

All logarithms are natural. This note separates a genuine forcing progression from an arbitrary single parameter that happens to have extra Gaussian factors.

## 1. Frozen setting and quantifiers

Use the exact #93 polynomials with `L>=1`, `A=9^L`, `B=25^L`, `D=12B-3A`, `E=A+10B`, `h=D-5`, `Delta=h^2+20E`, and `alpha=Delta-100+20(h+10)i`. Integral parameters have `y=0 mod10`.

Fix Gaussian divisors `G_1,G_2`, an integer residue `a`, and a positive integer period `T`, depending on `L,K` if desired, such that

\[
a\equiv T\equiv0\pmod {10},\qquad
G_i\mid Q_i(a+Tz)\quad\text{for every }z\in\mathbb Z.
\]

The divisors must be fixed over the full arithmetic progression. For one target in its height window let `R_i` be the number of distinct physical seeds obtained by switching only Gaussian divisors `Z|G_i`, optionally followed by units or conjugation and by any desired filtering. Extra factors of `Q_i(y)` that were not preloaded are outside this count.

Suppose

\[
\max_iN(Q_i(y))\le2^{K+O(1)},\qquad
\log T\le\left(\frac{\log2}{4}+o(1)\right)K.
\]

For fixed `L`, or uniformly for `L<=C log K` with `C` fixed, the balanced count satisfies

\[
\boxed{\log\min(R_1,R_2)
\le\left(\frac{(\log2)^2}{8}+o(1)\right)\frac{K}{\log K}.}
\]

The construction using bulk allowed primes and sublinear-cost angular correctors reaches this leading constant up to any fixed positive error. Thus this is a sharp count ceiling for the displayed full-progression forcing class, not for all representations of an arbitrary endpoint norm.

## 2. Exact polynomial identities behind the bad-prime split

With `V=-3+i`, one has

\[
\bar VQ_1(y)=f_1(y)=5y^2-hy+5-E-(h+10)i,
\]

\[
\bar VQ_2(y)=f_2(y)=5y^2+(-h+10i)y-5-E-hi.
\]

Their discriminants are respectively `alpha` and `Delta`; `N(V)=10`.

The rational coordinate contents are also controlled by fixed integers:

\[
Q_{1,x}+3Q_{1,y}=h+10,
\]

and, with `r=Q_{2,x}+3Q_{2,y}=h-10y`,

\[
\Delta+100=r^2+60r-200Q_{2,y}.
\]

Therefore `gcd(Q1x,Q1y)|(h+10)` and `gcd(Q2x,Q2y)|(Delta+100)`.

Set the explicit bad-prime integer

\[
\mathcal B_L=10(h+10)(\Delta+100)\Delta N(\alpha).
\]

Its logarithm is `O(L)`. No factorization is needed to define it or to bound its number of distinct prime divisors by `log_2 B_L`.

## 3. Every good oriented valuation enters the period in full

Let `p` be a split rational prime not dividing `B_L`, and let `pi` be either Gaussian prime above `p`. Because the coordinate content constants are units at `p`, at most one of `pi,bar(pi)` can divide a given actual `Q_i(y)`.

Suppose `pi^e|G_i`. The multiplication by `bar V` is a unit at `pi`. Thus throughout the progression,

\[
f_i(a+Tz)\equiv0\pmod {\pi^e}.
\]

Reducing `i` modulo `pi^e` identifies this with a quadratic congruence modulo `p^e`, with unit leading coefficient 5 and nonzero discriminant modulo `p`. It has at most two roots modulo `p^e`, by the elementary simple-root lifting argument. If `v_p(T)<e`, the parameter orbit `a+Tz modp^e` has at least `p>=3` distinct points, impossible. Hence

\[
p^e\mid T.
\]

Let `M_i^good` be the norm of the part of `G_i` supported at good split primes. The orientation uniqueness implies no double counting in that norm, and

\[
\operatorname{lcm}(M_1^{good},M_2^{good})\mid T.
\]

Inert Gaussian primes have real representatives and contribute no nontrivial angle; ramified prime switches only add a fixed unit ambiguity. Both can safely be ignored or included in the bad-prime count.

## 4. Shared rational primes do not improve the leading balance

The two actual endpoint norms differ by a fixed integer:

\[
N(Q_1)-N(Q_2)=2(D-E)=4(B-2A).
\]

Thus

\[
\gcd(M_1^{good},M_2^{good})\mid4(B-2A).
\]

There is an exact divisor-count identity, valid prime by prime:

\[
d(u)d(v)=d(\operatorname{lcm}(u,v))d(\gcd(u,v)).
\]

Write `r_L=omega(B_L)` and `J=1+floor(log_2(max_i N(Q_i)))`. The total choices at bad rational primes on each edge are at most `J^r_L`. Distinct divisor words can have the same endpoint rotation or the same seed, so this is an upper bound, not an equality. Up to a fixed unit/conjugation factor,

\[
R_1R_2\le64J^{2r_L}d(T)d(4(B-2A)).
\]

The elementary maximal-order estimate

\[
\log d(m)\le(\log2+o(1))\frac{\log m}{\log\log m}
\]

follows by splitting primes at `Y=(log m)/(loglog m)^3`: for `C=log m`,

\[
\log d(m)\le Y\log(1+C/\log2)+(\log2)C/\log Y.
\]

Applying it to `T` gives the required leading term. The bad-prime loss has logarithm `O(L log K)` and the shared-gcd term has logarithm `O(L)`. Both are `o(K/log K)` for the stated fixed or logarithmically growing layer range. More generally, the same upper argument only needs `L=o(K/(log K)^2)`, in addition to its displayed endpoint-height and period premises. Dividing the logarithm of the product bound by two proves the boxed balanced ceiling.

## 5. A native repeated-root control: full norm precision need not enter T

The bad-prime exclusion is mathematically necessary. At the actual layer `L=9`, take `pi=4-i`, of norm 17, and `pi^2=15-8i`. The root of `i` modulo `pi^2` is `I=38 mod289`.

The exact actual coefficients have

\[
\alpha(I)\equiv0\pmod {289},\qquad h\equiv234\pmod {289}.
\]

Completing the square shows every `y=3 mod17` solves the first endpoint equation modulo `pi^2`. Including actual integrality, the entire progression

\[
\boxed{y=20+170z\quad(z\in\mathbb Z)}
\]

therefore has `pi^2|Q_1(y)`. Yet `v_17(N(pi^2))=2` and `v_17(T)=1`. This is not rational-content cancellation: `17` does not divide `h+10`, so the first endpoint is primitive at 17.

The following short exact replay covers the full period, and the completed-square identity proves all integers:

```python
A,B=9**9,25**9
h=12*B-3*A-5; E=A+10*B
Delta=h*h+20*E
assert (Delta-100+20*(h+10)*38)%289==0
for z in range(17):
    y=20+170*z
    t,rem=divmod(5*y*y-h*y+5+3*h-E,10)
    assert rem==0
    x,w=h-3*t+1,t+3
    assert (15*x-8*w)%289==(8*x+15*w)%289==0
assert (h+10)%17!=0
```

At the next lifted `i`-root `I=2928 mod17^3`, the discriminant is `4*17^2 mod17^3`, so its valuation is exactly two. The repeated-root loss is real but bounded by this fixed discriminant valuation.

## 6. Optional stronger local lemma: bounded precision loss at a bad split prime

Let `p` be odd and different from 5, and let `f` be either `f_i` in the `pi`-adic ring. Its leading coefficient is 5. Suppose `f(a+Tz)=0 modpi^e` for every integer `z`, and let `nu=v_pi(Disc(f))`.

Evaluating at `z=0,+1,-1` shows

\[
v_p(T^2)\ge e,\qquad v_\pi(f'(a)T)\ge e.
\]

The identity `f'(a)^2-20f(a)=Disc(f)` then gives

\[
\boxed{e-v_p(T)\le\lfloor\nu/2\rfloor.}
\]

If `nu<e`, the derivative has valuation `nu/2`; if `nu>=e`, use `v_p(T)>=ceil(e/2)`. This proves the bound in both cases. In particular a bad prime has only a bounded precision discount at each fixed layer; it does not justify an arbitrary norm/period compression.

This local lemma can be combined with the bounded coordinate contents to replace the rough `J^r_L` treatment away from 2 and 5 by a fixed integer correction of logarithmic size `O(L)`. The simpler finite-support proof above is already sufficient for the requested leading constant and stated slow-layer range.

## 7. Lower count and the role of a very small ray density

For fixed `L`, let `c_L>0` be the prime density constant of the one chosen Gaussian ray class. Choose a sufficiently large fixed `C_L` so that there are more than `2m` distinct norm primes at most `C_L K`, where

\[
m=\left\lfloor\left(\frac{\log2}{8}-\delta\right)\frac{K}{\log K}\right\rfloor.
\]

The quantitative prime theorem guarantees this for all sufficiently large `K`. A tiny `c_L` changes `C_L` and the threshold, not the asymptotic logarithmic norm cost:

\[
\log(C_L K)=\log K+O_L(1).
\]

Two disjoint lists of `m` such primes therefore cost

\[
2m\log(C_L K)=\left(\frac{\log2}{4}-2\delta+o_L(1)\right)K.
\]

For uniform `L<=C loglog K`, the original explicit modulus bound and Kai 1.2.1 replace `C_L K` by `K(log K)^{A_C}`. The final relative-error Chebotarev argument in `uniform_log_layers_extension.md` strengthens this: for each fixed error `epsilon>0`, sufficiently small `c_epsilon>0` permits all `L<=c_epsilon log K` while retaining the same `kappa-epsilon` seed bound. Its bulk cost is explicitly paid by choosing the number of primes relative to their actual common norm bound.

For `b=floor(K/(log K)^3)` correction bins per edge, first pigeonhole into `O(bK^2)` angular cells. The chosen cluster has at least `2^m/O(bK^2)` distinct bulk rotations. One new correction prime per bin costs `O_C((log K)^2)`, hence all `2b` correctors cost `O_C(K/log K)=o(K)`. Every selected denominator uses exactly one corrector and a bulk subset, while all correctors are preloaded at the same target. This gives occupied bins of normalized gap `O(1/b)` and

\[
\log R_i\ge\left(\frac{(\log2)^2}{8}-\delta\log2-o(1)\right)\frac{K}{\log K}.
\]

Letting `delta` be chosen for any prescribed positive error matches the upper leading constant. No pointwise target theorem, ordinary-height theorem, or bound on unforced factors follows.

## 8. Failure modes excluded from the statement

- A small displayed modulus is not a forcing period unless all parameters in the full progression preserve the preloaded divisors. A single lucky target may have many additional factors.
- Rational Gaussian contents can make norm cost exceed parameter precision; the content identities and bad-prime split explicitly account for this.
- A repeated root can lower the required precision, as the actual `L=9,p=17` control shows.
- Shared primes across the two edges are constrained by the actual norm difference, not by an independence assumption.
- A fixed number of units or conjugations adds only a constant factor; repeatedly listing the same prime does not create independent choices.
- A large number of rotations does not establish a maximum-gap estimate. The correction-bin argument is a separate necessary part of the lower construction.
- If the number of permitted ray classes grows with the height, finite-class ordinary-height ceilings require a new analysis.
