# R7-03: a forced square in Q(sqrt(-11))

This is an independent ideal descent for the exact plus-model

    w^2 = 3036 m^4 - 6160 m^2 + 3125.                 (1)

It does **not** certify the original B+ test, and it does not use the
standard elliptic mapping of (1). The original signed reconstruction and
the extra test (X+m)/22 in Q^{x2} remain necessary.

This file records the first necessary ideal lemma of the research chain.
The later nonzero second-pairing certificate is in [Cassels–Tate proof](https://github.com/Samsen879/a303656/blob/dd20c3bd6a0d21eb36480159da9064786d356d42/analysis/r7-03-cassels-tate-rank-one/PUSHOUT_PROOF.md)
and [pushout replay](https://github.com/Samsen879/a303656/blob/dd20c3bd6a0d21eb36480159da9064786d356d42/analysis/r7-03-cassels-tate-rank-one/pushout_certificate.py); together with the independently certified
initial Selmer bounds and the 7-adic tangent module, it discharges the
rank-one gate and closes the original rational-c B+ branch. See
`BRIDGE_AUDIT.md` for the exact implication and frozen-cofactor scope.
Statements below that the lemma or a finite scan alone does not close
the original gate are logical limitations of this individual module,
not a claim that the later higher-descent result remains open.

## Theorem

Let m=a/b be a rational point of (1), where a,b are relatively prime
integers, b>0, and write w=n/b^2. Then n is an integer. We have

    a,b,n odd; 3 does not divide ab; 5 does not divide a;
    11 and 23 do not divide b.

Put s^2=-11. There are integers p,q, unique up to a simultaneous sign,
such that

    (p+q s)^2 = (45 b^2-44 a^2)+10(b^2-a^2)s.       (2)

Moreover

    gcd(p,q)=1, p odd, 8 divides q, 11 does not divide p,
    p^2+11q^2=|n|,
    pq=5(b^2-a^2),
    a^2=p^2-9pq-11q^2,
    b^2=p^2-(44/5)pq-11q^2.                         (3)

In particular the following is a forced square in H=Q(s):

    45-44m^2+10(1-m^2)s in H^{x2}.                  (4)

The assertion keeps both signs of w. The occurrence of |n| in (3) is
the positive definite field norm, not a replacement of the original
signed B+ norm root.

## Proof

Clearing denominators in (1) shows (n/b^2)^2 has numerator an integer;
equivalently a rational whose square is an integer is an integer, so
n=w b^2 is integral. If a=0, primitiveness gives b=1 and n^2=3125,
impossible; therefore a is nonzero.

If b is even, a is odd. For v2(b)=1, n^2/4 is 3 mod 8; for v2(b)>=2,
it is 7 mod 8. Both fail. If b is odd and a even, n^2 is 5 mod 16.
Thus a,b,n are odd. If 3 divides b, the right side of the homogeneous
quartic has valuation one at 3. If 3 divides a but not b, it is 2 mod 3.
Thus 3 does not divide ab. The same valuation-one argument forbids
11 or 23 dividing b.

If 5 divides a, then 5 does not divide b. At v5(a)=1, the middle term
has unique valuation 3. At v5(a)=2, the middle and constant terms have
valuation 5; their quotient by 5^5 is

    b^2 (b^2 - 2(a/25)^2) mod 5,

which is nonzero because 2 is a nonsquare mod 5. For v5(a)>=3 the
constant term has unique valuation 5. All possibilities give odd
valuation, a contradiction. Hence 5 does not divide a. In particular
n is a 5-adic unit.

Set

    eta=-22+5s,        N(eta)=759=3*11*23,
    F=1518a^2-1540b^2+5b^2s.

Direct expansion gives

    N(F)=759 n^2,
    F/eta=(45b^2-44a^2)+10(b^2-a^2)s.              (5)

The ring O_H=Z[(1+s)/2] is norm-Euclidean: after rounding the
coefficient of (1+s)/2 and then the real coefficient, the remainder
has absolute real part <=1/2 and absolute imaginary part <=sqrt(11)/4,
so its norm is <=15/16<1. Thus it is a principal ideal domain. Its only
units are +/-1.

The ideals (F) and (conjugate(F)) can have a common prime only above
2,5,11, or a divisor of b, since their difference is 10b^2s. The norms
are odd and prime to 5. A prime dividing b cannot divide F unless its
rational prime divides 1518, and those primes have already been
excluded from b. Thus the only common prime is the ramified prime
(s), where v_(s)(F)=1: its real part is divisible by 11 while the
coefficient 5b^2 of s is an 11-adic unit.

The primes 3 and 23 split. In both cases the unique prime dividing F
has the same orientation as the one dividing eta, because

    F = b^2 eta mod 3 O_H,
    F = b^2 eta mod 23 O_H,

and eta has norm exactly 3*11*23. Their exponents in F are odd,
because N(F)=759 n^2; their exponents in eta are one. At all other
split primes the exponent in F is even. No inert prime divides F,
because it would also divide its conjugate. It follows that every
prime ideal valuation of F/eta is a nonnegative even integer.
Consequently F/eta=epsilon gamma^2 with gamma integral and epsilon=+/-1.

Since a,b are odd, F/eta is 1 mod 8 O_H. The element -1 is not a
square mod 4 O_H: for gamma=u+v omega, omega=(1+s)/2, the coefficient
of omega in gamma^2 is v(2u+v). Its vanishing mod 4 first forces v
even, after which the real coefficient is u^2 mod 4, never -1.
This excludes epsilon=-1 and proves (2) with gamma in O_H.

Write gamma=(P+Q s)/2 with P,Q integers of the same parity. Its
imaginary coefficient P Q/2 is integral, so P,Q cannot both be odd.
Thus gamma=p+q s with p,q integers. Comparing coefficients yields
(3). The coefficient gcd in (2) is one: a common divisor of
45b^2-44a^2 and b^2-a^2 divides both a and b; the remaining possible
factors 2 and 5 are excluded by oddness and 5 not dividing a. Hence
gcd(p,q)=1. The identity pq=5(b^2-a^2) gives 40|pq. If q were odd,
p would be divisible by 8 and p^2-11q^2 would be 5 mod 8, whereas
45b^2-44a^2 is 1 mod 8. Thus p is odd and 8|q. Reducing the real
coefficient mod 11 gives p^2=b^2 mod 11, so 11 does not divide p.
Finally the positive field norm of gamma is |n|. This completes the
proof.

## Exact controls and limitations

* (a,b,n)=(1,1,+/-1) gives gamma=+/-1. Its two original square
  gates are 1/11 and 400/4401, neither a rational square.
* A nontrivial exact quartic point is

      m=4579/4223, w=+/-158778401/17833729.

  The square root in (2) is gamma=4401-3560s. This point comes from
  the exact identity

      (2156m^2-4400m+2245)^2
        -(3036m^4-6160m^2+3125)
        =1100(m-1)^3(4223m-4579).

  No elliptic transformation is used to generate this control.
  Its original B+ lift fails already because m/11 cannot be a norm
  from H: 4579=19*241 and 4223=41*103, with 19,241,41 inert in H,
  all to odd valuation. An actual theta=11t^2 would have
  m/11=N(t)>0, hence even valuations at inert primes.
* The new theorem is a necessary structural descent, not a global
  obstruction. It does not establish that the genus-three covers
  m=q^2 or m=11q^2 have no further rational points, and it does not
  close the original extra square gate.

## Combination with the separately derived m-squareclass gate

If the direct two-pole descent establishes [m] in {1,11}, then write
m=kappa(u/v)^2, kappa in {1,11}, with the fraction reduced as required.
The corresponding exact genus-three equations are

    w^2=3036 q^8-6160 q^4+3125,
    w^2=44450076 q^8-745360 q^4+3125.

The second polynomial uses 11^4 and 11^2. The polynomial
367356q^8-67760q^4+3125 would instead correspond to m^2=11q^4 and
must not be substituted for the genuine rational m=11q^2 branch.

After primitive normalization a=kappa u^2, b=v^2 (with the possible
11-cancellation handled before normalization), equations (3) give
two simultaneous fourth-power conditions. Proving their rational
point set, or a stronger class restriction on gamma compatible with
the original B+ gate, remains an explicit next mathematical task.
