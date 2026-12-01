from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

def orbit(a, q):
    x, seq, seen = 1, [], {}
    while x not in seen:
        seen[x] = len(seq)
        seq.append(x)
        x = a*x % q
    return seq[:seen[x]], seq[seen[x]:]

def profile(parts):
    q = prod(parts)
    local = [Counter((x*x+y*y) % b for x in range(b)
                     for y in range(b)) for b in parts]
    pre3, A = orbit(3,q)
    pre5, B = orbit(5,q)
    labels = Counter((a+b) % q for a in A for b in B)
    nu = [prod(v[r % b] for b,v in zip(parts,local)) for r in range(q)]
    den = q*len(A)*len(B)
    H = [sum(c*nu[(r-h) % q] for h,c in labels.items())
         for r in range(q)]
    assert sum(H) == q*den
    return (len(pre3),len(A),len(pre5),len(B)), nu, H, den

cycles,nu,H,den = profile((8,27,7,11))
assert cycles == (3,30,0,90)
assert F(min(H),den) == F(267,550)
assert F(max(H),den) == F(356,231)
assert F(max(nu),16632) == F(256,77)
assert F(256,77)*(21*F(10,9)+45*F(5,3)) < 327

_,_,H,den = profile((13,))
assert F(sum((h-den)**2 for h in H),13*den**2) == F(5,1352)

def primes(b):
    return [p for p in range(7,b+1)
            if all(p % d for d in range(2,isqrt(p)+1))]

assert prod(primes(100)) > 2**80
assert prod(primes(700)).bit_length() == 957

C0 = F(2,3)*2**98
S = F(193,100)*F(25,36)*94
phi = S*(F(25,3)/C0+F(1475,216)/C0**2)
low = 3*81*(2**78+6480)*(F(100,81)+F(25,9))/C0**2
assert low < phi/100000

beta = F(271772074279126736580-759407019371064967,
         10**24-291803558458345998)
t = F(8,225)*F(23,4)*beta/F(123,10)
G, f = F(225,10**6), 1+F(1,10**18)
assert G*t*t < F(1,700**2*699**3)
assert (2*f*F(99,100)*10**18/t)**2*phi*G > 460000000**2
assert 2*f*F(981,200)*10**18/(C0*t) < F(1,10**4)
