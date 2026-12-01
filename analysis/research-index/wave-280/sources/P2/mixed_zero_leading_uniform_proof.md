# A uniform height theorem for zero-leading mixed charts at even indices

This extends the two explicit denominator-gap charts to an entire
coefficient family. The change n=2m is an exact coordinate change on
the original Pell point, used for exclusion. It does not equate two
independent generalized-Pell exponents or advance an old T word.

## Theorem

Let n=2m with m>=1. Let r,w,e,L be arbitrary integers, L>0, and set

    R=(rX_n+wZ_n+e)/L,
    H=max(|r|,|w|,|e|,L),
    alpha6=200000sL(500r+10w sqrt(10)),  s in {-1,+1}.

If alpha6 is a nonzero square in K=Q(sqrt(10)) and a rational J
satisfies the actual signed square equation

    11R^2+s(200Z_n^2+36)R-16=(10J)^2,                  (S)

then

    Z_m <=10^112 H^20.                               (1)

Consequently, for every positive even n>=152 and every such
coefficient choice with

    H^2<=2^n,                                       (2)

equation (S) is impossible. Coefficients may depend on n, and J is
arbitrary rational data, not a prescribed function. Integrality,
positivity, residue and the physical upper budget of R may all be
retained as extra constraints; they are not needed for (1).

## 1. Half coordinates and the odd principal part

Put Y=X_m, T=Z_m, so Y^2=250T^2+1 and

    X_n=1+500T^2,  Z_n=2YT,
    P=500rT^2+2wYT+(r+e),
    C=200Z_n^2+36=200000T^4+800T^2+36.

Clearing the actual denominator gives

    q^2=F=11P^2+sCLP-16L^2,   q=10LJ in Z.

The integer conclusion follows because a rational square root of
an integer is an integer. Replace q by its absolute value.

Write lambda=5sqrt(10), and set

    c2=500r+10w sqrt(10),
    c0=r+e+w sqrt(10)/50,
    F6=200000sL c2,
    F4=11c2^2+sL(800c2+200000c0).

Choose d3 in K, positive in the physical real embedding, with
d3^2=F6. As in the mixed-quartic proof, d3 is an algebraic integer
in Z[sqrt(10)]. For BOTH real embeddings sigma,

    |sigma(c2)|<600H, |sigma(c0)|<3H,
    |sigma(d3)|<20000H,
    |sigma(F4)|<6*10^6H^2.

Let N=Norm(d3). It is a nonzero integer, |N|<4*10^8H^2, and
|sigma(d3)|>1/(20000H). Define

    d1=F4/(2d3),   A3(T)=d3T^3+d1T.

Then |sigma(d1)|<6*10^10H^3. Since 50F4 is integral over Z, the
ordinary integer

    D0=100|N| <=4*10^10H^2

clears both coefficients: D0*d3,D0*d1 belong to Z[sqrt(10)].
The explicit formula is d1=(50F4)*d3'/(100N).

## 2. A bound on the actual square root, with no constant mismatch

The exact Pell relation implies

    |YT-lambda T^2-sqrt(10)/100|<1/(27000T^2),
    |Y-lambda T|<1/(30T).

Put P0=c2T^2+c0. Then |P-P0|<H/T^2, |P0|<603HT^2 and
|P|<604HT^2 for T>=1. Direct substitution gives

    |F-[F6T^6+F4T^4]|<300000H^2T^2.

For clarity: the cost of replacing P by P0 is below 220000H^2T^2;
the remaining T^2 and constant coefficients are at most 63600H^2
and 223H^2. Their sum is below the displayed bound.
Since the three leading terms of A3(T)^2 are F6T^6+F4T^4+d1^2T^2,

    |F-A3(T)^2|<4*10^21H^6T^2.

If T>10^8H^2, then A3(T)>T^3/(40000H). Hence

    |q-A3(T)|<2*10^26H^7/T.                          (3)

Write d3=a3+b3sqrt(10), d1=a1+b1sqrt(10), and construct the
rational polynomial on the half-Pell conic

    Q0(Y,T)=a3T^3+(b3/5)YT^2+a1T
              +[(b1-b3/500)/5]Y.                    (4)

The adjustment b3/500 is essential: the next term of YT^2 is
sqrt(10)T/100. With that adjustment the odd principal part matches
exactly, and

    |Q0-A3(T)|<5*10^8H^3/T.

Thus (3) gives |q-Q0|<3*10^26H^7/T. The true denominator of Q0
divides

    M0=2500D0 <=10^14H^2.

If T>10^41H^9, the difference has magnitude less than 1/M0.
Since q is an integer and M0Q0 is an integer at every integer Pell
point, one obtains the exact equality q=Q0. Unlike the mixed-quartic
case, there is no constant irrational mismatch: the principal part
and the expansion are odd in T.

## 3. Nonzero elimination, or a forbidden doubled identity

Let Qnum=M0Q0. Its four coefficients in T^3,YT^2,T,Y are integers
of absolute value below 10^25H^5. The raw coefficient mass of P
is at most 504H, so the raw mass of F is at most

    [11*504^2+200836*504+16]H^2=104015536H^2.

Reduction by Y^2=250T^2+1 increases mass by at most a factor 251;
the reduced mass of F is therefore below 3*10^10H^2. The reduced
mass of Qnum^2 is below 5*10^53H^10. Consequently

    Qnum^2-M0^2F=E0(T)+Y E1(T)

has total coefficient mass below 10^54H^10. If it is nonzero in the
half-Pell function field, its norm

    E0(T)^2-(250T^2+1)E1(T)^2

is a nonzero integer polynomial of coefficient mass below
10^111H^20. The actual equality q=Q0 makes T a root, so
T<1+10^111H^20<10^112H^20.

If instead the difference is zero as a function, it gives an exact
rational signed-square identity after the doubling map. That identity
is forbidden by an explicit local specialization, without needing a
general torus theorem. At

    (Y,T)=(1001/999,4/999),
    Z_n=2YT=8008/998001,

the exact original norm polynomial is

    W(Z_n)=4962439521295793070163909 /
            992027944069944027992001.

Its 179-adic valuation is exactly one: the numerator is 4296=24*179
mod179^2 and the denominator is 156 mod179. Also 11 is a quadratic
nonresidue modulo 179. A norm x^2-11y^2 from Q_179(sqrt(11)) has even
179-adic valuation, because its two lowest-valuation unit terms
cannot cancel modulo 179. The signed identity would give such a
norm for 100W, by

    [11P+s(100Z_n^2+18)L]^2-11Q0^2=100L^2W(Z_n).

This is impossible. All denominators in this identity are constant
and nonzero, so specialization has no pole.

Assuming T>10^112H^20 implies both earlier separation thresholds and
leads to a contradiction in either case. This proves (1).

## 4. Growing-height and frozen consequences

The exact original growth is Z_m>2^(26m-6)=2^(13n-6). From (1),

    13n<454+20log2H.

If H^2<=2^n, this implies 3n<454, which fails for every even n>=152.
The literal E,S are divisible by 2, so the theorem applies to every
frozen n=E+St whenever the coefficient condition (2) is met.

For a negative-sign critical-slope chart

    R=(200/11)Z_n^2+(rX_n+wZ_n+e)/L,

reflect by (200Z_n^2+36)/11. The resulting positive-sign linear
chart has coefficients

    r'=11r, w'=11w, e'=11e-36L, L'=11L.

Its actual height is at most 47H. The relevant leading element for
this critical MINUS chart is defined using the reflected PLUS sign:

    alpha6_critical=+200000L(500r+10w sqrt(10)).

The transformed positive-sign element is 121*alpha6_critical, so its
squareclass is unchanged. One must not insert s=-1 into the linear
chart's formula before reflecting; that would introduce a spurious
factor of -1. Thus the theorem also closes this whole
critical-slope family whenever its transformed height H' satisfies
(H')^2<=2^n; the sufficient condition 2209H^2<=2^n keeps every
denominator and constant shift explicit.

The exact two small-height mixed families proved separately are
stronger in their own scope: their positive residual signs close every
positive even n, without the n>=152 threshold.

The remaining mixed alpha6 that is not a square in K is not covered
by this theorem. No claim of a tenth frozen positive is made.
