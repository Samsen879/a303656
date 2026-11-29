# Linear conditional tail variance for the genuine squarefree local profile

## Main conclusions and exact quantifiers

Fix any one of the 36 canonical phases. Use the project's common independent
Haar exponent indices `(x,y)`, not independent label residues at different
primes. At `p>=7`, the label modulo `m_p` is

```
lambda_p(x,y) = 3^c0 * 9^x + 5^d0 * (5^18)^y,
m_p = p       for p=3 mod4,
m_p = p^2     for p=1 mod4.
```

At `p=5`, use the actual limiting label `3^c0*9^x mod25`; do not raise the
nonunit `5^18` to a profinite exponent. Target coordinates `n_p modm_p` are
independent uniforms. Let `F_y` be the target sigma-field of all rows up to y,

```
rho_p = 1-1/m_p,
delta_y = product_(5<=p<=y) rho_p,
S_y = delta_y^(-1) * mu{all rows through y survive}.
```

For each prime p define the **unconditioned genuine label atom**

```
a_p = max_t mu{lambda_p=t modm_p},
c_p = delta_(p-)^(-1) * m_p*a_p/(m_p-1)^2,
C_y = sum_(p>y) c_p.
```

Here `delta_(p-)` is the product over preceding prime rows; `a_p` is a
deterministic phase-dependent number, not a posterior atom. The following
statements hold for every fixed phase, with bounds uniform over the finite
set of 36 phases:

1. `C_y << y^(-1/2)` and the mean-one profile martingale is L2-bounded.
2. It has an L2 limit `S_infinity`, agreeing with R5's limit, and almost surely

   ```
   Var(S_infinity | F_y) <= S_y * C_y.                 (LCV)
   ```

3. In particular, on every positive finite target atom,

   ```
   P(S_infinity>0 | F_y) >= S_y/(S_y+C_y).
   ```

4. On the terminal zero event, `S_y=o(y^(-1/2))` almost surely. Therefore,
   for every fixed `0<gamma<=1/2`,

   ```
   P(S_y <= y^(-gamma)) -> P(S_infinity=0).           (LT)
   ```

   R5 obtained this lower-tail identification for `gamma<1/4` from an
   absolute squared-L2 error. The present argument uses the current mass in
   the conditional variance and reaches the square-root threshold.

5. With `pi_0=P(S_infinity=0)`, for every y and every t>0,

   ```
   pi_0 <= E[C_y/(S_y+C_y)]
        <= P(S_y<=t) + C_y/t.                       (Z)
   ```

   For any fixed `0<alpha<=1`, if every finite panel is positive,

   ```
   pi_0 <= C_y^alpha * E[S_y^(-alpha)].              (NM)
   ```

   Thus a sufficient remaining uniform bound with a direct vanishing numerical
   right side is

   ```
   E[S_y^(-alpha)] = o(y^(alpha/2))
   ```

   for one such alpha. In fact the weaker critical bound

   ```
   sup_y y^(-alpha/2) E[S_y^(-alpha)] < infinity       (CNM)
   ```

   for any one fixed alpha>0 already suffices. On a terminal zero,
   `(sqrt(y)*S_y)^(-alpha)` tends to infinity, contradicting Fatou if its
   expectations are bounded. The little-o criterion above is convenient
   when a direct numerical zero-probability bound is wanted. Neither bound
   has been proved uniformly in y for the actual infinite 3/5 profile.

These are local-profile theorems. They do not assert that the zero mass is
zero. Through R5 they give a sharper explicit missing gate for fixed-Q long
windows; they do not provide a moving-Q critical short-window estimate or a
pointwise representation of a prescribed integer.

## 1. The one-step estimate, retaining the posterior normalization

At a positive old target atom let

```
alpha_old = mu{old rows survive} = delta_old*S_old.
```

The true posterior label law is Haar restricted to the entire old survivor
set. Let `w_t` be its mass at the new label residue t. Since intersection with
the old survivor set cannot increase unnormalized mass,

```
w_t <= a_p/alpha_old,
sum_t w_t = 1,
sum_t w_t^2 <= max_t w_t <= a_p/alpha_old.             (A)
```

This inequality is valid under arbitrary old correlations between the two
exponent axes. It does not claim that the posterior is still uniform or that
the new multiplicative order supplies a fresh coordinate.

The new target coordinate is independent and uniform on m=m_p values. The
exact ratio and its conditional variance are

```
R = S_new/S_old = (1-w_(n_p))/(1-1/m),
Var(R | old) = [m*sum_t w_t^2-1]/(m-1)^2.
```

Combining with (A) gives

```
E[(S_new-S_old)^2 | old]
 <= S_old^2 * m*a_p/[alpha_old*(m-1)^2]
 = S_old * delta_old^(-1)*m*a_p/(m-1)^2
 = S_old*c_p.                                      (1)
```

At an old zero the next mass is identically zero, so (1) remains true.
The factor `delta_old^(-1)` is essential. The bound is **linear in the old
normalized mass**, not a uniform bound on the relative variance.

## 2. Summability with a square-root tail

For inert p, condition on x and vary the independent Haar y. The map
`(5^18)^y modp` has exactly `ord_p(5^18)` distinct equally likely values.
Thus

```
a_p <= 1/ord_p(5^18).
```

Conditioning on y gives the other-axis bound; in fact

```
a_p <= 1/max(ord_p(9),ord_p(5^18)).
```

The latter can sharpen a finite implementation. The first suffices for the
uniform theorem. At split primes one may use the elementary bound `a_p<=1`;
the analogous two unit-axis order bounds modulo p^2 are also available.

Ordinary elementary prime-product bounds give

```
delta_(p-)^(-1) <= product_(q<p)(1-1/q)^(-1) << log p.  (2)
```

Only the all-prime upper bound is used, not a prime-number theorem in a
progression. For completeness, take `sigma=1+1/log p`. The ratio of the
Euler product at 1 to that at sigma has bounded logarithm: its k=1 term is
at most `(log p)^(-1) sum_(q<p)log(q)/q=O(1)` by Chebyshev and partial
summation, while its k>=2 terms are absolutely bounded. The product at
sigma is at most `zeta(sigma)<=1+log p`, proving (2).

For fixed B>1, on a dyadic prime interval `P<p<=2P`,

```
sum 1/[p*ord_p(B)] <<_B 1/[sqrt(P)*log P].            (3)
```

Indeed primes of exact order k divide `B^k-1`, so at most
`k log(B)/log(P)` of them occur in that interval. For `k<=sqrt(P)`, summing
their contributions gives

```
(log B)/(P log P) * sum_(k<=sqrt(P)) 1
  <<_B 1/[sqrt(P)log P].
```

For larger orders use `1/ord<=1/sqrt(P)` and Chebyshev's
`#(P<p<=2P)<<P/log P`. This proves (3) without any individual-order
conjecture.

At inert primes, (2) multiplies (3) by `O(log P)`, so the dyadic sum of c_p
is `O(P^(-1/2))`. At split primes,

```
c_p << log p/p^2,
sum_(P<p<=2P,p split) c_p << 1/P
```

by the same elementary prime count. Summing dyadic tails yields

```
C_y << y^(-1/2) + y^(-1) << y^(-1/2).               (4)
```

The prime 5 is only a finite initial row. All implied constants are finite,
depend at most on the fixed bases, and are uniform across the canonical
phases.

## 3. L2 convergence and the conditional terminal variance

Taking expectations in (1) gives

```
E[(S_new-S_old)^2] <= c_p E[S_old] = c_p.
```

Orthogonality of martingale increments and `sum c_p<infinity` prove L2
boundedness directly. Thus this proof of the local L2 limit does not need
the higher actual-gap Euler-product moments used in R5. Uniqueness of the
L2 limit identifies it with R5's profile.

More strongly, for a later finite cutoff T, conditional orthogonality and
the martingale identity `E[S_(p-)|F_y]=S_y` give

```
E[(S_T-S_y)^2 | F_y]
 <= sum_(y<p<=T) c_p E[S_(p-)|F_y]
 = S_y sum_(y<p<=T)c_p.
```

Let T tend to infinity. L2 convergence makes the squared differences
converge in L1, so their conditional expectations also converge in L1;
passing through a subsequence, or using the closed-martingale identity,
preserves the almost-sure inequality. This proves (LCV) simultaneously for
the countably many prime cutoffs. It also gives the slightly sharper
absolute remainder `E[(S_infinity-S_y)^2]<=C_y=O(y^(-1/2))`.

## 4. The terminal zero event and the missing uniform estimate

Let `pi_y=P(S_infinity>0 | F_y)`. Conditional Cauchy--Schwarz gives

```
S_y^2 <= E[S_infinity^2|F_y]*pi_y
       <= S_y*(S_y+C_y)*pi_y.
```

On a positive old atom, `pi_y>=S_y/(S_y+C_y)`. On a finite zero, the
terminal mass is also zero. Upward martingale convergence gives
`pi_y -> 1_(S_infinity>0)` almost surely. On the terminal zero event,
therefore, either S_y is eventually zero or

```
S_y/(S_y+C_y) ->0, hence S_y/C_y ->0.
```

Together with (4), this proves `S_y=o(y^(-1/2))` on that event. On the
positive event `S_y` converges to a positive number. The indicators in (LT)
therefore converge almost surely, including at gamma=1/2, and bounded
convergence proves the probability statement. The critical endpoint follows
from this eventwise argument, not from substituting it into an error bound
that would only give O(1).

The complementary conditional zero probability is at most
`C_y/(S_y+C_y)`, with value 1 at a finite zero. Averaging proves (Z).
For a positive S and `0<alpha<=1`,

```
C/(S+C) <= min(C/S,1) <= (C/S)^alpha.
```

This proves (NM). If a finite zero cylinder exists, the corresponding
negative moment is infinite; alternatively separate its probability before
applying the inequality on positive atoms. No negative-moment estimate is
assumed in deriving the conditional variance theorem.

For the critical O-bound (CNM), no restriction alpha<=1 is needed. By the
eventwise part of this section, on a terminal zero the nonnegative random
variables `(sqrt(y)*S_y)^(-alpha)` tend to infinity. A uniform expectation
bound and Fatou exclude such a set of positive probability. Equivalently,
the posterior-energy estimate below bounds a positive moment of Gamma_y,
making the family Gamma_y tight.

## 5. A sharper finite two-panel posterior-energy gate

On `S_y>0`, define the genuine posterior energies

```
Gamma_y = E[S_infinity^2|F_y]/S_y^2,
Gamma_(y,T) = E[S_T^2|F_y]/S_y^2.
```

Then

```
Gamma_y-1 <= C_y/S_y,
0 <= Gamma_y-Gamma_(y,T) <= C_T/S_y.                 (G)
```

For the second bound, condition (LCV) first at T and then at y:

```
E[(S_infinity-S_T)^2|F_y] <= C_T E[S_T|F_y]=C_T S_y.
```

If the old finite panel has no zero and its full exponent-period size is
`L_y=P_c(y)P_d(y)`, then `S_y>=1/L_y`. Thus

```
0<=Gamma_y-Gamma_(y,T)<=C L_y/sqrt(T)
```

uniformly on all old target atoms. The proof-level cutoff
`T_y=(y L_y)^2` makes this error O(1/y), replacing the older crude
`L_y^2 * absolute-L2-tail` bound and its much larger cutoff. This is not a
recommendation to enumerate the resulting enormous panel. A useful finite
implementation should use its actual old S_y and a certified tail envelope.

## 6. Explicit remaining gate and limits of the advance

Any one of the following would now suffice for local positivity:

* `P(S_y<=y^(-1/3))->0`; then (Z) gives a zero-mass upper error O(y^(-1/6)).
* The endpoint lower-tail limit `P(S_y<=y^(-1/2))->0`.
* For one fixed `alpha>0`, `E[S_y^(-alpha)]=O(y^(alpha/2))`.
* A suitable tightness bound for the genuine posterior terminal energies.

None has been established for the actual infinite family. Finite all-target
survival, even together with (LCV), is not enough: a bounded martingale can
converge to zero on positive measure while its conditional variance is
linear in its current small mass. The separate countermodel supplied by the
uniform-bound audit records that logical obstruction.

The most consequential new step is (1), followed by conditional summation.
Its delicate normalization is `alpha_old=delta_old*S_old`; omitting delta,
replacing the posterior law by an unconditioned collision law, or treating
the bound on `Gamma_y-1` as uniform when S_y is small would invalidate the
argument. Those are separate from R5's long-window conic/correlation input,
which is still needed to transfer a future zero-mass closure to true edges.

## 7. How a finite negative-moment certificate can be used

If an exact finite block argument certifies `E[1/S_Y]<=K_Y` at one cutoff Y,
then the local zero mass satisfies `pi_0<=min(1,K_Y*C_Y)`. This is stronger
information than a finite minimum profile alone. It is still a one-cutoff
bound. An asymptotic constant in `C_Y<<Y^(-1/2)` that has not been made
explicit does not supply a numerical value for `K_Y*C_Y`; one must not turn
that notation into an unproved numerical probability.

A uniform family of such negative-moment certificates, or one meeting the
critical growth bound (CNM), would settle local positivity. Establishing
such a family is the remaining structural task, distinct from verifying
one large finite panel.

The root's new finite certificate at Y=35801 has been independently audited
for all 3801 exact row orders, all ordinary deletion groups and the rational
inverse-cost arithmetic in `inverse_cost_independent.py`. It gives, for each
of the 36 fixed phases,

```
E[1/S_35801^SF] < 7202961/5438000 < 4/3.
```

Its four geometric pencil-survivor bounds are supplied by the separate
full-fiber certificate; the independent cost script explicitly does not
claim to regenerate those coset tables. Conditional Jensen gives the same
4/3 bound for every subpanel W of the complete panel through 35801:
`S_W=E[S_35801|F_W]` implies `E[1/S_W]<=E[1/S_35801]`.

This yields a genuine finite lower-tail certificate without enumerating all
target CRT residues. Since E S_W=1,

```
E[(S_W-1)^2/S_W] = E[1/S_W]-1 < 1/3.
```

For `0<t<1`, the integrand is at least `(1-t)^2/t` on S_W<=t, so

```
P(S_W<=t) < t/[3(1-t)^2].
```

At the endpoint panel, 189^2<35801 and hence

```
P(S_35801<=35801^(-1/2))
 <= P(S_35801<=1/189)
 < 63/35344 < 179/100000 = 0.179 percent.
```

This is an exact finite **local target probability**, uniform across the 36
phases. It is not an upper bound of 0.179 percent for the terminal zero mass
or for true integer no-edge exceptions. The terminal bound supplied by
(LCV) is instead `pi_0 <= (4/3) C_35801`. That required deterministic tail
has now been made explicit in `EXPLICIT_TERMINAL_ZERO_BOUND.md`:

* a short sieve to 35801 plus the Rosser--Schoenfeld estimates gives
  `C_35801<1/80` and hence `pi_0<1/60`;
* a separately implemented and independently replayed exact-order sum to
  ten million, followed by the same infinite analytic remainder, gives
  `C_35801<0.000603331893148`, hence `pi_0<1/1000`.

These are phase-uniform infinite-terminal local zero-probability bounds.
The latter does not require any finite survivor certificate beyond 35801,
because the longer computation bounds only unconditional label atoms and
the deterministic c_p coefficients. Neither bound establishes pi_0=0.

The same explicit argument also retains the normalization improvement for
every cutoff y>=35801. With
`r_y=product_(5<=p<=y,p=1 mod4) p/(p+1)`, it gives

```
C_y < (11/2) r_y/sqrt(y).
```

Thus the coarser endpoint and negative-moment gates above may be sharpened
to `S_y=o(r_y/sqrt(y))` on the zero event and, for one fixed alpha>0,

```
sup_y (r_y/sqrt(y))^alpha E[S_y^(-alpha)] < infinity.
```

This condition would imply pi_0=0; it has not been proved uniformly. It
uses only an exactly defined prime product and the explicit all-prime
estimates, without assuming a Mertens theorem in a progression. Full
derivation appears in Section 8 of the explicit-bound note.
