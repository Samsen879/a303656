#!/usr/bin/env python3
"""Effective squareclass obstruction for arbitrary finite reflected support.

Reduce the offset multiset mod 2. Let m>0 be its reduced size, h its
largest absolute offset, Y=gamma**(2*n), and V=gamma**(2*h). The
polynomial P(x)=prod g(gamma**(-2*d)*x) is reciprocal of degree 4*m,
where g=1+356*x+49286*x*x+356*x**3+x**4. The factors are squarefree
with disjoint root sets: the roots of g lie in 1/50000<|z|<50000,
and distinct integer offsets scale moduli by at least gamma**2>2**52.
The two quadratic factors of g have constant term 1 and distinct
nonreal linear coefficients 178 +/- sqrt(-17600), neither equal to
2 or -2. Hence each has simple roots and they have no common root.

The coefficients c_j of sqrt(P) are integers. Indeed sqrt(g)=A+2*u
where A=1+178*x+x*x and A*u+u*u=4400*x*x determines an integral
formal series recursively. Reflection fixes the product coefficients
under quadratic conjugation. Put Q=c_m*x**m+sum_(j<m)c_j*(x**j+x**(2*m-j)).
P-Q*Q is nonzero, reciprocal, and vanishes through degree m. Hence
sqrt(P)-Q has its first nonzero coefficient d_k at m<k<=2*m.
H=Y**m*Q(1/Y) is an integer trace grid.

At B=512*V, Cauchy gives |c_j|<=2**m*B**j, and for j>m the
coefficients of sqrt(P)-Q satisfy |d_j|<=2**(m+1)*B**j.
The tail is less than |d_k|/2 after normalizing by Y**(m-k) if
Y>2*B and Y>=2**(m+3)*B**(k+1)/|d_k|. For a strict distance <1
from H it also suffices that Y**(k-m)>2*|d_k|. Using |d_k|>=1
and k<=2*m gives the uniform onset below.

For a sharper gap-dependent criterion, A_j=[x^j](sum |f_i|x^i)**m
where f=sqrt(g). The largest monomial in c_(m+1), f_(m+1)*V**(m+1),
is unique. The other monomials lose a factor gamma**(2*gap).
Subtract the reflected c_(m-1) and bound the two ordinary tails by
less than 1 as in the pinned reflected-product calculation. The
code checks the resulting normalized bound for an uneven 8-term
support at the sharper onset n>=9*h+2.

Rank consequence: if 0<a_1<...<a_r=h and n is above the uniform
onset for m=2*r, the r classes [W_(n-a_i)*W_(n+a_i)] are independent.
Every nonempty subset is itself a distinct reflected support with
no larger cardinality or width.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
from runpy import run_path

PINS = {
    'h91_first_joint_odd_veto.py':
        'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c',
    'h91_reflected_square_products.py':
        'a385eb9d41442e4ec9f9cc8b77c18e759bf94ea6144a454abf5a984bf8195c31',
}
D = 2**52
SUPPORT = (-7,-4,-3,-1,1,3,4,7)


def load(name):
    path = Path(__file__).with_name(name)
    assert sha256(path.read_bytes()).hexdigest() == PINS[name]
    return run_path(str(path),run_name=path.stem)


def parity_support(offsets):
    ds = tuple(sorted(d for d,k in Counter(offsets).items() if k%2))
    assert ds == tuple(-d for d in reversed(ds))
    return ds


def uniform_onset(ds):
    m = len(ds)
    assert m
    return (2*m+1)*max(ds)+(19*m+63)//52


def gap_bound(prev,m,h,gap,extra):
    assert m >= 2 and h >= 1 and gap >= 1 and extra >= 1
    f = prev['coefficients'](m+1)
    a = [1]+[0]*(m+1)
    for _ in range(m):
        a = [sum(a[i]*abs(f[j-i]) for i in range(j+1)) for j in range(m+2)]
    lead = f[m+1]
    err = Fraction(a[m+1]-abs(lead),D**gap)+Fraction(a[m-1],D**(2*h))+1
    assert err < abs(lead) and abs(lead)+err < D**extra
    return lead,err


def first_error(prev,gamma,ds):
    """Exact first discrepancy, for materializable offsets only."""
    m = len(ds)
    f = prev['coefficients'](2*m)
    c = [(1,0)]+[(0,0)]*(2*m)
    for d in ds:
        u = prev['pell'](gamma,-2*d)
        powers = [(1,0)]
        for _ in range(2*m):
            powers.append(prev['mul'](powers[-1],u,None))
        tmp = []
        for j in range(2*m+1):
            terms = [prev['mul'](c[j-i],powers[i],None) for i in range(j+1)]
            tmp.append(tuple(sum(f[i]*terms[i][s] for i in range(j+1))
                             for s in range(2)))
        c = tmp
    assert all(b == 0 for a,b in c)
    for k in range(m+1,2*m+1):
        delta = c[k][0]-c[2*m-k][0]
        if delta:
            return k,delta
    raise AssertionError('squarefree product cannot have zero discrepancy')


def exact_controls(src,prev):
    gamma,W = src['GAMMA'],src['W']
    raw = SUPPORT+(11,11)
    ds = parity_support(raw)
    assert ds == SUPPORT and uniform_onset(ds) == 123
    k,delta = first_error(prev,gamma,ds)
    assert k == 9 and delta > 0
    for n in (65,123):
        H = prev['trace_grid'](gamma,n,ds)
        product = prod(W(prev['pell'](gamma,n+d)[1]) for d in ds)
        assert H**2 < 10000**len(ds)*product < (H+1)**2
        print('exact Pell bracket outside the frozen orbit',n,k,'above integer grid')
        if n == 65:
            assert prod(W(prev['pell'](gamma,n+d)[1]) for d in raw) == (
                product*W(prev['pell'](gamma,n+11)[1])**2
            )
    repeated = (-7,-7,7,7,11,11)
    assert not parity_support(repeated)
    value = prod(W(prev['pell'](gamma,65+d)[1]) for d in repeated)
    assert isqrt(value)**2 == value


def native_controls(src,prev):
    p,q = 1621,1153
    a,L = 43494,811*p
    E,S = src['E'],src['S']
    assert src['pell'](S*L,p*p) == (1,0) and src['read'](a,p,2) == 1224*p
    assert src['pell'](E,5) == (1,3) and src['pell'](S,5) == (1,0)
    assert src['pell'](E,2)[1] == src['pell'](S,2)[1] == 0
    assert q%4 == 1 and src['prime'](q)

    raw = tuple(S*L*j for j in SUPPORT+(11,11))
    ds = parity_support(raw)
    h = max(ds)
    fixtures = (
        (63,82865247,(316,510,960,819,140,207,837,366),613,q-1),
        (119,156484583,(286,704,115,499,393,158,937,719),923,1),
    )
    for u,t,expected,extra,chi in fixtures:
        n = E+S*t
        assert t == a+L*u
        assert n >= 9*h+2 and ((n >= uniform_onset(ds)) == (u == 119))
        inv = pow(p,-1,q)
        residues = tuple(src['read'](t+L*j,q,1)*inv%q for j in SUPPORT)
        assert residues == expected
        assert src['read'](t+11*L,q,1)*inv%q == extra
        assert pow(prod(residues)*extra**2,(q-1)//2,q) == chi
        H = prev['trace_grid'](src['GAMMA'],n,ds,q)
        print('native reduced support',len(ds),'center t',t,
              'cofactor characters mod 1153',chi,'integer grid mod 1153',H)

    r = 4
    t = a+L*(4*r+1)*r
    ds = tuple(S*L*j for j in range(-r,r+1) if j)
    assert E+S*t >= uniform_onset(ds)
    print('native independent reflected pair classes',r,'center t',t,'step',L)


def main():
    src = load('h91_first_joint_odd_veto.py')
    prev = load('h91_reflected_square_products.py')
    src['frozen_controls']()
    x,z = src['GAMMA']
    assert x*x-250*z*z == 1 and 15**2 < 250 and x+15*z > 2**26
    assert 1+max(prev['RADICAND']) < 50000 and 50000**2 < D
    assert sum(Fraction(prev['RADICAND'][i],512**i) for i in range(1,5)) < 1
    lead,err = gap_bound(prev,8,7,3,2)
    assert lead == 32884108387335814400 and err < 2
    print('8-term gap certificate',lead,'error <2','uniform onset at h=7',123,
          'sharper onset',65)
    exact_controls(src,prev)
    native_controls(src,prev)


if __name__ == '__main__':
    main()
