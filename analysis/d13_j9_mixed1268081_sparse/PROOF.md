# Shared-stock and signed-band transfer

## Stock cover for a surviving allocation

Write (e=Fsu). The original low-s prime floor and height restrict
(u) to one or two prime factors with multiplicity. The signed
transfer attaches exact live allocation labels to each finite CRT
band. For a set of blocks (C) that intersects every surviving
allocation in a band, a genuine (u) has nonunit gcd with
(product of D_j for j in C), where (D_j) are the authenticated residual
stocks. Thus a unit gcd excludes the product before the literal
quotient and square conditions need to be checked. A nonunit only
marks an unresolved product. For a pair in distinct stocks,
(u) must divide the product of those two particular stocks.

The map checks all surviving orientations from the exact finite
bands. It minimizes the sum of the selected block bit lengths over
the six-stock hitting sets. For ((1268081,17)) the only remaining
allocation is (31,33), in both possible size orientations.
Either stock alone suffices for a unit-gcd test. The replay checks
both and also tests the exact remainder against their product.

## Exact band geometry and shared wheel

The original signed height is the inherited (E_L <= e <= E_U).
For the selected key (u) lies within the inclusive bounds
107964961121602426437934 and 110286894176241028509375.
The original residue mod 32 and the Hensel class mod (3^{19})
join with each archived mod-323 column. The code recreates the
allocation labels, all starting points, and the exact signed
counts, including the earlier covered bands. Four bands survive,
each 193,282,865 addresses at stride (D=12013134522912).

| (u mod 323) | First (u) | Nine gates | Plus 7 and 13 |
|---:|---:|---:|---:|
| 58 | 107964961124357525198593 | 3157 | 2508 |
| 96 | 107964961127890800058273 | 3211 | 2562 |
| 210 | 107964961126477490114401 | 3101 | 2438 |
| 248 | 107964961130010764974081 | 3116 | 2440 |

For a unit gate prime (ell), the archived allowed class
(v=e/F mod ell) transfers to a band (u=a+Di) as
```text
i+aD^(-1) ≡ v(sD)^(-1) (mod ell).
```
The CRT left and right wheel tables can therefore be built
once per (s), then translated for each band or sign. Their
moduli are 34,757,393 and 6,900,259, with 73,728 and 52,800 rows.
For (i=x+mt) with left residue (x), the allowed (t)
values lie in one cyclic interval of the sorted inverse-scaled
right table. A count-only join uses at most two bisections per
left row. It emits no addresses. The final selected-band joins
run in both directions and must reproduce those exact counts
and the same indices.

## Nonunit gate and original division

The chosen (s) has (v_{17}(Fs)=1). Write (e=17w).
At the original receiver, (17^2 divides N),
(sigma=9 mod 17), and (sigma+52A=17^2 mod 17^3).
These inherited congruences are recorded in the authenticated
order-cap proof. With an actual integral quotient (k=N/e),
the original trace divided by 17 satisfies
```text
(gk-13He)/17 ≡ g(N/17^2)w^(-1)-13Hw
      (mod 17).
```
The lower square is locally allowed at this precision since
its residue is 9. The upper square requires (1-T_0^2 mod 17)
to be a square, where (T_0) is the displayed trace class.
The replay reconstructs the allowed (u mod 17) as
({2,3,5,6,7,10,11,12,14,15}) and checks the four retained bands.
In particular, the signed in-height control with (u=1 mod 17)
fails this exact necessary gate. The other unit gates are
transferred only when their denominators are units.

The literal original dividend (N) is reconstructed from its
cyclotomic formula. The replay checks (D_31 * D_33 divides N/(Fs))
and coprimality with (Fs). A genuine product would yield the
original integer (k=N/e) and would still need
```text
L^2=sigma-(gk-13He)^2,  M^2=L^2+52A .
```
The candidate-stock intersection excludes this key before these
exact square tests would be needed. Other keys are outside
this exclusion.

## Budget

The small shortlist uses 12 AP bands across two distinct
denominators. There are 134,166 CRT constructions per denominator
and 126,528 retained wheel rows per denominator. The selected
product stage is admitted only if its exact nine-gate count is
at most 15,000, before the 7 and 13 refinements. The observed
nine-gate count is 12,585. Exact scalar work is 19,896 gcds and
9,948 remainders on 77-bit product coordinates against fixed
3635-bit and 4074-bit stock blocks or their 7708-bit product.
The other two shortlist entries execute no stock tests.
Two direct control windows of 1,024 positions verify sparse
joining against the physical residue tests without a window scan.
