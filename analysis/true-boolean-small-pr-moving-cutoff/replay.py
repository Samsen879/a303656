from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

X, Z, J, M = 2**50, 2**30, 432, 343
p, r = 5807, 5827
a = p*r
assert Z**5 == X**3 and p**4 > X and X < a*a <= 2*X

def prime(p):
    return p >= 2 and (p == 2 or p%2 and
                       all(p%d for d in range(3,isqrt(p)+1,2)))
def crt(x,m,b,d):
    return x+m*((b-x)*pow(m,-1,d)%d)
def local(z):
    return z%7 != 0 or z%49 == 0 and z%343 != 0

def replay(s,t,B,q,hist):
    h, Q = (t-s)//4, q*a
    assert q**20 >= X**9 and 2*Q < X and 2*q*r <= X and q*p > Z
    assert (B-s)%16 == (B-t)%16 == 4 and s%3 == t%3 == 2
    assert all(l%4 == 3 and h%l and prime(l) for l in (p,r,q))
    y1,y2 = Z//q,Z//a
    assert max(y1,y2) < p

    tab = {1:(F(1),1,F(1),frozenset())}
    for l in range(11,max(y1,y2)+1,4):
        if h%l and prime(l):
            for d,(g,mu,A,S) in list(tab.items()):
                if d*l <= max(y1,y2):
                    tab[d*l] = g*F(2,l-2),-mu,A*F(l,l-2),S|{l}
    def V(y):
        return sum(g for d,(g,*_) in tab.items() if d<=y)

    Cq, Ca = F(q,q-2), F(p,p-2)*F(r,r-2)
    def lam_scaled(d,u):
        _,mu,A,_ = tab[u]
        face = -Cq if d==q else Ca
        return face*mu*A*sum(g for v,(g,*_) in tab.items()
                             if d*u*v<=Z and gcd(u,v)==1)

    W, factors = Counter(), {}
    for u in tab:
        for v in tab:
            if u<=y1 and v<=y2:
                c = u*v//gcd(u,v)
                factors[c] = tab[u][3]|tab[v][3]
                W[c] += 2*lam_scaled(q,u)*lam_scaled(a,v)

    def w(n):
        return (F(8,7)-F(hist[n%7],9))**-2
    P = 0
    for b in range(M):
        if local(b-s) and local(b-t):
            j = crt(B,J,b,M)
            P += w(b)*((2*X-j)//(J*M)-(X-j)//(J*M))

    def literal(ps):
        hits = []
        for read in product((s,t),repeat=len(ps)):
            j,step = B,J
            for l,b in zip(ps,read):
                j = crt(j,step,b,l)
                step *= l
            hits.extend(n for n in range(j+step*((X-j)//step+1),2*X+1,step)
                        if local(n-s) and local(n-t))
        return sorted(hits)

    roots = literal((p,r,q))
    keep,drop = [],[]
    hit = lost = ground = ground_lost = 0
    for c,wc in W.items():
        ns = literal((p,r,q,*sorted(factors[c])))
        G = P*F(2**(3+len(factors[c])),Q*c)
        hit += wc*sum(map(w,ns))
        ground += wc*G
        if Q*c<=2*X:
            lost += wc*sum(map(w,ns))
            ground_lost += wc*G
            drop.extend((n,c) for n in ns)
        else:
            keep.extend((n,c) for n in ns)

    def S(y,n):
        return sum(g*prod(1-F(l,2) for l in ps if (n-s)*(n-t)%l==0)
                   for d,(g,_,_,ps) in tab.items() if d<=y)
    assert hit == -2*Cq*Ca*sum(w(n)*S(y1,n)*S(y2,n) for n in roots)
    assert ground == -16*P*Cq*Ca*V(min(y1,y2))/Q
    assert {c for c in W if c*Q<=2*X} == {1,11}
    assert keep and any(c==11 for n,c in drop)
    E = hit-ground, lost-ground_lost, hit-ground-lost+ground_lost
    print(B,q,len(W),roots,[c for n,c in sorted(drop)],
          [c for n,c in sorted(keep)],[e*10**6//1 for e in E])

replay(152,2312,220,5955311,[0,2,2,1,2,1,1])
replay(368,19808,4,5935147,[0,2,2,1,2,1,1])
replay(8,16808,220,5936647,[0,9,0,0,0,0,0])
replay(176,16976,4,5933167,[0,9,0,0,0,0,0])
K = F(1,12)*(16+F(8,18))*F(7,20)**2*F(1,20)*F(3,11)**2
assert K == F(1813,2904000) < F(1,1600)
