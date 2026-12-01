# Finite inner-label projection: exact cancellation before any period approximation

This note concerns actual integers, with the same representation problem and the
same frozen exceptional constants `B_r` as PR #1529. It introduces a different
normalization of a subset of the actual exponential labels. It does **not** claim
that every zero of that subset is exceptional for the original problem.

## 1. Actual labels and probability spaces

Let `X` be any real number with `C = log X >= 9`. Set

\[
L_a=\left\lfloor\frac{\log(X/4)}{\log a}\right\rfloor+1
\quad(a=3,5),\qquad N=L_3L_5.
\]

Use the multiset
\[
\mathscr S_X=\{3^c+5^d:0\le c<L_3,\ 0\le d<L_5\},
\]
including duplicate numerical values. Every label is at most `X/2`, and
`L_3,L_5 >= C/2`, so `N >= C^2/4`. Define
\[
Y_X(n)=\frac1{\pi N}\sum_{s\in\mathscr S_X}r_2(n-s),
\qquad
A_X(F)=\frac1X\sum_{X<n\le2X}F(n).
\]
Here `r_2` counts signed ordered two-square representations, with `r_2(0)=1`.
The original exceptional event is contained in `{Y_X=0}`.

For `q` divisible by 4, let
\[
\nu_q(a)=q^{-1}\#\{u,v\bmod q:u^2+v^2\equiv a\bmod q\}.
\]
Let `mu_X,q` be the probability distribution of the **actual finite multiset**
modulo the whole `q`, and `P_q` the eventual whole-modulus common-exponent law.
Write
\[
J=\mu_{X,q}*\nu_q,\qquad H=P_q*\nu_q,
\qquad\|f\|_q^2=q^{-1}\sum_{a\bmod q}|f(a)|^2.
\]
Neither law is split into independent prime-wise exponent choices.

## 2. A pointwise positive-divisor kernel comparison

Put `K_q(h)=E_a nu_q(a)nu_q(a+h)`. For an odd prime power `p^j`,
\[
K_{p^j}(h)=(1-p^{-2})\sum_{0\le i<j}\frac{\mathbf1_{p^i\mid h}}{p^i}
+\frac{\mathbf1_{p^j\mid h}}{p^j}.
\]
For `2^j`, `j>=2`, and even `h`,
\[
K_{2^j}(h)=\frac12+3\sum_{2\le i<j}\frac{\mathbf1_{2^i\mid h}}{2^i}
+4\frac{\mathbf1_{2^j\mid h}}{2^j}.
\]
These follow by rearranging the exact primitive Gauss/Ramanujan expansions.
In the odd factors, lower the last coefficient by `1-p^-2`; in the binary
factor lower the last coefficient from 4 to 3. Because
\[
\prod_{p\mid q,\ p\text{ odd}}(1-p^{-2})\ge8/\pi^2,
\]
we obtain, for every nonzero even integer `h`,
\[
\boxed{
\frac{\kappa(h)}{\pi^2}-K_q(h)
\le\frac4{\pi^2}\sum_{\substack{d\mid h,\ d\nmid q\\d\text{ odd}}}\frac1d
+\frac{24}{\pi^2}\sum_{\substack{d\mid h,\ d\nmid q\\4\mid d}}\frac1d.
}
\]
Here `kappa(h)` is the true shifted-convolution main coefficient, equivalently
`4 sum_(d|h odd)1/d + 24 sum_(d|h,4|d)1/d`.

This inequality is for each actual shift. Its use does not require independent
labels, a limiting distribution, or a finite sieve interpretation.

## 3. Cancel the finite profile first

For different numerical labels `s,t` in the inner rectangle, the two true
shifted-convolution endpoints have main-term length exactly `X`, because
`s,t <= X/2`. Hence their normalized raw second-moment main term is
`kappa(s-t)/pi^2`.

The exact squared norm of `J` is the average of `K_q(s-t)` over all ordered
label pairs. The preceding pointwise inequality bounds the difference on
unequal pairs by the positive omitted-divisor average `R_off`. On equal pairs,
the subtracted `K_q(0)` is nonnegative and may be discarded in an upper bound.

There are at most `3N` equal-label ordered pairs. Indeed a nontrivial collision
with exponent differences `(u,v)>0` determines its two starting exponents by
the 3- and 5-adic valuations. There are fewer than `N` possible positive
difference pairs, and two orientations, besides the `N` identical pairs.
The elementary diagonal bound inherited from #1548 gives
\[
\text{diagonal}\le\frac3{\pi^2N}
  \bigl(288(1+\log(2X))+X^{-1}\bigr)<512/C.
\]

The same two-disk lattice calculation as #1534/#1560 gives the actual mixed
term `A_X(Y_X H)=<J,H>_q + endpoint error`. The periodic square term is
`A_X(H^2)=||H||_q^2 + endpoint error`. Therefore
\[
\boxed{
A_X((Y_X-H)^2)\le
R_{\rm off}+512/C+\|J-H\|_q^2
+10^{30}D X^{-1/32}
+120q^2X^{-1/2}+33q^3X^{-1}.
}
\]
The algebra uses
`||J||^2 - 2<J,H> + ||H||^2 = ||J-H||^2`.
There is no separate first-order payment for `<J-H,H>`.

For the literal spectral constant one may already use
`D32 = 2^(10*2^33)`, obtained from #1548 by using
`tau(m) <= D32 m^(1/32)` instead of exponent `1/256`. The original smoothing
width `Y^-1/16` then gives exponent `31/32` in the smoothing error, and a
strictly smaller exponent in the spectral term. The stronger independent
`D=2^48` improvement is not needed for the stopping numbers below.

## 4. Explicit omitted-divisor estimate

Take `w=2^n`, `n>=90`, and
\[
q=\operatorname{lcm}(1,\ldots,40000,3^w,3^j-1:1\le j\le w),
\qquad L=\log(4w^2).
\]
Decompose a divisor as `d=2^e3^f m`, `(m,6)=1`. Its main-coefficient weight is
\[
\frac4{\pi^2}\frac{b_e3^{-f}}m,
\quad b_0=1,\ b_1=0,\ b_e=6\cdot2^{-e}\ (e\ge2),
\quad\sum_e b_e=4.
\]
If `e<=n+2`, `f<=w`, and `ord_m(3)<=w`, all three coprime pieces divide `q`.
Thus an omitted divisor lies in at least one of three cases.

For `(m,6)=1`, the low-order cumulative reciprocal mass obeys
\[
F_6(t)=\sum_{\substack{(m,6)=1\\\operatorname{ord}_m(3)\le t}}\frac1m
\le\frac58\log(4t^2),\qquad t\ge w.
\]
This is exactly the #1629 explicit Mertens argument with the 2 and 3 Euler
factors removed. Integrating `F_6(t)/t^2` gives the large odd-order tail
\[
R_m\le\frac{15}{\pi^2}\frac{L+2}{w}
<\frac53\frac{L+2}{w}.
\]
The large binary-power tail has `e=h+2`, `h>=n+1`, and
`ord_(2^e)(3)=2^h`. Since the whole order is at least the maximum of the binary
and odd orders,
\[
R_2\le\frac{45}{8\pi^2}
 \sum_{h\ge n+1}\frac{2(h+1)\log2+2}{4^h}
<\frac{L+2}{w^2}.
\]
The exact sums used here are
`sum 4^-h=1/(3w^2)` and
`sum (h+1)4^-h=((n+2)/3+1/9)/w^2`.
The high-3-power tail is less than `400*3^-w`; a coarse bound
`sum_(m,6)=1 1/(m ord_m3)<154` is already sufficient.

For actual finite labels, fixing three exponents gives the collision bound
`rho_mu(d) <= 1/k_3(d)+1/L_3 <= 1/k_3(d)+2/C`.
Sum the finite-box term over `C^2`-smooth divisors using
`sum_smooth 1/d <=13(1+2 log C)`. For a nonzero actual shift `h`, the
complementary rough-divisor mass is at most
`sigma_-1(h) sum_(p|h,p>C^2)1/p <=26(1+2 log C)/C`.
Together, after the coefficient `24/pi^2<8/3`, these contributions are less
than `139(1+2 log C)/C`.

Consequently a fully explicit choice for `R_off+diagonal` is
\[
\boxed{
R(C,w)=\frac53\frac{L+2}{w}+\frac{L+2}{w^2}
+400\,3^{-w}+\frac{139(1+2\log C)+512}{C}.
}
\]
Optionally replace `5/3` by `61/40`, since `pi>3.14` implies
`15/pi^2<61/40`. All the other terms may remain unchanged.

## 5. A smaller squared period error for true finite probability measures

Let `S=sum_(d|q)1/d`. For any real `U>=1`, put
`T(U)=(5+2 log U)/U`. The finite inner-rectangle measure satisfies
\[
\boxed{
\Phi(C,U):=\|J-H\|_q^2
\le576S U^2/C^2+1696T(U)+16S/C.
}
\]
For completeness, the low-order probability-vector error is at most
`4(e_3+e_5+k_3+k_5)/C`. On `k_3,k_5<=U`, square this and use primitive
Gaussian Fourier weight at most `4/d^2`. Under reciprocal-divisor weights,
`E(e_3+e_5)<=3/4` and `E(e_3+e_5)^2<=13/8<2`, giving
`64S(2+3U+4U^2)/C^2 <=576S U^2/C^2`.

Partition the remaining denominators disjointly into `k_3>U` and
`k_3<=U,k_5>U`. On either part, Parseval and
`|muhat-Phat|^2<=2|muhat|^2+2|Phat|^2` give
`16/(d k_a)+16/(dC)`. The known whole-modulus order tail
`T_a(U)<=53T(U)` gives `1696T(U)`, and disjointness keeps the finite-box
payment at `16S/C`.

The #1629 Euler budget still supplies
`S<(15/8)L`, `C_sp<(65/256)L`.

## 6. Sparse signed tests

Assume the newly audited frozen low-tail interface
\[
\Pr_{H,r}(H\le h)\le B_r+A h,
\qquad A=(3/160)C_{\rm sp},\quad 0\le h\le h_*.
\]
The parent audit establishes `h_*>4.8e-8` uniformly when `C_sp<=50`.
For `g=(1-H/t)_+`, `t<=h_*`, layer cake gives
`E_(H,r)g^2 <= B_r+A t/3`.
Thus the signed finite-profile error on a fixed slice can be bounded by
\[
\frac X{N_r}\sqrt{\frac{B_r+A t/3}{216}\,\Phi(C,U)},
\]
plus the genuine lattice and periodic endpoint errors. The corresponding
full-window coefficient is `(X/N_X)*sqrt((Bbar+A t/3)*Phi)`.
This is an actual first-moment bound. The `1/216` comes from the Haar norm of
the slice indicator, not from any independent-exponent assumption.

Finally, the pointwise identity/inequality
\[
\mathbf1_{Y_X=0}\le g^2+(Y_X-H)^2/t^2-2g(Y_X-H)/t
\]
produces the same true zero-event certificate as the old soft threshold, now
with the new squared error and sparse-test first moment.

## 7. Explicit certified gates

The file `inner_gate.py` uses exact rational arithmetic and an integer square
root rounded upwards. All logarithms are replaced by `log 2<25/36`; it checks
all three exponentially decaying endpoint terms separately.

A smaller modulus-size bound is used:
\[
\log_2q<640000+(4w^2+12w)/5<(13/16)w^2.
\]
The first inequality follows from `40000<2^16` and `3^5<2^8`. It is checked
with integer arithmetic for each chosen `w`.

The following values give an additional probability payment strictly below
`3.5e-10`, the old #1629 budget:

| Scope | X >= | w | U | t | extra payment |
|---|---:|---:|---:|---:|---:|
| Full actual window | 2^(2^206) | 2^102 | 2^137 | 2^-30 | <3.284172552e-10 |
| Every fixed mod-216 slice | 2^(2^222) | 2^110 | 2^147 | 2^-30 | <3.016823893e-10 |
| Every fixed mod-216 slice, 61/40 tail | 2^(2^221) | 2^109 | 2^147 | 2^-30 | <3.463756122e-10 |

Therefore the old rounded #1629 rates can be preserved at these smaller
sufficient thresholds, subject to joining the separately audited new
low-tail and kappa inputs. This does not change the asymptotic B_r.

## 8. Native controls and limitations

`native_controls.py` independently constructs modular norm counts at
`q=8,24,72,120,360,840,1008` and checks the exact prime-power positive expansion.
For the genuine noninteger window `X=65537/2`, the inner label multiset has 54
members and 53 distinct values. At `q=840` it obtains

- `||J||^2 = 23339737/21432600`;
- `<J,H> = 187745713/171460800`;
- `||H||^2 = 10634123/9525600`;
- `||J-H||^2 = 220057/14288400`.

The actual unnormalized Gaussian second-moment total is `1069863872`, split
exactly into equal-label `101011904` and unequal-label `968851968`. The latter
is independently rebuilt from the actual two shifted-convolution endpoints.

These controls test normalization, duplicated labels, finite profiles and
endpoints. They do not by themselves prove an infinite tail or the spectral
shift bound; those are the analytic arguments above and the cited frozen
inputs.

## 9. Subsequent independently audited refinements (current gate: v3)

The earlier gates remain valid fallbacks. The current `weighted_inner_gate_v3.py`
uses four further inequalities, all proved independently by the parent and the
adversarial audit agent.

### Exact finite-period remainder

For a single axis with preperiod `e`, eventual period `k` and length `L_a`,
write `b=(L_a-e) mod k` when `L_a>=e`. The exact triangle bound is
\[
\|\mu_a-P_a\|_1\le\frac{2e}{L_a}
 +\frac{2b(k-b)}{L_a k}
\le\frac{2e}{L_a}+\frac{k}{2L_a}.
\]
For `L_a<e`, the first term alone is at least 2. After convolution of the two
actual axes, low orders `k_3,k_5<=U` give
`||mu-P||_1 <= [4(e_3+e_5)+2U]/C`. Consequently the old low-order coefficient
576 can be replaced by 20 for `U>=16`:
\[
\text{low energy}\le S(128+48U+16U^2)/C^2\le20SU^2/C^2.
\]
The constants `2e/L_a` and `k/(2L_a)` cannot separately be reduced for this
universal estimate: native examples `(a,q,L_a)=(3,9,2)` and `(3,7,3)` attain
them. The file `period_controls.py` checks 2048 exact finite-period controls and
these equality cases.

### Retain the subtracted cumulative mass in reciprocal-order tails

For any nonnegative reciprocal-order counting function `F`,
\[
\sum_{k>U}\frac{a_k}{k}
=\int_U^\infty\frac{F(t)}{t^2}\,dt-\frac{F(U)}U.
\]
Dropping the last term was unnecessary. For the coprime-six count,
`F_6(w)>=log(w)/3`, because all coprime-six `m<=floor(w)+1` have
`ord_m(3)<=w`; elementary harmonic inclusion-exclusion proves the lower bound.
This gives
\[
R_m\le\frac{11L+36}{\pi^2 w}.
\]
For the whole-denominator order count `Z_a(U)`, all `d<=floor(U)+1` qualify
once their `a`-power is removed, so `Z_a(U)>log U`. Its Mertens upper bound is
`(15/8)log(4U^2)` (the missing `a` Euler factor cancels the `a`-power geometric
sum). Hence for `a=3,5`,
\[
T_a(U)\le\frac{(11/8)\log(4U^2)+9/2}{U}.
\]
The resulting current period budget is
\[
\boxed{\Phi(C,U)=20SU^2/C^2+
          [44\log(4U^2)+144]/U+16S/C.}
\]
For arbitrary integer `w`, put `W=2^floor(log2 w)`. The binary omission tail
must be bounded by `(log(4w^2)+2)/W^2`, not by that expression divided by `w^2`.
The current `R` uses this conservative binary term.

### Cyclotomic modulus size

Every `3^j-1` divides `prod_(d<=w) Phi_d(3)`, while
`log Phi_d(3)<=phi(d)log3+3/4`.
The elementary Möbius identity gives
\[
\sum_{d\le w}\varphi(d)
\le\frac3{\pi^2}w^2+w\log w+\frac32w+\frac12
<\frac{61}{200}w^2\quad(w\ge40000).
\]
Use `pi>3.14`, `log 40000<11`, and monotonicity of the remaining ratio.
Therefore
\[
\log_2q<640000+\frac85\frac{61}{200}w^2+
                  \frac{109}{40}w
<\frac{49}{100}w^2.
\]
The last numerical gate holds already at `w=40000` and improves thereafter.
It does not require constructing the enormous reference modulus.

### Weighted head and split-kernel input

The parent independently recomputed the frozen physical-address winner counts
and the exact dyadic kernel weights. Its certified coefficients per unit
`C_sp` are

- full-window average: `7041247172467641/10^18`;
- every even slice: at most `10243819122878448/10^18`;
- every odd slice: at most `5469663764095373/10^18`.

They use the same frozen `B_r`, not a replacement exceptional event. The parent
also proved the split product estimate `C_sp^2<2 log(4w^2)` for
`log(4w^2)>=128`. These are separately documented by the parent; the finite
projection argument does not itself establish them.

### Current exact stopping numbers

Using `C >= (2/3)2^s`, the v3 rational gate certifies:

| Scope | s in X>=2^(2^s) | w | U | t | C_sp upper bound | Additional probability, upward at 10^-18 |
|---|---:|---:|---:|---:|---:|---:|
| Full actual window | 192 | 11*2^92 | 23*2^123 | 3/2^29 | 821/50 | 343865584/10^18 |
| Every fixed mod-216 slice | 210 | 11*2^101 | 23*2^135 | 2^-28 | 429/25 | 326220521/10^18 |

The independent audit wrote a separate budget calculator from the frozen
formulas and obtained the same ceilings. Its unrounded losses were
`3.4386558351674284e-10` and `3.262205209056215e-10`.
All endpoint errors, signed-support norms, finite-period terms and exact
slice normalizers are paid. In particular the two scopes have different
sufficient starting points.

Adding these rounded payments to the frozen exact table and retaining
`2e-18` full-window / `1e-18` slice comparison allowance gives optional sharper
finite rates:

- full window for every real `X>=2^(2^192)`:
  **strictly below 224.202371164764 ppm**;
- every even slice for every real `X>=2^(2^210)`:
  **strictly below 225.002172621323 ppm**;
- every odd slice for every real `X>=2^(2^210)`:
  **strictly below 226.887292088201 ppm**.

The original #1629 rounded rates remain valid at these smaller thresholds as
well. No asymptotic improvement to #1529 is asserted.
