"""Euler readout at N and direct integer-Pell controls."""
from hashlib import sha256
from math import gcd, isqrt

C = (3**540+5**270+7986363-3**113-5**200)//(441*39929)
c = 2370
N = C-c*c
assert C*441*39929 == 3**540+5**270+7986363-3**113-5**200
assert sha256(str(C).encode()).hexdigest() == '1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2'
assert (C % 8, N % 8, gcd(C,N)) == (1,5,1)
assert pow(c,(N-1)//2,N)==N-1
assert pow(C,(N-1)//4,N)==N-1
# c=2*3*5*79. Use reciprocity to evaluate (c/C) by the small primes.
assert c==2*3*5*79 and C%4==1
small = [1 if pow(C%p,(p-1)//2,p)==1 else -1 for p in (3,5,79)]
assert all(C%p for p in (3,5,79)) and small[0]*small[1]*small[2]==1
print('literal quartic signs', -1, 1, 'small reciprocity factors', small)

def fundamental(D):
    # Compute the periodic part first, then evaluate the exact finite
    # fraction backwards. Its length decides the integer negative Pell.
    a = isqrt(D)
    m, d, part = 0, 1, a
    period = []
    while part != 2*a:
        m = d*part-m
        d = (D-m*m)//d
        part = (a+m)//d
        period.append(part)
    length = len(period)
    terms = [a]+(period*((length%2)+1))[:-1]
    x, y = 1, 0
    for part in reversed(terms):
        x, y = part*x+y, x
    assert x*x-D*y*y==1
    return x, y, length

for C0,N0,answer in [(33,29,(1,33)),(41,5,(41,1)),(145,109,(29,5))]:
    x,y,period=fundamental(C0*N0)
    blocks=gcd(x-1,C0),gcd(x+1,C0)
    assert blocks==answer and y%4==0
    assert x*x-C0*N0*y*y==1
    print(C0,N0,period,blocks)
assert fundamental(41*5)[2]%2==0
assert fundamental(17*53)[2]%2==1
assert fundamental(5*261)[2]%2==0 and fundamental(5*29)[2]%2==1
assert 14**2-205==-3**2
print('square-content and rational-norm boundary controls')
