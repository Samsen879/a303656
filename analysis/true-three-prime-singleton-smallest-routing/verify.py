from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, lcm, prod

X, J, Z = 2**24, 432*49, 2**18
cases = (
    (211, 271, 223, (3,7), (13,9), 30294652, False),
    (223, 331, 307, (9,9), (3,7), 18637996, True),
)

def prime(x):
    return x>1 and all(x%d for d in range(2,isqrt(x)+1))

def band(x):
    return prime(x) and x%12==7 and x**25>=X**8 and x**20<=X**7

def sign(x):
    return (x>0)-(x<0)

def replay(q,r,p0,cd,ef,N,near):
    s,t = [3**c+5**d for c,d in (cd,ef)]
    h, B, D = (t-s)//4, N%J, J//4
    assert (X**249 <= (q*q*r)**250) == near
    assert band(q) and band(r) and q<r and gcd(q*r,J*h)==1
    assert (t-s)%16==0 and N%216==4 and (B-s)%16==4
    assert all((N-u)%7 or (N-u)%49==0 for u in (s,t))
    ps = [p for p in range(q+1,r) if band(p) and gcd(p,J*h)==1
          and X<2*p*q*r and p*q*r<=2*X]
    good = [a for a in range(11,Z//q+1,4) if prime(a) and h%a]

    @lru_cache(None)
    def V(y,d):
        if y<1:
            return F(0)
        values = {1:F(1)}
        for a in good:
            if d%a:
                for b,w in tuple(values.items()):
                    if a*b<=y:
                        values[a*b] = w*F(2,a-2)
        return sum(values.values())

    @lru_cache(None)
    def W(p,z):
        assert z<p*q*r
        divs = (p,q,r,p*q,p*r,q*r)
        lam = {d:prod(F(-a,a-2) for a in (p,q,r) if d%a==0)
               *V(z//d,d) for d in divs}
        for d in (1,q,r):
            y,j,alt = z//(p*d),0,F(0)
            while y:
                alt += (-F(2,p-2))**j*V(y,d)
                y //= p
                j += 1
            assert alt==V(z//(p*d),p*d)
        # 省略公共正分母 V_h(z)^2
        return sum(lam[a]*lam[b] for a in divs for b in divs
                   if lcm(a,b)==p*q*r)

    def count(L,U,s,t):
        cell = range(B+J*((L-B)//J+1),U+1,J)
        hits,raw,weighted = [],F(0),F(0)
        for p in ps:
            v0 = ((B-s)//4)*pow(r*p,-1,D)%D
            y = F((((t-s)//4)*pow(r*p,-1,q)-v0)*pow(D,-1,q)%q,q)
            a,b = [(F(x-s,4*r*p)-v0)/(D*q) for x in (L,U)]
            part = [(p,n) for n in cell if (n-s)%(p*r)==(n-t)%q==0]
            assert (b-y)//1-(a-y)//1==len(part)
            err = len(part)-F(len(cell),p*q*r)
            raw += err
            weighted += W(p,Z)*err
            hits += part
        return hits,sign(raw),sign(weighted)

    direct, reverse = count(X,2*X,s,t),count(X,2*X,t,s)
    assert direct[0]==[(p0,N)] and reverse[0]==[]
    assert count(X,N,s,t)[0]==[(p0,N)] and count(N,2*X,s,t)[0]==[]
    assert q<p0<2*q and gcd(p0%q,D)>1
    edge = min(p0*q,p0*r,q*r)
    assert W(p0,edge-1)==0 and W(p0,edge)<0 and W(p0,Z)<0
    assert p0*p0<Z and V(Z//p0,p0)<V(Z//p0,1)
    print(near,q,r,B,ps,direct,reverse)
    print("cutoff",edge,sign(W(p0,edge-1)),sign(W(p0,edge)),
          "residue",p0%q,gcd(p0%q,D))

for case in cases:
    replay(*case)

