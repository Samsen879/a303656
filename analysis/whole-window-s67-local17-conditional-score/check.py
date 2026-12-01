from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import ceil, gcd, isqrt, prod

ends = [0,396850262993,731004434554,870727470986,936480372935,10**12]
w = [F(b-a,10**12) for a,b in zip(ends,ends[1:])]
mods = [1,4,8,16,32]
theta = sum(wi*(F(1,m//2 if m>1 else 1) + F(5,24)/(m if m>1 else 4))
            for wi,m in zip(w,mods))
assert theta == F(502294012804831,768000000000000)

def local(P,u,v,a,b):
    T = P//17
    rows = [((pow(3,c,P)+pow(5,e,P))%P,
             pow(3,c,32)+pow(5,e,32),c%4)
            for c in range(a,16*T,T*2**u)
            for e in range(b,16*T,T*2**v)]
    def collision(m,tag):
        counts = Counter((x,y%m,z if tag else 0) for x,y,z in rows)
        return F(sum(n*n for n in counts.values()),len(rows)**2)
    return collision(1,False), *(sum(wi*collision(m,tag)
         for m,wi in zip(mods,w)) for tag in (False,True))

def maxima(P,u,v):
    T, N = P//17, 2**(8-u-v)
    D = G = F(0)
    for a in range(T*2**u):
        for b in range(T*2**v):
            C,J0,J1 = local(P,u,v,a,b)
            Y = J0+J1/4
            D,G = max(D,Y-theta*C), max(G,Y-theta/N)
    return D,G

def charge(u,v):
    A,_ = maxima(17,u,v)
    B,G = maxima(289,u,v)
    return A/17 + max(A/17,B)/289 + max(A/289,B/17,G)/(16*289)

tags = [(0,0),(1,1),(1,2),(1,4),(4,4)]
assert [ceil(714049643*charge(*z)) for z in tags] == [
    61928,1217461,1565933,3324634,26597071]
C,J0,J1 = local(17,0,0,0,0)
D = J0+F(5,24)*J1-theta*C
assert D/C == F(2349954946610833,185088000000000000)
assert D*F(17,288) == F(39949234092384161,905969664000000000000)
assert [local(289,0,0,a,b)[0] for a,b in [(0,0),(1,7)]] == [
    F(57,4096),F(11,2048)]

p,q = 43811017175060311549,3650918097921692629
data = {p:(2,[2,2,3,q]), q:(2,[2,2,3,83,3665580419600093]),
        3665580419600093:(2,[2,2,7,7,2713,6893454079]),
        6893454079:(3,[2,3,3,3,7,18236651]),
        18236651:(2,[2,5,5,29,12577]), 12577:(10,[2,2,2,2,2,3,131])}
@cache
def prime(n):
    if n<10000:
        return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    a,fs = data[n]
    return (prod(fs)==n-1 and all(prime(d) for d in fs)
            and pow(a,n-1,n)==1
            and all(gcd(pow(a,(n-1)//d,n)-1,n)==1 for d in set(fs)))
assert prime(p) and prime(q) and prime(5101)
assert p>19*2**61 and q>10**14 and gcd(3*q,170)==1
assert pow(3,3*q,p)==pow(5,q,p)==1
assert pow(3,q,p)!=1 and pow(3,3,p)!=1 and pow(5,1,p)!=1
for a,k in [(3,1275),(5,425)]:
    assert pow(a,8,17)!=1 and pow(a,16,289)!=1
    assert pow(a,k,5101)==1
    assert all(pow(a,k//d,5101)!=1 for d in (3,5,17) if k%d==0)
