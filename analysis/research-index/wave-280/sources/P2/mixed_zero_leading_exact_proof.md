# Two zero-leading mixed charts excluded on every positive even index

These are two new entire infinite families on the literal frozen H91
orbit. Their signed parameters are actual integers at every frozen
index, satisfy the exact residues and physical budget, and nevertheless
cannot satisfy the exact signed square. No local passing test is treated
as a witness.

Let X_n+Z_n sqrt(250)=beta^n, beta=39480499+2496966sqrt(250). For every
positive EVEN integer n, define

    R_+(n)=11X_n+100Z_n+1,
    R_-(n)=(200Z_n^2+121X_n+1100Z_n+77)/11.

Then there is no J in Q satisfying, respectively,

    11R_+^2+(200Z_n^2+36)R_+-16=(10J)^2,              (+)
    11R_-^2-(200Z_n^2+36)R_--16=(10J)^2.              (-)

The second assertion allows R_- to be rational at a general even index;
it is an actual integer at every literal frozen index, as checked below.

## 1. What the index change means

Write n=2m with m>=1, and put Y=X_m, T=Z_m. The exact original Pell
coordinate identities are

    Y^2-250T^2=1,
    X_n=1+500T^2,
    Z_n=2YT.

This is a change of coordinates on one and the same original Pell
point, made to prove a uniform exclusion. There is no second
independent generalized-Pell exponent, no imposed equality of two
auxiliary exponents, and no old E/T-word search or forward construction.
In particular, the square coordinate J remains arbitrary rational data.

The smallest positive original Pell T is T1=2496966, and the positive
recurrence gives T>=2496966 for every m>=1. Also 15T<Y<16T.

## 2. Positive sign: an exact gap smaller than the true denominator

In the half coordinates the actual parameter is

    R=5500T^2+200YT+12,
    C=200Z_n^2+36=200000T^4+800T^2+36.

Set F=11R^2+CR-16 and

    Qnum=180000T^3+36000YT^2+77245T+6475Y,
    Q0=Qnum/18.

Reduction by the exact Pell equation Y^2=250T^2+1 gives the identity

    Qnum^2-324F
      =16234125875T^2+980882750TY+41277625.            (1)

All terms on the right are positive. Using Y<16T and T>=1 gives

    0<Qnum^2-324F<32000000000 T^2.

Also Q0>10000T^3 and F>0. Therefore

    0<Q0-sqrt(F)
      =(Qnum^2-324F)/[324(Q0+sqrt(F))]
      <10000/T<1/18.                                 (2)

If (+) held with J rational, q=10J would have integer square F,
so q would be an integer. Since 18Q0=Qnum is an integer, (2) would
make 18(Q0-q) a positive integer strictly below one. This is impossible.
The denominator 18 has not been replaced by one or rounded away.

## 3. Negative sign: exact reflection and a second denominator gap

For A=200Z_n^2+36 there is the algebraic identity

    11R^2-AR-16 =11(R-A/11)^2+A(R-A/11)-16.

For the displayed R_- one has

    R_--A/11=11X_n+100Z_n+41/11.

After clearing the ACTUAL denominator 11, put

    P=60500T^2+2200YT+162,
    F=11P^2+11CP-16*121,
    Qnum=1980000T^3+396000YT^2+849095T+71345Y,
    Q0=Qnum/18.

An exact reduction gives

    Qnum^2-324F
      =1954659240875T^2+118334677550TY+4976417425.     (3)

Again every term is positive. The physical inequality Y<16T gives

    0<Qnum^2-324F<4*10^12 T^2,
    Q0>110000T^3.

It follows that

    0<Q0-sqrt(F)<120000/T<1/18,                      (4)

because T>=2496966>18*120000=2160000. If (-) held with J rational,
the cleared square would be F=(110J)^2; its rational square root is
an integer. Equation (4) gives the same positive-integer-below-one
contradiction. This proves the negative-sign assertion.

## 4. Every original frozen physical gate on R is retained

The unchanged frozen constants satisfy E=12 mod15, S=0 mod15 and,
for this part, E=S=0 mod12. Thus every n=E+St is positive and even.
The original Pell recurrence modulo 10 has X_n=(-1)^n mod10, so
X_n=1 mod10 on the frozen orbit.

For R_+, integrality and positivity are immediate, and R_+=2 mod10.
Since X_n<16Z_n,

    R_+<276Z_n+1<Z_n^2

already for Z_n>=277, in particular for every positive original Pell
point. Hence 9R_+^2<9Z_n^4<50W(Z_n)-16.

For R_-, an exact modulus-11 period check gives

    beta^12=(1,0) mod11,
    (X_n,Z_n)=(1,0) mod11   on n=E+St.

Therefore (200/11)Z_n^2 is an integer multiple of 10, and

    R_-=(200/11)Z_n^2+11X_n+100Z_n+7

is an actual integer with R_-=8=-2 mod10. It is positive. Moreover

    R_-<(200/11)Z_n^2+276Z_n+7<19Z_n^2

for Z_n>=2496966, so 9R_-^2<3249Z_n^4<50W(Z_n)-16.

Thus these are actual infinite frozen integer parameter families,
with the correct sign-dependent residue and the real physical budget.
The exact square fails for all of them by Sections 2 and 3. The
original nine positive offsets, all 47 negative gates and e=73 are
unchanged because the Pell index itself is unchanged.

## 5. Controls, scope and next step

The checker independently expands both identities (1) and (3) in
integer polynomial arithmetic, constructs original Pell points at
n=2,4,12, and checks the true denominator gaps by cross multiplication
and integer square roots. It also checks the frozen moduli using the
full E and S integers. None of those finite checks is used to replace
the all-even-index proof.

Both mixed charts lie in the zero-leading branch of the earlier
quartic classification: R_+ is linear in X,Z, and R_- has the critical
quadratic slope 200/11. They are therefore outside the nonzero-square
leading theorem and outside R=P(Z^2)/Q(Z^2). Their exclusions use the
new exact half-coordinate residual identities above.

The same mechanism suggests the next precise gate for a more general
linear mixed chart R=(rX_n+wZ_n+e)/L at even n: after the coordinate
change its degree-six leading element is

    200000sL(500r+10w sqrt(10)).

If this is a nonzero square in Q(sqrt(10)), the square-root principal
part is odd, of the form d3T^3+d1T. One can calculate its true
denominator and residual exactly as above. The two explicit families
here are completely proved; the fully uniform coefficient-height
version for this entire zero-leading mixed class is not asserted in
this note. The actual tenth frozen norm witness remains UNKNOWN.
