from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

X,Z,T,J,M = 2**60,2**36,2**64,432,343

def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)

def local(z):
    return z%7!=0 or z%49==0 and z%343!=0

def replay(s,t,B,ps,H):
    K = prod(ps)
    assert Z**5==X**3 and T**15==X**16
    assert prod(ps[1:])<=T<K and K*ps[0]>Z*Z
    assert all(p%4==3 and p**5>X and (t-s)%p for p in ps)
    assert all(all(p%d for d in range(3,isqrt(p)+1,2)) for p in ps)
    matches = [(ps[0]*p,K//(ps[0]*p)) for p in ps[1:]]
    assert all(11<=Z//v<19 for pair in matches for v in pair)
    assert (t-s)%11

    A, V = prod(F(p,p-2) for p in ps), F(11,9)
    W = Counter()
    for d,e in matches:
        for u,v in product((1,11),repeat=2):
            assert d*u<=Z and e*v<=Z
            # 原硬权在这两个浅截止下给 alpha_1=V, alpha_11=-V。
            W[u*v//gcd(u,v)] += 2*A*V*V*(-1)**((u==11)+(v==11))

    def w(n):
        return (F(8,7)-F(H[n%7],9))**-2
    def hits(primes):
        ns = []
        for read in product((s,t),repeat=len(primes)):
            j,d = B,J
            for p,b in zip(primes,read):
                j = crt(j,d,b,p)
                d *= p
            ns.extend(n for n in range(j+d*((X-j)//d+1),2*X+1,d)
                      if local(n-s) and local(n-t))
        return sorted(ns)

    P = 0
    for b in range(M):
        if local(b-s) and local(b-t):
            j = crt(B,J,b,M)
            P += w(b)*((2*X-j)//(J*M)-(X-j)//(J*M))
    root,aux = hits(ps),hits((*ps,11))
    hit = W[1]*sum(map(w,root))+W[11]*sum(map(w,aux))
    ground = P*(16*W[1]/K+32*W[11]/(11*K))
    assert len(root)==1 and set(aux)<=set(root)
    assert hit==2*A*3*V*V*sum(w(n) for n in root if n not in aux)
    assert ground==32*P*A*3*V/K
    print(B,s,t,root[0],len(aux),
          *[v*10**6//1 for v in (hit,ground,hit-ground)])

replay(152,2312,220,(65539,65543,66071,66791),[0,2,2,1,2,1,1])
replay(152,2312,220,(65539,65551,66347,66923),[0,2,2,1,2,1,1])
replay(176,16976,4,(65539,65543,66179,66403),[0,9,0,0,0,0,0])
replay(176,16976,4,(65539,65543,66083,66791),[0,9,0,0,0,0,0])

upper = 0
for i in range(1400,1800):
    l,r = F(i,3000),F(i+1,3000)
    u = (r-F(2,5))/r
    log_upper = 2*(u+u**3/3+u**5/(5*(1-u*u)))
    upper += (F(3,5)-l)*log_upper/l/3000
upper *= F(250,9)
assert upper<F(21,100)
print(-(-upper*10**9//1))
