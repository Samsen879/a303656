"""Here: python3 -I -B -S code/dualshare.py | cmp - code/receipts/dualshare.txt"""
from itertools import product
from fractions import Fraction as F
from random import Random
Z=F(0);O=F(1)
def take(u,s):
    return u*s*s/2 if u*s<=1 else s-O/(2*u)

def pieces(x):
    a,u,G,w,r=x
    return (Z,r,min(O,O/u),O)
def loss(x,s):
    a,u,G,w,r=x
    assert Z<=s<=O
    return max(Z,a*take(u,s)-w)
def phi(x,l):
    a,u,G,w,r=x
    s=O if l*G>=a*min(O,u) else max(r,l*G/(a*u))
    return loss(x,s)+l*G*(1-s)

def grid(knots,f,sign):
    # Exact extremum from endpoint and midpoint interpolation on smooth pieces.
    t=sorted(set(knots))
    best=max(sign*f(k) for k in t)
    for a,b in zip(t,t[1:]):
        c=(a+b)/2
        p=sign*f(a);q=sign*f(b);m=sign*f(c)
        h=(p+q)/2-m;v=(q-p)/2
        assert h/4-v/2+m==sign*f((a+c)/2)
        if h<0 and abs(v)<-2*h:
            s=-v/(2*h)
            assert sign*f(c+s*(b-a)/2)==h*s*s+v*s+m
            best=max(best,h*s*s+v*s+m)
    return best*sign

def primal(x,y,H):
    G=x[2];K=y[2]
    R=max(Z,G+K-H)
    lo=max(Z,(R-K)/G);hi=min(O,R/G)
    # Exhaust all breakpoints in the actual feasible line, no dual parameters.
    w=[*pieces(x),*((R-s*K)/G for s in pieces(y))]
    pts=[lo,hi]+[v for v in w if lo<v<hi]
    return grid(pts,lambda s:loss(x,s)+loss(y,(R-G*s)/K),-1)
def dual(x,y,H):
    pts=[Z]
    for a,u,G,w,r in (x,y):
        pts.extend([a*min(O,u*r)/G,a*min(O,u)/G,a/G])
    def value(l):
        return phi(x,l)+phi(y,l)-l*H
    v=grid(pts,value,1)
    assert Z<=v<=loss(x,O)+loss(y,O)
    assert (v==0)==(x[2]*(1-x[-1])+y[2]*(1-y[-1])<=H)
    return v
def run():
    rng=Random(946423)
    poles=(Z,F(1,4),F(1,2),F(3,4),O)
    def one(w):
        r=rng.choice(poles[1:]) if w else Z
        u=rng.choice([F(1,4),F(2,3),O,F(4,3),F(2),F(8)])
        G=rng.choice([F(1,2),O,F(3,2),F(3)])
        a=w/take(u,r) if w else F(rng.randrange(1,9),4)
        return a,u,G,w,r
    trials=n=zero=drop=0
    for _ in range(128):
        l,r=rng.choices(poles,k=2)
        X=[one(l),one(l)];Y=[one(r),one(r)]
        H=F(rng.randrange(19),4)
        worst=Z;unpaid=Z
        for x,y in product(X,Y):
            a=primal(x,y,H);v=dual(x,y,H)
            assert a==v
            worst=max(worst,v)
            unpaid=max(unpaid,loss(x,O)+loss(y,O))
            trials+=1
        need=sum(max(x[2]*(1-x[-1]) for x in items) for items in (X,Y))
        assert (worst==0)==(need<=H)
        zero+=int(worst==0);drop+=int(worst<unpaid);n+=1
    print('two type groups,primal vs dual,zero,strict',n,trials,zero,drop)
    x=(O,F(2),O,F(1,16),F(1,4));y=(O,O,O,F(1,8),F(1,2))
    for h in (Z,F(1,4),F(3,4),O,F(5,4),F(3,2)):
        z=primal(x,y,h);assert z==dual(x,y,h)
        print('capacity',h,'optimal value',z)
    assert F('.09400256')+F('.000192225784')+F('.000275')+F('.000000003321')==F('.094469789105')
    print('PASS')
if __name__=='__main__':run()
