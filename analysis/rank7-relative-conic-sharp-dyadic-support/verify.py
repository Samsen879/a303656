from functools import reduce
from operator import and_
from math import isqrt
from hashlib import sha256

A, T = 3**540-3**113+7986363, 5**10
C, rem = divmod(T**27-T**20+A, 441*39929)
assert rem == 0 and C.bit_length() == 832 and A%2 == T%2 == 1
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
D = 27

def vec(k):
    return [(k>>i)&1 for i in range(D)]

def bits(a):
    return sum((x%2)<<i for i,x in enumerate(a))

def mul(a,b,m):
    c = [0]*(2*D-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    for j in range(2*D-2,D-1,-1):
        v = c[j]%m
        c[j-7] += v
        c[j-27] -= A*v
    return [x%m for x in c[:D]]

def sub(a,b,m):
    return [(x-y)%m for x,y in zip(a,b)]

def add(a,b,m):
    return [(x+y)%m for x,y in zip(a,b)]

# Rank, one solution, and a kernel basis over F2.
def solve(cols,t):
    piv,ker = {},[]
    for j,a in enumerate(cols):
        b = 1<<j
        while a and a.bit_length() in piv:
            c,d = piv[a.bit_length()]
            a,b = a^c,b^d
        if a:
            piv[a.bit_length()] = a,b
        else:
            ker.append(b)
    out = 0
    while t:
        if t.bit_length() not in piv:
            return len(piv),None,ker
        a,b = piv[t.bit_length()]
        t,out = t^a,out^b
    return len(piv),out,ker

basis = [vec(1<<j) for j in range(D)]
squares = [bits(mul(e,e,2)) for e in basis]
w = [T%8,7]+[0]*25
rank,k,ker = solve(squares,bits(w))
assert rank == 27 and not ker
assert k == sum(1<<j for j in (0,7,14,17,24))
q = vec(k)

r = sub(w,mul(q,q,4),4)
assert not any(x%2 for x in r)
rank,a,ker = solve(
    [s^bits(mul(q,e,2)) for s,e in zip(squares,basis)],
    bits([x//2 for x in r])
)
assert rank == 25 and a is not None and len(ker) == 2
masks = sorted(a^(ker[0] if j&1 else 0)^(ker[1] if j&2 else 0)
               for j in range(4))
assert masks == [108673009,112475864,125335408,129400409]
common = reduce(and_,masks)
assert [j for j in range(D) if common>>j&1] == [
    4,6,9,10,12,13,20,21,25,26
]

for a in masks:
    b = a^k
    assert a.bit_length() == b.bit_length() == 27
    assert min(a.bit_count(),b.bit_count()) >= 15
    assert a.bit_count()+b.bit_count() == 33
    X,Y = vec(a),vec(b)
    places = [(i,j) for i,z in enumerate((a,b))
              for j in range(D) if z>>j&1]
    r8 = sub(w,add(mul(X,X,8),mul(Y,Y,8),8),8)
    assert not any(z%4 for z in r8)
    cols = [bits(mul((X,Y)[i],basis[j],2)) for i,j in places]
    rank,v,_ = solve(
        [z^squares[j] for z,(_,j) in zip(cols,places)],
        bits([z//4 for z in r8])
    )
    assert rank == 27 and v is not None and solve(cols,0)[0] == 27
    for k0,(i,j) in enumerate(places):
        (X,Y)[i][j] += 2*(v>>k0&1)
    assert add(mul(X,X,8),mul(Y,Y,8),8) == w

terms = sum(sum(0<=k-j<=26 for j in range(27))
            for k in (25,32,39,46))
assert terms == 68 and A > 68*2**848
print("four masks; degree 26 each; support >=33, sharp over Z_2")
print("common-denominator numerator bound:", isqrt(A//68).bit_length(), "bits")
