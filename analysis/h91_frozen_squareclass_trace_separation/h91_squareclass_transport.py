#!/usr/bin/env python3
"""A trace-grid obstruction to fixed-stock Gaussian norm transport.

Write Y=gamma**(2*n), V=gamma**(2*h) and L(y)=y+178+1/y.
Then G=10000**2*W_n*W_(n+h)=(a*a+s)*(b*b+s), where
a=L(Y), b=L(V*Y), s=17600. The integer H=a*b+(s/2)*Tr(V)
is strictly above sqrt(G). If u=b/a, then 1 < u < V and the
intermediate bound B=a*b+(s/2)*(u+1/u) has
B*B-G=(s*s/4)*(u-1/u)**2.
Also V*a-b=178*(V-1)+(V-1/V)/Y, hence 0 < V-u < 179*V/Y.
The difference H-B is bounded by (s/2)*(V-u), since 1/u>1/V.
The difference B-sqrt(G) is bounded using B+sqrt(G)>=2*a*b and
a*b>=V*Y**2. These give
  0 < H-sqrt(G) < 1575200*V/Y+38720000*V/Y**2 < 2**26*V/Y.
For n>h>=1 we have Y/V>2**52. No rational square ratio is possible.
On n=E+S*t, taking h=S*d applies whenever 1<=d<=t. A fixed square
class therefore recurs only at indices separated by a factor >2.
A fixed finite stock of Gaussian factors and their products represents
only finitely many square classes after arbitrary rational scaling.
All operations below on literal frozen indices are modular.
"""
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

PIN = 'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c'


def exact_pell(gamma,n):
    def mul(a,b):
        x,z = a
        y,w = b
        return x*y+250*z*w,x*w+z*y
    value = (1,0)
    while n:
        if n&1:
            value = mul(value,gamma)
        n //= 2
        gamma = mul(gamma,gamma)
    return value


def seed_control(src):
    # Genuine gamma^8 norm seed. This small n is outside the frozen orbit.
    gamma = src['GAMMA']
    W = src['W']
    seed = W(exact_pell(gamma,8)[1])
    root = pow(2,(seed-1)//4,seed)
    assert root and (root*root+1)%seed == 0
    a,b = seed,root
    while b*b > seed:
        a,b = b,a%b
    c = isqrt(seed-b*b)
    assert b*b+c*c == seed and gcd(b,c) == 1

    other = W(exact_pell(gamma,9)[1])
    A = 2*exact_pell(gamma,16)[0]+178
    B = 2*exact_pell(gamma,18)[0]+178
    trace = 2*exact_pell(gamma,2)[0]
    H = A*B+8800*trace
    target = 10**8*seed*other
    assert (A*A+17600)*(B*B+17600) == target
    assert (H-1)**2 < target < H*H
    print('unfrozen control: gamma^8 is a genuine norm; square transport to gamma^9 fails')


def retained_ladder(src):
    p,q = 1621,1153  # Previously certified split primes.
    a,L = 43494,811*p
    assert p == 39**2+10**2 and q%4 == 1 and src['prime'](q)
    assert src['pell'](src['S']*L,p*p) == (1,0)
    assert src['read'](a,p,2) == 1224*p
    expected = (
        (1358125,2672756,719,1073,q-1),
        (2672756,3987387,1073,19,1),
    )
    for t1,t2,w1,w2,character in expected:
        assert t2-t1 == L and t1%L == t2%L == a and L <= t1
        n,h = src['E']+src['S']*t1,src['S']*L
        assert n > h
        assert (src['read'](t1,q,1),src['read'](t2,q,1)) == (w1,w2)
        A = (2*src['pell'](2*n,q)[0]+178)%q
        B = (2*src['pell'](2*(n+h),q)[0]+178)%q
        trace = 2*src['pell'](2*h,q)[0]%q
        assert ((A*A+17600)%q,(B*B+17600)%q) == (10000*w1%q,10000*w2%q)
        cofactors = tuple(w*pow(p,-1,q)%q for w in (w1,w2))
        assert pow(cofactors[0]*cofactors[1],(q-1)//2,q) == character
        print('frozen ladder pair',t1,t2,'cofactors mod 1153',cofactors,
              'square character',character,'trace-grid integer mod 1153',(A*B+8800*trace)%q)


def main():
    path = Path(__file__).with_name('h91_first_joint_odd_veto.py')
    assert sha256(path.read_bytes()).hexdigest() == PIN
    src = run_path(str(path),run_name='h91_frozen_integral_data')
    src['frozen_controls']()
    x,z = src['GAMMA']
    assert x*x-250*z*z == 1 and 15**2 < 250 and x+15*z > 2**26
    assert 0 < src['E'] < src['S']
    assert 8800*179 == 1575200 and 17600**2//8 == 38720000
    assert 1575200+38720000 < 2**26
    seed_control(src)
    retained_ladder(src)


if __name__ == '__main__':
    main()
