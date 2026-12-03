#!/usr/bin/env python3
"""Square-product obstruction for reflected collections of frozen Pell indices.

Write D=2**52, Y=gamma**(2*n), V=gamma**(2*h), where h is the
unique largest offset and the multiset of m offsets is stable under
negation. For n>(m+1)*h, we have V>D and Y>D*V**(m+1).

With f(x)=sqrt(1+356*x+49286*x*x+356*x**3+x**4) at x=0,
write c_j for the coefficients of prod f(gamma**(-2*d)*x).
Then Y**m*sum c_j/Y**j is the square root of 10000**m times
the product of W_(n+d). For j<=m the c_j are integers by
integrality and quadratic conjugation. The trace grid is
H=c_m+sum_(j<m) c_j*(Y**(m-j)+Y**(j-m)).

After division by V**(m+1)/Y, sqrt(product)-H has main term
f_(m+1). With A_j=[x**j](sum |f_i| x**i)**m, its error is less
than (A_(m+1)-|f_(m+1)|)/D + A_(m-1)/D**2 + 1:
* every nonmaximal contribution to c_(m+1) loses a factor D;
* the conjugate term of order 1/Y is c_(m-1)/Y;
* Cauchy's bound |c_j|<=2**m*(512*V)**j bounds the two other
  tails. Their normalized bounds are 2**(-42*m-33) and
  2**(-41*m-278), with sum less than 1 for m>=2.
The code verifies that this error preserves the sign and that
the total normalized magnitude is below D for m=4 and m=6.
"""
from fractions import Fraction
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
from runpy import run_path

PIN = 'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c'
RADICAND = (1,356,49286,356,1)
D = 2**52


def coefficients(k):
    f = [1]
    for j in range(1,k+1):
        a = (RADICAND[j] if j < len(RADICAND) else 0)
        v,r = divmod(a-sum(f[i]*f[j-i] for i in range(1,j)),2)
        assert r == 0
        f.append(v)
    return f


def error_certificate(m):
    assert m >= 2 and m%2 == 0
    f = coefficients(m+1)
    a = [1]+[0]*(m+1)
    for _ in range(m):
        a = [sum(a[i]*abs(f[j-i]) for i in range(j+1)) for j in range(m+2)]
    main = abs(f[m+1])
    err = Fraction(a[m+1]-main,D)+Fraction(a[m-1],D**2)+1
    assert err < main and main+err < D
    return f,a,err


def mul(a,b,mod):
    x,z = a
    y,w = b
    out = x*y+250*z*w,x*w+z*y
    return tuple(v%mod for v in out) if mod else out


def pell(gamma,n,mod=None):
    if n < 0:
        n,gamma = -n,(gamma[0],-gamma[1])
    a = (1,0)
    while n:
        if n&1:
            a = mul(a,gamma,mod)
        gamma,n = mul(gamma,gamma,mod),n//2
    return a


def trace_grid(gamma,n,ds,mod=None):
    m = len(ds)
    f = coefficients(m)
    c = [(1,0)]+[(0,0)]*m
    for d in ds:
        u = pell(gamma,-2*d,mod)
        powers = [(1,0)]
        for _ in range(m):
            powers.append(mul(powers[-1],u,mod))
        tmp = [(0,0)]*(m+1)
        for j in range(m+1):
            vals = [mul(c[j-i],powers[i],mod) for i in range(j+1)]
            tmp[j] = tuple(sum(f[i]*vals[i][port] for i in range(j+1))
                           for port in range(2))
        c = tmp
    assert all(b == 0 if mod is None else b%mod == 0 for a,b in c)
    total = c[m][0]+sum(c[i][0]*2*pell(gamma,2*n*(m-i),mod)[0]
                        for i in range(m))
    return total%mod if mod else total


def unfolded_check(src,n,ds):
    m = len(ds)
    gamma,W = src['GAMMA'],src['W']
    assert sorted(ds) == sorted(-d for d in ds)
    assert ds.count(max(ds)) == 1 and n > (m+1)*max(ds)
    H = trace_grid(gamma,n,ds)
    target = 10000**m*prod(W(pell(gamma,n+d)[1]) for d in ds)
    main = coefficients(m+1)[m+1]
    if main < 0:
        assert (H-1)**2 < target < H**2
    else:
        assert H**2 < target < (H+1)**2
    print('unfrozen exact integer bracket',n,ds,'side of grid',main)


def frozen_ladder(src):
    p,q = 1621,1153
    anchor,L = 43494,811*p
    S,E = src['S'],src['E']
    assert S%2 == 0
    assert src['pell'](S*L,p*p) == (1,0) and src['read'](anchor,p,2) == 1224*p
    assert q%4 == 1 and src['prime'](q)
    fixtures = (
        (4,6,(567,965,546,171),q-1),
        (4,9,(171,1096,1135,885),1),
        (6,15,(901,202,959,1102,805,1070),1),
    )
    for m,start,expected,chi in fixtures:
        t = anchor+start*L
        n = E+S*t+(m-1)*S*L//2
        ds = [(2*j-m+1)*S*L//2 for j in range(m)]
        assert sum(ds) == 0 and n > (m+1)*max(ds)
        points = [t+L*j for j in range(m)]
        assert all(n+d == E+S*T for d,T in zip(ds,points))
        vals = tuple(src['read'](T,q,1)*pow(p,-1,q)%q for T in points)
        assert vals == expected and pow(prod(vals),(q-1)//2,q) == chi
        H = trace_grid(src['GAMMA'],n,ds,q)
        print('frozen ladder',points,'cofactor residues mod 1153',vals,
              'square character',chi,'integer grid mod 1153',H)


def main():
    path = Path(__file__).with_name('h91_first_joint_odd_veto.py')
    assert sha256(path.read_bytes()).hexdigest() == PIN
    src = run_path(str(path),run_name='h91_frozen')
    src['frozen_controls']()
    x,z = src['GAMMA']
    assert x*x-250*z*z == 1 and 15**2 < 250 and x+15*z > 2**26
    # f is holomorphic on the closed Cauchy disk and has modulus <2.
    assert sum(Fraction(RADICAND[j],512**j) for j in range(1,5)) < 1
    for m in (4,6):
        f,a,err = error_certificate(m)
        assert (f[m+1],a[m-1],a[m+1]) == (
            (-28950204800,47623544,1753613626744) if m == 4 else
            (308101602212800,9724663646808,414078638182373208)
        )
        assert err < (2 if m == 4 else 93)
        print('certificate',m,'f[m+1]',f[m+1],'normalized error bound',err)
    unfolded_check(src,11,(-2,-1,1,2))
    unfolded_check(src,22,(-3,-2,-1,1,2,3))

    gamma,W = src['GAMMA'],src['W']
    repeated = (-2,-2,2,2)
    literal = prod(W(pell(gamma,11+d)[1]) for d in repeated)
    assert isqrt(literal)**2 == literal
    print('repeated extreme control: exact square')
    frozen_ladder(src)


if __name__ == '__main__':
    main()
