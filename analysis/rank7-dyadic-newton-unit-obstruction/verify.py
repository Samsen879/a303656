from math import gcd, isqrt
from hashlib import sha256

A, T = 3**540-3**113+7986363, 5**10
n = T**27-T**20+A
C, rem = divmod(n,441*39929)
assert rem == 0 and C.bit_length() == 832 and gcd(C,2*T) == 1
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
assert gcd(n,27*T**26-20*T**19) == 1
assert isqrt(C)**2 != C

pairs = [
    (513794427461381121160503,2254133759375617868422420),
    (415673317221754770599937,344817060648462204637184),
    (341791668507496042738176,345351896873519466942977),
    (344837813227848512876544,340097290477443750924289),
    (354780520462156850017793,340611076886660519826944),
]

def digits(k):
    return [k//8**i%8 for i in range(27)]

def mul(a,b,m):
    c = [0]*53
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            c[j+k] += x*y
    for k in range(52,26,-1):
        v = c[k]%m
        c[k-7] += v
        c[k-27] -= A*v
    return [z%m for z in c[:27]]

def ev(a,m):
    v = 0
    for x in reversed(a):
        v = (v*T+x)%m
    return v

for a,b in pairs:
    X,Y = digits(a),digits(b)
    assert [(x+y)%8 for x,y in zip(mul(X,X,8),mul(Y,Y,8))] \
        == [T%8,7]+[0]*25
    x,y = ev(X,n),ev(Y,n)
    assert gcd(n,x*x+y*y) == 1

assert 65%8 == 161%8 == 1 and 65 == 1**2+8**2
assert 161%49 == 14
assert (17%8,16%8) == (1,0) and gcd(65,17**2+16**2) == 5
assert (17*pow(16,-1,5))**2%5 == 4
assert 4361 == 35**2+56**2 == 7**2*89
print("five literal seeds are units; C nonsquare")
print("same dyadic class: 65 positive, 161 negative; shifted seed extracts 5")
