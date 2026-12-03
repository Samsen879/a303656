#!/usr/bin/env python3
"""Exact one-point Gaussian descent for H91, with a variable-factor veto.

Let s^2=-11, w=(1+s)/2, K=Q(s), L=K(i), A=50Z^2+9,
alpha=A+2s, and W=(A^2+44)/25. For even Z and 11 not dividing W:

  W is a Gaussian norm iff alpha=N_(L/K)(x+y*w) with x,y in Z[i].

The ring of integers of L is Z[i,w]: the relative traces against
1,i place any integer in (1/2)Z[i,w], and traces against 1,w place
it in (1/11)Z[i,w], using w^2-w+3=0. The trace discriminant of
this basis is 1936. Minkowski's bound 66/pi^2<7 leaves only ideals
of norms 4 and 5 other than 1. Over 2, (1+i) is prime of norm 4.
Over 3, i^2+1 is irreducible and there is no norm 3. The four
primes over 5 are the conjugates of (w+i), whose norm is 5.
Thus L has class number one. For an odd p dividing alpha away
from 11, its K-prime cannot divide both alpha and conjugate alpha:
their difference is 4s. Hence p splits in K and the only inert
relative valuations are the p=3 mod 4 valuations, with the same
exponents as in W. The norm-ideal criterion and principality give
alpha up to sign; multiply by ((3+sqrt(11))/(1+i)), of relative
norm -1, to fix the sign. Conversely take the Gaussian norm
x^2+x*y+3*y^2 and strip exactly two factors above 5.

Put l=2x+y, R=|y|^2, and l*conj(y)=4+iD. If y were even, a
representation in Z[i,s] would give a dot product 1 and
|v|^2=A+11|u|^2. Modulo 8 this is impossible: odd |u|^2 gives
|v|^2=0 or 4 although v has an odd coordinate, and even primitive
|u|^2 gives |v|^2=7. Thus y has both coordinates odd, R=2 mod 8.
Conversely D^2=11R^2+4AR-16 with R=2 mod 8 yields the oriented
reconstruction below, with no condition R=+/-2 mod 10.
Indeed each odd prime of R splits and only one of its orientations
can divide 4+iD, since an odd rational prime cannot divide its
real part 4. Its exponent there is at least its exponent in R.
At 2, D=2 mod 4 and (4+iD)/(1+i) has one ramified factor.
Thus the Gaussian gcd G below has norm R, y=conj(G) and l are
both odd in both coordinates, and x=(l-y)/2 is integral.

Multiplying x+y*w by powers of 10+3sqrt(11) preserves alpha.
Put lambda=10+3sqrt(11). Choose a power so that
|v|/sqrt(|alpha|) is in [lambda^(-1/2),lambda^(1/2)]. Then
|v|^2+|tau(v)|^2 is at most 20*|alpha|, since lambda+1/lambda=20,
where tau conjugates w and fixes i.
Since 11R=|v-tau(v)|^2 and v*conj(tau(v))=alpha, it suffices to
search (11R+2A)^2 <= 10000*W. The scalar search is still huge.

A variable branch that cannot work is R=2*j^2, Z>=3*j^3:
then D^2-(20*j*Z)^2 lies strictly between 0 and 40*j*Z+1.
This includes the genuine Pell-dependent primitive Gaussian choice
y=(1+i)(X_m+2i)^2, m=floor((n-1)/6), j=X_m^2+4. Namely
Z_n>gamma^n/64 and 3*j^3<=375*gamma^(6*m)<Z_n on the frozen orbit.
The two coordinates of y are odd with difference 8*X_m, so an
odd common divisor would have to divide both X_m and 4.
"""
from hashlib import sha256
from pathlib import Path
from runpy import run_path

PIN = 'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c'


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(a,n):
    return n*a[0],n*a[1]


def conjugate(a):
    return a[0],-a[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def norm(a):
    return a[0]**2+a[1]**2


def divrem(a,b):
    d = norm(b)
    q = tuple((2*x+d)//(2*d) for x in mul(a,conjugate(b)))
    r = add(a,scale(mul(q,b),-1))
    assert norm(r) < d
    return q,r


def exact_div(a,b):
    q,r = divrem(a,b)
    assert r == (0,0)
    return q


def gauss_gcd(a,b):
    while b != (0,0):
        a,b = b,divrem(a,b)[1]
    return a


def relative(x,y):
    return norm(x)-3*norm(y),2*mul(x,conjugate(y))[0]+norm(y)


def recover(W,Z,R,D):
    A = 50*Z*Z+9
    assert R > 0 and R%8 == 2 and D*D == 11*R*R+4*A*R-16
    assert D%4 == 2
    v = (4,D)
    G = gauss_gcd((R,0),exact_div(v,(1,1)))
    assert norm(G) == R
    y = conjugate(G)
    l = exact_div(v,G)
    x = exact_div(add(l,scale(y,-1)),(2,0))
    assert relative(x,y) == (A-2,4)
    result = add(add(mul(x,x),mul(x,y)),scale(mul(y,y),3))
    assert norm(result) == 25*W(Z)
    for _ in range(2):
        for pi in ((2,1),(2,-1)):
            quotient,rem = divrem(result,pi)
            if rem == (0,0):
                result = quotient
                break
        else:
            raise AssertionError('a factor of 5 was required')
    assert norm(result) == W(Z) and norm(mul((2,1),result)) == 5*W(Z)
    return x,y,result


def controls(src):
    assert relative((2,-1),(-1,-1)) == (-1,0)  # the sign-correcting unit
    assert relative((10,3),(0,-6)) == (1,0)    # the balancing unit
    assert add(add(mul((0,1),(0,1)),(0,1)),(3,0)) == (2,1)

    A8 = 1
    for a in range(8):
        for b in range(8):
            for c in range(8):
                for d in range(8):
                    assert (a*c+b*d)%8 != 1 or (
                        norm((a,b))-11*norm((c,d))-A8
                    )%8 != 0

    # Exact positive norm controls over integers Z, outside the frozen orbit.
    for Z,R,D in ((4,58,474),(12,10,538)):
        A = 50*Z*Z+9
        assert (11*R+2*A)**2 <= 10000*src['W'](Z)
        result = recover(src['W'],Z,R,D)
        print('nonfrozen positive Z, R, D, x, y, Gaussian output',Z,R,D,*result)

    # An unfolded height control for the variable formula, at n=7, m=1.
    x,z = src['GAMMA']
    X,Z = 1,0
    for _ in range(7):
        X,Z = x*X+250*z*Z,z*X+x*Z
    j = x*x+4
    R = 2*j*j
    assert Z >= 3*j**3
    target = 11*R*R+4*(50*Z*Z+9)*R-16
    assert (20*j*Z)**2 < target < (20*j*Z+1)**2


def frozen_attempt(src):
    E,S = src['E'],src['S']
    x,z = src['GAMMA']
    assert 15**2 < 250 < 16**2 and x+15*z > 2**26 and 2**26 > 64*375
    assert x%2 == 1 and E > 7 and S > 0
    for modulus in (8,11,25):
        assert src['pell'](S,modulus) == (1,0)
        assert src['pell'](E,modulus) == (1,8%modulus if modulus == 25 else 0)
    for t in (0,1,43494):
        n = E+S*t
        m = (n-1)//6
        assert n >= 6*m+1
        u = src['pell'](m,80)[0]
        y = mul((1,1),mul((u,2),(u,2)))
        j = u*u+4
        assert norm(y) == 2*j*j and y[0]%2 == y[1]%2 == 1
        assert norm(y)%8 == 2
        print('frozen variable y attempt',t,'X_m mod 80',u,
              'R mod 80',norm(y)%80,'height exclusion applies')


def main():
    path = Path(__file__).with_name('h91_first_joint_odd_veto.py')
    assert sha256(path.read_bytes()).hexdigest() == PIN
    src = run_path(str(path),run_name='h91_frozen')
    src['frozen_controls']()
    controls(src)
    frozen_attempt(src)


if __name__ == '__main__':
    main()
