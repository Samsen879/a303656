from itertools import product
from math import gcd, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
m = R + M*14809874775616
beta = 39480499,2496966

def prime(q):
    return q>1 and all(q%d for d in range(2,isqrt(q)+1))

def power(a,n,q):
    def mul(U,V):
        y,w = U
        Y,W = V
        return (y*Y+250*w*W)%q,(y*W+w*Y)%q
    r = (1,0)
    while n:
        if n&1:
            r = mul(r,a)
        a = mul(a,a)
        n //= 2
    return r

def value(C,q):
    y,w = power(beta,m,q)
    u = 2*y*w*pow(3,-1,q)%q
    return (1+C*u*u)%q

def states(C,q):
    zz = -9*pow(C,-1,q)%q
    hh = (1+250*zz)%q
    if pow(zz,(q-1)//2,q)!=1 or (hh and pow(hh,(q-1)//2,q)!=1):
        return set()
    sq = {}
    for a in range(q):
        sq.setdefault(a*a%q,[]).append(a)
    n = q-1 if pow(10,(q-1)//2,q)==1 else q+1
    e = n//gcd(n,m)
    out = set()
    for z in sq[zz]:
        for H in sq[hh]:
            for y in sq.get((H+1)*pow(2,-1,q)%q,[]):
                if y:
                    P = y,z*pow(2*y,-1,q)%q
                    if power(P,e,q)==(1,0):
                        out.add(P)
    return out

def ray_lift(D,H,N,g,r):
    Q = N//(g*g)
    e = 1 if D==21 else 2
    def xy(a,b):
        return (a,b) if e==1 else (2*a+b,b)
    def dot(u,v):
        a,b = xy(*u)
        c,d = xy(*v)
        return a*c+D*b*d
    rho = (1+r)*pow(2,-1,Q)%Q if e==2 else r%Q
    u,v = (Q,0),(-rho,1)
    while True:
        if dot(v,v)<dot(u,u):
            u,v = v,u
        A,B = dot(u,u),dot(u,v)
        if 2*abs(B)<=A:
            break
        t = (2*B+A)//(2*A)
        v = tuple(x-t*y for x,y in zip(v,u))
    if A!=Q*e*e:
        assert A>Q*e*e
        return None
    x,y = xy(*u)
    for sign in (1,-1):
        a,b = sign*g*x,sign*g*y
        if (a-H*e)%(2*D*e)==b%(2*e)==0:
            S,J = (H-a//e)//(2*D),b//(2*e)
            assert S>0 and (H-2*D*S)**2+4*D*J*J==N
            assert gcd(H-2*D*S,2*J)==g
            return S,J

def decide(D,H,N,rows=(),inventory=None,odd=None,budget=4096):
    if H is None or N is None:
        return "UNKNOWN","literal modular data only"
    assert budget>=0 and D in (21,555) and H>0
    assert 0<N<H*H and gcd(N,2*D)==1
    if odd is not None:
        p,e = odd
        assert p>2 and e>0 and e%2
        assert N%p**e==0 and N%p**(e+1)!=0
        if p<=2**28:
            assert prime(p) and pow(-D%p,(p-1)//2,p)==p-1
            return "NO",odd
    I = None
    if inventory is not None:
        assert len({p for p,e in inventory})==len(inventory)
        assert all(p>1 and e>0 for p,e in inventory)
        if all(p<=2**28 for p,e in inventory):
            assert prod(p**e for p,e in inventory)==N
            assert all(prime(p) for p,e in inventory)
            I = {p:(e,pow(-D%p,(p-1)//2,p)==1) for p,e in inventory}
            for p,(e,split) in I.items():
                if not split and e%2:
                    return "NO",(p,e)
            total = prod(e//2+1 for e,split in I.values() if split)
    covered = set()
    for g,pairs in rows:
        assert g>0 and N%(g*g)==0
        Q = N//(g*g)
        z = 1
        for b,r in pairs:
            assert b>1 and gcd(b,z)==1 and (r*r+D)%b==0
            z *= b
        assert z==Q
        coeff = [(Q//b)*pow(Q//b,-1,b)*r for b,r in pairs]
        for signs in product((1,-1),repeat=len(pairs)):
            if budget==0:
                return "UNKNOWN","orientation budget"
            budget -= 1
            r = sum(a*b for a,b in zip(coeff,signs))%Q
            ans = ray_lift(D,H,N,g,r)
            if ans is not None:
                return "CONIC",ans
        if I is not None:
            wanted,z = set(),Q
            for p in I:
                a = 1
                while z%p==0:
                    z //= p
                    a *= p
                if a>1:
                    wanted.add(a)
            assert z==1
            if wanted=={b for b,r in pairs}:
                covered.add(g)
    if I is not None and len(covered)==total:
        return "NO","complete square and orientation coverage"
    return "UNKNOWN","square or orientation coverage incomplete"

if __name__=="__main__":
    assert beta[0]**2-250*beta[1]**2==1
    assert power(beta,R,15540)==(1,9324)
    assert power(beta,M,15540)==(1,0)
    assert 9324%(4*3*7*37)==0
    for C,D,g,x,n,v,count,nxt in (
        (30,555,79,829,1261,49,(7,8),{1:(4349,1669),3:(4363,1004)}),
        (150,21,10374487,37,25,9574514,(21,15),{1:(4133,3488),3:(4283,1070)})):
        assert prime(g) and pow(-D%g,(g-1)//2,g)==g-1
        assert value(C,g**3)==g*g*v and 0<v<g
        assert (pow(g,-1,2*D),pow(g*g,-1,4*D))==(x,n)
        tested,after = {1:0,3:0},{}
        for q in range(7,5001,2):
            if q==g or not prime(q) or (q>4096 and q%4 in after):
                continue
            P = states(C,q)
            if not P:
                continue
            z = value(C,q)
            assert (power(beta,m,q) in P)==(z==0)
            assert z!=0
            if q<=4096:
                tested[q%4] += 1
            else:
                after[q%4] = q,z
        assert tuple(tested.values())==count and after==nxt
        print(C,"candidate counts",count,"next",after,decide(D,None,None)[0])
    p = 4259
    q = p*p
    assert p%4==3 and prime(p) and power(beta,M,q)==(1,0)
    y,w = power(beta,R,q)
    Z = 2*y*w%q
    assert (2*(500*Z**4+180*Z*Z)+73)%q==p*4017
    print("PASS: corrected rays and e=73")
