from hashlib import sha256
from math import prod
from runpy import run_path
from sys import argv

p = run_path(argv[1])
E,S,BASE,pell,jac = (p[k] for k in ("E","S","BASE","pell","jac"))
Q,spec,stream = (p[k] for k in ("qset","spec","stream"))
M = prod(Q)
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert sha256(b"".join(stream)).hexdigest() == (
    "5354ec4694f1758659221c4685c13aec201fc864f53310be42b870a5b527d563")
assert E%128 == S%128 == 64 and M == 94829

def rep(r, label):
    m = 1<<(r+1)
    t = (pow(S//64,-1,m)*(2**r-E//64))%m
    for q,c in zip(Q,label):
        assert E%q == S%q == 0
        b = (c-E//q)*pow(S//q,-1,q)%q
        t += m*((b-t)*pow(m,-1,q)%q)
        m *= q
    return t

def axis(q,c):
    return tuple(c if u==q else 0 for u in Q)

def sign_at(row,i,q,r,c):
    u = c*pow(64<<i,-1,q)%q
    if u%2 != (r==i):
        u += q
    return row[min(u,2*q-u)]

cases = [
    (0,7,2,(1,1,1,-1,1,-1,1,1)),
    (1,7,1,(1,-1,-1,-1,1,1,1,1)),
    (2,7,1,(1,1,-1,-1,1,-1,-1,1)),
    (0,19,1,(1,-1,-1,1,1,-1,-1,1,1,-1,1,-1,-1,1,1,-1,1,-1,1,1))
]
mixed = []
zero = (0,)*4
for i,q,c,want in cases:
    m = q*(64<<i)
    x = pell(m)[0]
    a,b = 1,x
    for _ in range(q-1):
        a,b = b,2*x*b-a
    D,rem = divmod(b,x)
    assert rem == 0 and D%4 == 1 and D%5
    assert pell(2*q*m,D) == (D-1,0)
    a,b = 1,x%D
    row = []
    for j in range(q+1):
        row.append(jac(((a*a+44)**2+1100)%D,D))
        a,b = b,(2*x*b-a)%D
    assert tuple(row) == want
    c = min(c*(64<<i)%q,-c*(64<<i)%q)
    rect = []
    for r in (i,3):
        for label in (zero,axis(q,c)):
            t = rep(r,label)
            u,v = divmod(E+S*t,m)
            assert v == 0
            j = u%(2*q)
            X,Z = pell(j*m,D)
            zz = Z*Z%D
            s = jac((100*zz*zz+36*zz+5)%D,D)
            assert s == row[min(j,2*q-j)]
            rect.append((t,s))
    assert prod(s for _,s in rect) == -1
    mixed.append((i,q,c,row))
    print("mixed rectangle",i,q,c,rect)

def odd_column(label):
    out,j = 0,0
    for q,c in zip(Q,label):
        for _ in spec[q]:
            out |= ((int.from_bytes(stream[j],"little")>>c)&1)<<j
            j += 1
    return out

address = [(r,zero) for r in range(3)]
address += [(i,axis(q,c)) for i,q,c,_ in mixed]
axes = [zero]+[axis(q,c) for q in Q for c in range(1,q//2+1)]
address += [(3,a) for a in axes]
points,pivots = [],{}
for r,label in address:
    points.append(rep(r,label)%(8*M))
    # The triangle below the dyadic diagonal can be filled with zero.
    v = 8 | (odd_column(label)<<4)
    if r < 3:
        v |= 1<<r
    for j,(i,q,_,row) in enumerate(mixed):
        if r >= i:
            c = label[Q.index(q)]
            v |= (sign_at(row,i,q,r,c) != sign_at(row,i,q,3,c)) << (42+j)
    while v and v.bit_length() in pivots:
        v ^= pivots[v.bit_length()]
    if v:
        pivots[v.bit_length()] = v
assert len(pivots) == len(set(points)) == 46
digest = sha256(str(points).encode()).hexdigest()
assert digest == "a27a8a95cecb991dc33ddf78729dc57d2868efe5f68ed7de83cc52996b2fdc73"
print("rank",len(pivots),"SHA256",digest)
