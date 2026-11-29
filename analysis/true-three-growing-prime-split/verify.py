from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, lcm, prod

X, J, B = 2**24, 432*49, 7780
q, r = 331, 307
s, t = 3**3+5, 3**11+5**9
Z, N = 2**18, 24372148

def prime(k):
    return k > 1 and all(k%d for d in range(2,isqrt(k)+1))

def band(k):
    return k%12==7 and k**25>=X**8 and k**20<=X**7 and prime(k)

ps = [p for p in range(2,min(q,r)) if band(p) and (s-t)%p
      and X<2*p*q*r and p*q*r<=2*X]
assert band(q) and band(r) and q!=r and gcd((t-s)//4,q*r)==1
assert N%J==B and N%216==4 and (N-s)%16==(N-t)%16==4
assert all((N-u)%7 or (N-u)%49==0 for u in (s,t))

def sign(v):
    return (v>0)-(v<0)

def count(s,t,L,U):
    D = J//4
    cell = range(B+J*((L-B)//J+1),U+1,J)
    out, main = [], F(0)
    for p in ps:
        v0 = ((B-s)//4)*pow(r*p,-1,D)%D
        y = F((((t-s)//4)*pow(r*p,-1,q)-v0)*pow(D,-1,q)%q,q)
        a,b = [(F(x-s,4*r*p)-v0)/(D*q) for x in (L,U)]
        hits = [(p,n) for n in cell if (n-s)%(r*p)==(n-t)%q==0]
        assert (b-y)//1-(a-y)//1 == len(hits)
        out += hits
        main += F(len(cell),p*q*r)
    return out,sign(len(out)-main)

print(ps)
for L,U in ((X,2*X),(X,N),(N,2*X)):
    print(count(s,t,L,U),count(t,s,L,U))

p = 223
h = (t-s)//4
good = [u for u in range(11,Z//p+1,4) if prime(u) and h%u]

@lru_cache(None)
def V(y,d):
    if y<1:
        return F(0)
    weights = {1:F(1)}
    for u in good:
        if d%u:
            for a,w in tuple(weights.items()):
                if a*u<=y:
                    weights[a*u] = w*F(2,u-2)
    return sum(weights.values())

for z in (p*r-1,p*r,p*q,q*r,Z):
    divs = (p,q,r,p*q,p*r,q*r)
    w = {d:prod(F(-u,u-2) for u in (p,q,r) if d%u==0)
         *V(z//d,d) for d in divs}
    raw = sum(w[d]*w[e] for d in divs for e in divs if lcm(d,e)==p*q*r)
    a,b,c,u,v,w0 = (w[p],w[q],w[r],w[q*r],w[p*r],w[p*q])
    assert raw==2*(a*u+b*v+c*w0+u*v+v*w0+w0*u)
    changed = []
    for d in (1,q,r):
        y, j, alt = z//(p*d), 0, F(0)
        while y:
            alt += (-F(2,p-2))**j * V(y,d)
            y //= p
            j += 1
        exact, drop = V(z//(p*d),p*d),V(z//(p*d),d)
        assert alt==exact and exact<=drop<=(1+F(2,p-2))*exact
        changed.append(drop>exact)
    print(z,sign(raw),changed)

