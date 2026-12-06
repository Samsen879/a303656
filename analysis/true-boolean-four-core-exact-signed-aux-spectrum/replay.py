from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod

X,Z,T,J,Q = 2**180,2**108,2**192,432,2147483647
P = (11,19,23,31)
k = prod(P)
g = {p:F(2,p-2) for p in P}
assert all(Q%d for d in range(2,isqrt(Q)+1))

def prove_prime(p):
    assert (p-1)%Q==0 and Q*Q>p
    assert pow(2,p-1,p)==1
    assert gcd(pow(2,(p-1)//Q,p)-1,p)==1
    # 每个素因子模下 2 的阶均被 Q 整除，故该素因子大于 sqrt(p)。

def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)

def local(z):
    return z%7!=0 or z%49==0 and z%343!=0

def replay(A,B,b,exponents,ps,n0,H):
    c,d,e,f = exponents
    s,t = A**c+B**d,A**e+B**f
    K = prod(ps)
    assert 0<s<t<X and gcd(t-s,K*k)==1
    assert Z**5==X**3 and T**15==X**16
    assert prod(ps[1:])<=T<K and K*ps[0]>Z*Z
    assert all(p%4==3 and p**5>X for p in ps)
    assert (b-s)%16==(b-t)%16==4 and s%3==t%3==2
    for p in ps:
        prove_prime(p)

    pairs = [prod(v) for v in combinations(P,2)]
    triples = [prod(v) for v in combinations(P,3)]
    result = []
    for q in ps[1:]:
        a = ps[0]*q
        y,z = sorted((Z//a,Z//(K//a)))
        assert max(pairs)<=y<min(triples) and max(triples)<=z<k
        assert y//11<min(pairs) and z//11<min(triples)
        C = 0
        for states in product((1,2,3),repeat=4):
            u = prod(p for p,x in zip(P,states) if x&1)
            v = prod(p for p,x in zip(P,states) if x&2)
            if u<=y and v<=z:
                C += prod(g[p]-1 for p,x in zip(P,states) if x==3)
        assert C==F(-5050,10353)
        result.append(C)

    roots = []
    for read in product((s,t),repeat=4):
        v,m = b,J
        for p,x in zip(ps,read):
            v = crt(v,m,x,p)
            m *= p
        for n in range(v+m*((X-v)//m+1),2*X+1,m):
            if local(n-s) and local(n-t):
                roots.append(n)
    assert roots==[n0]

    hits = [p for p in P if (n0-s)*(n0-t)%p==0]
    eta = prod(-1 if p in hits else g[p] for p in P)
    w = (F(8,7)-F(H[n0%7],9))**-2
    print(A,B,b,n0%343,hits,result[0],sum(result)*eta*w)

replay(3,5,220,(23,35,43,59),
       (152467043969707,152552943315587,152784871549463,2660573324843123),
       2013900617953293462930832198443121392528344656648924252,
       [0,2,2,1,2,1,1])
replay(7,13,4,(17,26,45,18),
       (152467043969707,152656022530643,153575145531559,2660573324843123),
       2092928415132525034061068547310169177398849556308085396,
       [0,9,0,0,0,0,0])
