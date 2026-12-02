# A periodic adaptive threshold for the actual integer window

This is a new soft-test family.  It uses the original finite survival
martingale and the already proved genuine Gaussian profile lower bound.
The method is proposed by root and independently derived here and by the
threshold agent.  The numerical inverse moments below are supplied by
the original-order coupon/pencil certificate.

## 1. Conditional inputs and exact quantifiers

Fix the same finite modulus `q` as in the actual-window proof, divisible
by 216 and all low-row primes through `Y=35801`.  Fix the original
physical phase selector.  For every selected seed address, every low
target history, and every finite terminal inert-prime set `A` containing
the low rows, write

    s=S_Y>0,  E[S_A | F_Y]=s,
    Var(S_A | F_Y) <= alpha*s^2+beta*s,
    A0=1+alpha,  b(s)=A0*s+beta,
    Q0(s)=(alpha*s+beta)/(A0*s+beta).                 (1)

Here `alpha,beta>0` are the unchanged frozen constants.  The Gaussian
profile `H=H_q` satisfies the pointwise inequality

    H >= lambda_kappa*S_A,
    lambda_kappa=kappa*kappa0/cstar,
    kappa0=8/225,  kappa in {1,2},                    (2)

where `cstar>=C_split(q)` is a fixed rigorously certified upper bound.
All variables in (1)-(2) are on the same original finite CRT target
space.  The selected phase, `s`, and `kappa` are periodic modulo `q`.
The #2059 inverse refunds prove the physical aggregate bound

    E Q0(S_Y) <= B.                                  (3)

They therefore apply unchanged to any test bounded conditionally by
`Q0(s)` plus an explicitly paid additional term.  No second refund is
added in the calculation below.

## 2. An exact conditional soft-square lemma

For a nonnegative random variable `U` with mean `s` and second moment
at most `s*b`, define `f_z(U)=(1-U/z)_+^2`.  The elementary quadratic
majorants give

    E f_z(U) <= Q0(s)+D_z(s),
    D_z(s)=(s/b)*(1-b/z)_+^2.                        (4)

For `z<=b`, use `f_z(U)<=(1-U/b)^2`.  For `z>=b`, use
`f_z(U)<=1-2U/z+U^2/z^2`; its expectation is at most
`1-2s/z+s*b/z^2=1-s/b+(s/b)(1-b/z)^2`.
The two-point law on `{0,b}` with mean `s` attains both bounds.

## 3. The adaptive periodic test

Choose any fixed `t>0`, and define

    T(s,kappa)=max(t, lambda_kappa*b(s)),
    a=1/T,       g=(1-H/T)_+,
    w=t*cstar/kappa0.                                (5)

These are legitimate `q`-periodic tests.  In particular, `0<=g<=1`
and `0<=a*g<=1/t`.  By (2), conditionally on the low targets,

    g^2 <= f_z(S_A),
    z=T/lambda_kappa=max(w/kappa,b(s)).               (6)

Applying (4), the first term in `E[g^2 | F_Y]` is exactly the same
`Q0(s)` as before.  The additional term vanishes when
`T=lambda_kappa*b`; when `T=t`, it is the original fixed-threshold
increment `D_(w/kappa)(s)`.

If `E[kappa^(-r) S_Y^(-r)]<=K_r` for `r>0`, then

    E D_(w/kappa)(S_Y) <= Delta,
    Delta=K_r*h_r*(w-beta)_+^(r+2)/(A0^(r+1)*w^2),
    h_r=4*r^r/(r+2)^(r+2).                           (7)

Indeed `s/b<=1/A0`; multiplication by `s^r` reduces the maximum to
that of `s^r(w-kappa*beta-kappa*A0*s)_+^2`.
The maximum occurs at
`s=r(w-kappa*beta)/((r+2)kappa*A0)` when this is positive.  Finally
replace `w-kappa*beta` by the larger `(w-beta)_+`.  This yields
the factor `kappa^(-r)` in (7).  Thus (3) proves

    E g^2 <= B+Delta.                                (8)

The conditional test threshold is allowed to depend on `s` because
it is fixed before the remaining target residues are exposed.  The
same fact validates (4) conditionally.  No independence of `s` and
the chosen phase is assumed.

## 4. The signed test has a much smaller second moment

Since `a` is measurable in the low target sigma-field, (4)-(6) imply

    E[a^2*g^2 | F_Y]
      <= Q0(s)/T^2 + D_(w/kappa)(s)/t^2.

The first term is at most `Q0(s)/(lambda_kappa*b(s))^2`.  Therefore
if

    E[kappa^(-2) S_Y^(-2)] <= K22,
    E[kappa^(-2) S_Y^(-3)] <= K32,

then

    E[a^2*g^2] <= Dtest,
    Dtest = cstar^2/(kappa0^2*A0^3)
              *(alpha*K22+beta*K32) + Delta/t^2.    (9)

To see the first part, calculate

    Q0(s)/(lambda_kappa*b(s))^2
      =cstar^2/kappa0^2 * kappa^(-2)
           *(alpha*s+beta)/(A0*s+beta)^3
      <=cstar^2/(kappa0^2*A0^3) * kappa^(-2)
           *(alpha*s^(-2)+beta*s^(-3)).              (10)

The joint factor in `K32` is `kappa^(-2)`, not `kappa^(-3)`.
Replacing it by the latter without a further factor is invalid.
The direct physical joint calculation avoids such a loss.

The original-order coupon/pencil gate proves the strict rational inputs

    K22 <7/20,   K32 <31/100,   K10 <24/5.            (11)

The first two follow from respectively
`M2<113/100, H22<153/500` and
`M3<51/40, H32<121/500`.  Their unrounded displayed products are
approximately `0.3443322838751879` and `0.30735489700653346`.
The same exact Fraction script checks all three moments by arguments
`2`, `3`, and `10`.  Their geometric and frozen-input dependencies are
documented in `COUPON_INVERSE_MOMENT_PROOF.md`.

## 5. Transfer to the original integer zero event

Let `Y_X(n)>=0` be the genuine finite inner-rectangle representation
count from the frozen actual-window proof.  Its labels and
multiplicities are unchanged.  Every original exceptional integer
satisfies `Y_X(n)=0`.  Pointwise for every integer `n`,

    1_(Y_X=0)
      <= [g-a*(Y_X-H)]^2
      =g^2+a^2*(Y_X-H)^2-2*a*g*(Y_X-H).             (12)

For `Y_X=0`, the square is `(g+aH)^2>=1`; for other values the
right side is nonnegative.  Since `a<=1/t`, the raw square term in
(12) is bounded by the same global genuine squared-error budget
divided by `t^2`.  No weighted squared-error theorem is needed.

For the signed term, use the same shaped lattice theorem with the
periodic test `F=a*g`, whose supremum is at most `1/t`.  Its finite
label main term is `<a*g,J-H>`, where `J` is the actual finite-label
profile.  With `Phi=||J-H||_q^2`, Cauchy-Schwarz and (9) give

    |<a*g,J-H>| <= sqrt(Dtest*Phi).                 (13)

Thus the previous signed payment `2*sqrt((B+Delta)*Phi)/t` is
replaced by `2*sqrt(Dtest*Phi)`.  All shaped lattice and periodic
endpoint errors for `F` retain their old `1/t` bound.  All raw
squared-error and denominator payments remain necessary.  The
full genuine window gate has the same form as before with this
one signed term replaced, and must be evaluated with outward
rational arithmetic for the chosen cutoff and every real
`X` above the asserted starting point.

This improvement uses positivity and a larger soft threshold on the
ordinary low fibers.  It does not claim that `J-H` is independent of
the head test, nor that the genuine conditional law of `S_A` is the
extremal two-point law used to prove (4).

## 6. Adversarial endpoint and measurability checks

The actual-window lattice lemma accepts every real `q`-periodic test;
it does not require a test to be a function of `H` alone or to be
smooth.  The selector reads the mod-216 slice and the five seed target
coordinates.  The low martingale reads only the selected phase and
the low inert target residues.  All these periods divide the chosen
`q`, as does `H`.  Thus `F=a*g` in Section 5 is an admissible single
periodic test over the whole window, despite its dependence on the
selected phase and `S_Y`.  There is no additional union bound over
the 216 slices or over the phases.

For each actual label, `s_label<=X/2`.  The exact half-open annulus
lattice bound therefore applies to `F` with the same two real
endpoints.  Since `|F|<=1/t`, its absolute endpoint payment is at
most the old bounded-test payment divided by `t`.  The other signed
term is the periodic `H*F`; its residue-count error is bounded by
`(q/X)<H,|F|><=(q/(tX))<H,1>`.  Here `<H,1>=1`; even the inherited
weaker `<H,1><3` bound suffices.  The raw square is still controlled
by the full `H`, so the exact identity
`||J||^2-2<J,H>+||H||^2=Phi` is unchanged.

In (12), equality with one on the zero event holds only when
`H<=T`; when `H>T`, the square is `(H/T)^2>=1`.  This distinction
does not weaken the indicator majorant.  Also `T` is fixed before
the continuation targets only after conditioning on the entire
selected seed and low target history.  The original variance bound
is applied in that same conditional space, including the selected
phase and its `kappa`; an unconditional variance bound alone would
not justify the argument.

Finally, passage from `X`-normalized sums to the true number
`N(X)=floor(2X)-floor(X)` multiplies positive payments by the same
`X/N(X)` bound as in the frozen proof.  Neither the adaptive test nor
the moment computation replaces `N(X)` by continuous length in the
reported integer proportion.
