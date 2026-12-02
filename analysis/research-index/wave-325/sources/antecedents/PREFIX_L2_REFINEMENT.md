# A smaller actual-prefix error by retaining all short conductors

Let Z>=4 be an integer, q=lcm(1,...,Z), C=log X>=max(140,2Z), and take
the actual inner-rectangle lengths

    L_a=floor(log(X/4)/log a)+1, a in {3,5}.

Write J=mu_{X,q}*nu_q and H=P_q*nu_q, exactly as in #2057, and
S=sum_{d|q}1/d. All norms below retain the whole shared exponent coordinates.
Put L=log Z. Then the following new uniform estimate holds:

    Phi=||J-H||_q^2
       <= (50/(9C))*[(3/2)*(S-L)+8/5]
            +(325/108)*Z/C^2+(775/72)*S/C^2.          (P)

The first term is substantially smaller than (25/3)S/C. The saving does
not depend on knowing any multiplicative orders: every d<=Z is a divisor
of q, and its entire cyclic error has a deterministic short-conductor bound.
Conductors d>Z remain in the estimate; none are discarded.

## 1. The single-axis bounds, with the preperiod retained

For a in {3,5}, let e=v_a(d), k=ord_{d/a^e}(a), with ord_1(a)=1. The exact
identity from #2057 for L_a>=e is

    ||mu_{a,d}-P_{a,d}||_2^2
       =[e+e^2/k+b(k-b)/k]/L_a^2,
    b=(L_a-e) mod k.

For d<=Z, e<=d<=Z<L_a, k<=d, and b(k-b)/k<=k/4. Hence

    ||mu_{a,d}-P_{a,d}||_2^2 <=(e+e^2+d/4)/L_a^2.   (1)

For d>Z use the unchanged all-order bound

    ||mu_{a,d}-P_{a,d}||_2^2 <=1/L_a+e^2/L_a^2.     (2)

The norms in (1)--(2) are ordinary counting norms on probability vectors.
They are not Gaussian Haar norms. In particular k may be arbitrarily
large in (2); there is no unproved period-completion assumption.

## 2. The exact Gaussian conductor weights

Set w(d)=1 for odd d, w(d)=0 for d=2 mod4, w(d)=4 for 4|d. The primitive
Gaussian Parseval identity, followed by full additive Parseval and Young,
gives

    Phi <= 2 sum_{d|q} w(d)/d *
                [||mu_{3,d}-P_{3,d}||_2^2
                    +||mu_{5,d}-P_{5,d}||_2^2].       (3)

Here the factor d from additive Parseval cancels one of the two conductor
denominators. This is the same normalization as the frozen full-period proof.
The exact weighted total satisfies W_q=sum_{d|q}w(d)/d<(3/2)S.

Every integer d<=Z divides q. Its weighted harmonic mass is exactly

    W_low=H_Z-(1/2)H_floor(Z/2)+H_floor(Z/4).

Using H_n>log(n+1) for n>=1, H_n<=1+log n, and log2<7/10, one gets

    W_low > (3/2)log Z-(1/2+(3/2)log2)
           > (3/2)log Z-8/5.

Consequently the ENTIRE remaining weighted mass obeys

    W_high=sum_{d|q,d>Z} w(d)/d
           <(3/2)(S-log Z)+8/5.                     (4)

A check in the four residue classes of Z modulo4 also gives

    sum_{d<=Z}w(d)<=3Z/2.                            (5)

## 3. Weighted valuation moments and constants

Under the positive reciprocal divisor weights, the geometric prime-adic
moments are bounded by

    E(v_3)<=1/2, E(v_3^2)<=1;
    E(v_5)<=1/4, E(v_5^2)<=3/8.

They are independent of the 2-primary weight factor, an exact Euler-factor
identity for divisors, not an independence claim about exponent labels.
Thus

    sum_{d|q} w(d)(v_3(d)+v_3(d)^2)/d <=(9/4)S,
    sum_{d|q} w(d)(v_5(d)+v_5(d)^2)/d <=(15/16)S.

Use (1) on low conductors and (2) on all remaining conductors. Equations
(3)--(5) give

    Phi <=2W_high*(1/L_3+1/L_5)
       +(3Z/4)*(1/L_3^2+1/L_5^2)
       +(9S/2)/L_3^2+(15S/8)/L_5^2.

Finally L_3>=9C/10 and L_5>=3C/5 yield precisely 50/9, 325/108 and
775/72 in (P). This establishes (P) for every real X in the stated range.

## 4. A sharper ordinary Mertens input for S

Rosser--Schoenfeld (1962), printed page70, Theorem8, equation (3.29), gives

    product_{p<=Z}(1-1/p)^(-1)
       < e^gamma*log Z*(1+1/(2 log(Z)^2)), Z>=286.

The exact reciprocal divisor product S is smaller than this full Euler
product. With the independently checked e^gamma<891/500, one may use

    S < (891/500)*(L+1/(2L)).                         (5a)

The root directly inspected the original scanned equation and its range.
This removes the older artificial max(128,log Z) from the ordinary S
budget. The separate Gaussian split-prime bound has its own proof.

## 5. Application and limits

For a fixed starting parameter s, the standard Z=21*2^(s-6) and
C>=C0=(2/3)*2^s satisfy C0>2Z. Thus (P) can be inserted in BOTH the
actual squared error and its signed soft-test mixed term. The expression
decreases with C at fixed Z, so it proves a whole real half-line of X.

This is an estimate on the genuine finite exponent distribution. It does
not identify Gaussian multiplicity with a Boolean indicator. The zero-event
majorant and the actual-integer denominator conversion remain necessary.
