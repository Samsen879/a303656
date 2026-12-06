#!/usr/bin/env python3
from math import gcd, isqrt
from math import prod
import json
from pathlib import Path

source = json.loads(Path(__file__).with_name('SOURCE.json').read_text())
constants = source['constants']
E,S,t0,T0 = (int(constants[k]) for k in ('E','S','t0','T0'))
A,B = E+S*t0,S*T0
C = prod(constants['C_factors'])
Q = constants['Q_factor']*C*C
gamma = tuple(constants['gamma'])
radicand = constants['pell_radicand']
G = gcd(B,2*A)


def pell(n, modulus):
    def mul(a, b):
        x,z = a
        y,w = b
        return (x*y+radicand*z*w)%modulus, (x*w+z*y)%modulus

    result, base = (1,0), gamma
    while n:
        if n & 1:
            result = mul(result, base)
        n >>= 1
        if n:
            base = mul(base, base)
    return result


def read(n, modulus):
    z = pell(n, modulus)[1]
    return (100*z**4+36*z*z+5)%modulus


def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))


def primitive_prime(q):
    # Z[T]/(T^2 + 356*T + 49284).
    def mul(a, b):
        x,y = a
        z,w = b
        return x*z-49284*y*w, x*w+y*z-356*y*w

    def dickson(n):
        a,b = (2,0),(0,1)
        for bit in bin(n)[2:]:
            x,y = mul(a,a)
            z,w = mul(a,b)
            r,s = mul(b,b)
            a,b = ((x-2,y),(z,w-1)) if bit=='0' else ((z,w-1),(r-2,s))
        return a

    a,b = dickson((q+1)//2)
    c,d = dickson((q-1)//2)
    x,y = mul((a-c,b-d),(-358,-1))
    assert x%50000==y%50000==0
    return x//50000, y//50000


def saturate(modulus, seed):
    a = gcd(modulus, seed)
    while (b := gcd(modulus,a*a)) != a:
        a = b
    return a


def order_cap(D, m, c):
    # The order of the step divides D. The order of the c-anchor word divides m.
    ambient = D*B
    excess = B//gcd(B,c*A)
    restricted = saturate(ambient,excess)
    return ambient//restricted*gcd(restricted,m*c*A)


def batch(M, K):
    raw = gcd(M,pell(2*K,M)[1])
    retained = saturate(M,raw)
    T = saturate(K,retained)
    modulus = retained**2*T
    r = B*pell(2*K,modulus)[1]%modulus
    J = gcd(retained,r//gcd(retained*T,r))
    return raw, retained, T, modulus, J


def main():
    assert 39480499**2-250*2496966**2==1
    assert G==600836544 and B.bit_length()==949
    for p, depth, unit in ((10079,2,6247),(1439,2,1006),(90227,2,79139),(1621,1,1224)):
        m = p**(depth+1)
        assert pell(B,m)==(1,0) and read(A,m)==p**depth*unit
    assert pell(B,88)==(1,0) and pell(A,88)[1]==0
    assert C%11==3 and read(A,88)*pow(Q,-1,88)%88==9

    q,p,r = constants['q'],51599,464381
    assert q==25799
    assert all(map(prime,(q,p,r)))
    assert B%q!=0 and gcd(A,B)==G
    assert gcd(p*r,2*3*5*11*23*B*Q)==1
    assert p%4==3 and r%4==1
    assert pow(11,(p-1)//2,p)==p-1
    sqrt = pow(250,(p+1)//4,p)
    assert sqrt*sqrt%p==250
    assert pell(2*B,p)!=(1,0) and pell(2*B*q,p)==(1,0)
    y = []
    for u,unit in ((2806,22690),(17090,4220)):
        x,z = pell(2*(A+B*u),p)
        y.append((x+sqrt*z)%p)
        assert read(A+B*u,p*p)==p*unit
    assert y==[48429,5518] and y[0]*y[1]%p==1 and pow(y[0],q,p)==1
    assert pell(2*B*q,p*p)==(1,1923662319)

    a,b = primitive_prime(q)
    assert (a.bit_length(), b.bit_length(), gcd(a,b))==(100541,100532,1)
    M = abs(a*a-356*a*b+49284*b*b)
    K = order_cap(q,1,2)
    assert K==order_cap(q,q,1)==q*G
    assert M.bit_length()==201081 and K==15500981998656
    raw,retained,T,modulus,J = batch(M,K)
    assert raw==retained==p*r==23961595219
    assert T==1 and modulus==574158045439203657961 and modulus.bit_length()==69 and J==1
    print('primitive bits, retained modulus bits, and normalized result:',M.bit_length(),modulus.bit_length(),J)

    p = 66587
    assert prime(p) and p-1==2*13**2*197 and prime(197)
    assert p%4==3 and pow(11,(p-1)//2,p)==p-1
    assert B%13==0 and B%169!=0 and A%13==4
    assert B%25==0 and B%125!=0 and A%5==2
    assert order_cap(25,5,2)==5*G
    assert order_cap(13,1,2)==G and saturate(13*B,13)==169
    sqrt = 22073
    assert sqrt*sqrt%p==250

    def scalar(n):
        x,z = pell(n,p)
        return (x+sqrt*z)%p

    L = 13**2*197
    assert scalar(2*L)==1 and all(scalar(2*(L//q))!=1 for q in (13,197))
    assert scalar(2*B)==14343 and scalar(2*B*13)==1
    y,z = 34528,1753
    trace = (y+z)%p
    assert y*z%p==1 and (trace*trace+356*trace+49284)%p==0
    assert pow(y,L,p)==1 and all(pow(y,L//q,p)!=1 for q in (13,197))
    assert [pow(y,13,p),pow(z,13,p)]==[21364,7446]
    # x = gamma**2. The product-coset read is x**(26*A).
    x = scalar(2)
    assert scalar(2*A*13)==pow(x,13*A,p)==59868
    assert pell(4*A*13,p)==(31904,33381)
    assert scalar(4*A*13)==pow(x,26*A,p)==65562
    assert pell(8*A*13,p)==(32667,56479)
    assert scalar(8*A*13)==pow(x,52*A,p)==51820
    assert read(E+S*1725,p*p)==p*7562
    print('verified native reciprocal reach and original anchor countercontrol')


if __name__ == '__main__':
    main()
