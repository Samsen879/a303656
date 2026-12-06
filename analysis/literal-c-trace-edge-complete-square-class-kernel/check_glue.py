from math import gcd, isqrt, prod

C, z = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert z == 0 and C.bit_length() == 832
T = 39929*C
s = isqrt(T)
assert s*s < T
r, z = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
ps = (3, 37, 41, 1627, 67362697,
      114399845016951322909879911366867541743002035181)
rs = (1, 22, 14, 554, 57403127,
      62116241460059386400502626236697586857177715760)
assert z == 0 and r == prod(ps) and gcd(r, C) == 1

O, dets = [(1, 0)], [1]
for p, z in zip(ps, rs):
    assert 0 < z < p and (z*z-T) % p == 0
    O += [(D*p, R+D*((a-R)*pow(D, -1, p) % p))
          for D, R in O for a in (z, -z)]
    dets += [k*p for k in dets]
assert len(set(O)) == 729 and len(set(dets)) == 64

ids = [(644,20267),(651,20034),(659,18633),(660,1527),(663,13336),
       (667,5907),(676,20173),(683,20128),(684,3847),(685,8449),
       (691,18611),(692,1603),(695,564),(695,13318),(701,9595),
       (702,16780),(704,22784),(708,20009),(715,19836),(723,18843),
       (724,1615),(726,3919),(727,13476),(727,19215)]

def anchor(j, i):
    D, R = O[j]
    u, v, h0, h1, b0, b1 = -R, D, 0, 1, 1, 0
    for _ in range(i+1):
        w = (s+u)//v
        h, b = w*h1+h0, w*b1+b0
        u = w*v-u
        v, rem = divmod(T-u*u, v)
        assert rem == 0 and v > 0
        h0, h1, b0, b1 = h1, h, b1, b
    a = D*h+R*b
    m = (-1)**(i+1)*D*v
    assert a*a-T*b*b == m
    g = gcd(a, b)
    return a//g, b//g, m//(g*g)


from itertools import combinations
from math import gcd, isqrt, lcm, prod

ids = [(644,20267),(651,20034),(659,18633),(660,1527),(663,13336),
       (667,5907),(684,3847),(685,8449),(695,564),(701,9595),
       (702,16780),(704,22784),(726,3919),(727,19215)]
B = [anchor(*key) for key in ids]
M = [abs(m) for a,b,m in B]
R = [-a*pow(b,-1,abs(m)) % abs(m) for a,b,m in B]
assert len(set(B)) == 14
assert all((x*x-T) % m == 0 for x,m in zip(R,M))

K = {}
for i,j in combinations(range(14),2):
    g = gcd(M[i],M[j])
    K[i,j] = g//gcd(g,R[i]-R[j]), g//gcd(g,R[i]+R[j])

edges = [(i,j,e) for (i,j),v in K.items()
         for e,k in enumerate(v) if k == 1]
assert edges == [(3,9,1),(4,13,0),(5,12,1)]
assert gcd(M[0],M[13]) % 8 == 0 and (R[0]%8,R[13]%8) == (7,5)

levels = [(lcm(*(v[((mask>>i)^(mask>>j))&1] for (i,j),v in K.items())),
           mask) for mask in range(0,1<<14,2)]
k0, mask = min(levels)
assert (k0,mask) == (11940925841831587860,9142)
assert sum(k == k0 for k,_ in levels) == 1

def glue(rows,k):
    x,L = 0,1
    for i,e in rows:
        y = (-1)**e*k*R[i]
        g = gcd(L,M[i])
        assert (y-x)%g == 0
        q = M[i]//g
        if q > 1:
            x += L*((y-x)//g*pow(L//g,-1,q)%q)
        L *= q
    assert 0 <= x < L
    return x,L

packets = [([(i,0),(j,e)],1) for i,j,e in edges]
packets += [([(i,mask>>i&1) for i in range(14)],k0)]
samples = []
for rows,k in packets:
    x,L = glue(rows,k)
    F = x*x-T*k*k
    assert gcd(C,F) == 1
    norms = []
    for i,e in rows:
        a,b,m = B[i]
        if e:
            b = -b
        c,v = divmod(a*x+T*b*k,m)
        d,w = divmod(b*x+a*k,m)
        n = c*c-T*d*d
        assert v == w == 0 and a*d-b*c == k and m*n == F
        norms.append(n)
    if len(rows) == 2:
        assert gcd(*norms) == abs(F)//L
        if rows == [(4,0),(13,0)]:
            assert norms[0]*norms[1] < 0
            assert gcd(*norms).bit_length() == 1013
    samples.append(F)

def private(ns,i):
    n = abs(ns[i])
    g = gcd(n,prod(abs(v)%n for j,v in enumerate(ns) if i!=j)%n)
    return n//gcd(n,pow(g,n.bit_length(),n))

old = [m for a,b,m in B]
assert all(isqrt(u)**2 != u for u in (private(old,i) for i in range(14)))
assert all(isqrt(u)**2 != u
           for u in (private(old+samples,i) for i in range(14,18)))
print(k0, mask, len(edges), [abs(f).bit_length() for f in samples])
# 11940925841831587860 9142 3 [2029, 2027, 2035, 11662]
