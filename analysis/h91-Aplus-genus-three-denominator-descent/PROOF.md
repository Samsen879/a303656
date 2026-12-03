# H91 A+: genus-three reduction and an unmixed denominator exclusion

Use the same reciprocal fiber, root field, trace branch and
original H91 cofactor as
[#3279](https://github.com/Samsen879/a303656/pull/3279).
We keep its unique twist gamma=-44+10s, s=sqrt(-11), and
E:y^2=xD(x), D(x)=x^2-6160x+9487500. This is only the A+
trace branch; there is no new frozen integer witness.

## Translation and rational lift conditions

Let U=P+T=(3036,-3036), eta^4=f+g omega, omega=(1+s)/2,
and N=Norm(eta). For A^2=4f-7g and 10b^2=10f-17g,
the associated point has

    x=759 A^2/b^2, y=1518 A N^2/b^3, tau=b^2/N^2.

Indeed the twist norm gives D(x)=3036/tau^2, and the sign of
A/b retains the prescribed sign of y. Write
J=3036(1+x/y)/(x-3036). The actual trace is
A_+=4J*(conjugate(eta)^2/b)^2, so the original trace test is
[J] in ±{1,10,11,110} as a rational squareclass.

The secant with slope (y+3036)/(x-3036) gives

    x(Q+U)=3036(x+y)^2/[x(x-3036)^2]=(J/tau)^2.

The second equality uses y^2=xD(x); the standalone checks
expand the first equality exactly. Because tau is a rational
square, the trace condition is equivalent to x(Q+U)=d^2*q^4,
d in {1,10,11,110}, q rational nonzero. Consequently
y(Q+U)=d*q^2*W with

    W^2=d^4*q^8-6160*d^2*q^4+9487500.

These are four nonsingular degree-eight hyperelliptic models
of genus three: the radicand at any zero of its derivative
is either 9487500 or D(3080)=1100, both nonzero.

The lift retains the actual twist. From a genus-three point
set Q=(d^2*q^4,d*q^2*W)-U and keep ordinary points with [x]=759.
Set tau=sqrt(3036/D(x))>0 and xi=tau*(x-3080+10s)/gamma.
The class condition and E equation make tau rational and
Norm(xi)=1. A rational twist lift requires both tau and
2+Trace(xi) to be nonzero rational squares. Conversely if
xi=h+ks then v^2=(1+h)/2 gives a norm-one square root
rho=v+(k/(2v))s when that second test holds. The exceptional
xi=-1 would force tau=-1 from the imaginary coefficients.
Taking eta=1+rho (or eta=s when rho=-1) yields
eta/conjugate(eta)=rho. Set b=sqrt(tau)*Norm(eta) and choose
the sign of A to match y. This constructs the two rational
quartic equations and retains the original trace-square test.
The usual exceptional parameters of #3279 remain excluded.

## Exact denominator obstruction, not a height scan

Write q=m/n reduced, n>0, and assume gcd(n,110)=1. Put
L=d^2*m^4-3080*n^4 and S=n^4*abs(W). Here S is an integer
because its square is an integer. S^2-L^2=1100*n^8 implies
the positive integers R_-=(S-L)/2 and R_+=(S+L)/2 have
product 275*n^8 and difference L. At any p|n, L is a unit
because d|110 and gcd(m,n)=1. Thus the whole p-part lies in
one factor. Write n=n_- n_+, gcd(n_-,n_+)=1, and

    R_-=r_-*n_-^8, R_+=r_+*n_+^8, r_-*r_+=275.

If 11 divides r_+, reducing the difference relation modulo 11
gives d^2*m^4 equal to the negative of a nonzero square:
r_- is 1,5,or 25 and 5 is a square mod 11. This is impossible.
Hence r_+ is 1,5,or 25 and the same modulus forces 11 not to
divide d. If r_+=5, then d^2*m^4 =
5*(n_+^8+616*n^4-11*n_-^8) has valuation one at 5, also
impossible because n is a unit there. Thus r_+=k^2 with k=1,5
and the exact condition is

    (d*m^2)^2
    = (k*n_+^4+(1540/k)*n_-^4)^2
      - ((1540/k)^2+275/k^2)*n_-^8.

If n_-=1 and n>=33, this is strictly between the displayed
square and its predecessor, for both k. If n_+=1 and n>=33
it is negative. The finite 1<=n<=32 remainder is checked
exactly for both unmixed assignments. Therefore both parts
are greater than one. Moreover at any prime p|n_+ the
unsquared expression for d^2*m^4 reduces to
-(275/k^2)*n_-^8, so -11 must be a quadratic residue modulo p.
Thus no integral or prime-power denominator coprime to 110 is
possible, and any such mixed denominator has a split prime.
Mixed supports and denominators meeting 110 remain open.

The replay also verifies genuine 89-adic local positive and
negative controls with the original A+ trace: t=-10*89^2 gives
even first-pole depth and local class +1; t=89 gives odd depth
while preserving the same reduction of Q. These are local lifts,
not rational solutions to the two lift tests. No global split
fiber or original integer cofactor is inferred.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -
