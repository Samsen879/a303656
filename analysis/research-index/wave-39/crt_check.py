"""Actual-fiber counts via generalized CRT and two closed endpoints."""
from fractions import Fraction as F
from math import gcd,isqrt,lcm
from itertools import product
from collections import defaultdict
import json

def emit(tag,x):
    print(tag,json.dumps(x,default=str,sort_keys=True))

def crt(r,s):
    if r is None or s is None:
        return None
    a,u=r
    b,v=s
    g=gcd(u,v)
    if (a-b)%g:
        return None
    m=v//g
    t=0 if m==1 else ((b-a)//g)*pow(u//g,-1,m)%m
    return (a+u*t)%(u*m),u*m

def count(lo,hi,congruence):
    if congruence is None:
        return 0
    a,q=congruence
    return (hi-a)//q-(lo-1-a)//q

def effective(a,Q,h,d):
    s=gcd(d,Q)
    if (h-a)%s:
        return None
    u=d//s
    return ((h-a)//s*pow(Q//s,-1,u)%u,u) if u>1 else (0,1)

def inert_divisors(N):
    s=bytearray(b'\1')*(N+1)
    s[:2]=b'\0\0'
    for i in range(2,isqrt(N)+1):
        if s[i]:
            s[i*i::i]=b'\0'*((N-i*i)//i+1)
    out=[(1,1)]
    for p in range(3,N+1,4):
        if not s[p]:
            continue
        more=[]
        for d,k in out:
            a,sg=d*p,-k
            while a<=N:
                more.append((a,sg))
                a*=p
                sg=-sg
        out+=more
    return out

def ps(base,cap):
    v=1
    while v<=cap:
        yield v
        v*=base

def zones():
    X,Q=1024,48
    names={10:{0,2,8,10},14:{4,6,12,14}}
    shifts=[a+b for a,b in product(ps(3,X//2),ps(5,X//2)) if a+b<=X//2]
    assert shifts.count(28)==2
    divs=inert_divisors(2*X)
    B=[0]*(2*X+1)
    for d,s in divs:
        for h in range(d,2*X+1,d):
            B[h]+=s
    norms={a*a+b*b for a in range(isqrt(2*X)+1) for b in range(isqrt(2*X-a*a)+1)}
    assert all(B[n]==int(n in norms) for n in range(1,2*X+1))
    for r in (10,14):
        G=[h for h in shifts if h%16 in names[r]]
        result=[F(0)]*3
        direct=F(0)
        size=0
        killed=0
        for a in range(r,Q,24):
            lo=(X-a+Q-1)//Q
            hi=(2*X-a)//Q
            m=hi-lo+1
            size+=m
            active={}
            for h in set(G):
                active[h]=[]
                for d,s in divs:
                    eff=effective(a,Q,h,d)
                    w=count(lo,hi,eff)
                    if Q%d==0:
                        assert w in (0,m)
                        killed+=1
                    elif w:
                        active[h].append((d,s,eff,w))
            for h,k in product(G,repeat=2):
                if h==k:
                    continue
                A=[B[a+Q*j-h] for j in range(lo,hi+1)]
                K=[B[a+Q*j-k] for j in range(lo,hi+1)]
                direct+=sum(x*y for x,y in zip(A,K))-F(sum(A)*sum(K),m)
                for d,s,u,b in active[h]:
                    for e,t,v,c in active[k]:
                        q=s*t*(count(lo,hi,crt(u,v))-F(b*c,m))
                        result[0]+=q
                        if gcd(d,e)>=7:
                            result[1]+=q
                        if gcd(u[1],v[1])==1 and u[1]*v[1]<=100:
                            result[2]+=q
        assert result[0]==direct
        res=[x/size for x in result]
        expected={10:[F(-460,441),F(5,63),F(113,441)],14:[F(2,63),F(43,441),F(22,441)]}
        assert res==expected[r]
        emit('deleted zones',dict(slice=r,labels=len(G),targets=size,removals_verified=killed,
                                  full=res[0],large_gcd=res[1],short_coprime=res[2]))

def factors(n):
    f={}
    p=2
    while p*p<=n:
        while n%p==0:
            f[p]=f.get(p,0)+1
            n//=p
        p+=1
    if n>1:
        f[n]=f.get(n,0)+1
    return f

def mu(n):
    f=factors(n)
    return 0 if any(v>1 for v in f.values()) else (-1)**len(f)

def divisor_set(n):
    return [u for u in range(1,n+1) if n%u==0]

def ram(n,t):
    return sum(u*mu(n//u) for u in divisor_set(n) if t%u==0)

def refined(lo,hi,u,v,B):
    both=crt(u,v)
    residual=F(0)
    change=F(0)
    m=hi-lo+1
    C1=count(lo,hi,u)
    C2=count(lo,hi,v)
    for b in range(B):
        fiber=b,B
        n=count(lo,hi,fiber)
        if not n:
            continue
        x=count(lo,hi,crt(fiber,u))
        y=count(lo,hi,crt(fiber,v))
        joint=count(lo,hi,crt(fiber,both))
        residual+=joint-F(x*y,n)
        change+=F(x*y,n)
    coarse=count(lo,hi,both)-F(C1*C2,m)
    assert coarse-residual==change-F(C1*C2,m)
    return residual/m

def conductors():
    X,Q,a,d,e=2**17,48,10,63,441
    h=34
    for k in (6586,106):
        U=effective(a,Q,h,d)
        V=effective(a,Q,k,e)
        g=gcd(U[1],V[1])
        assert (U[1],V[1],g)==(21,147,21)
        diff=U[0]-V[0]
        rs={i:ram(i,diff) for i in divisor_set(g) if i>1}
        assert sum(rs.values())==g*int(diff%g==0)-1
        x,y=(X-a+Q-1)//Q,(2*X-a)//Q
        exact=[]
        rp=[]
        for B in (1,3,7,21):
            period=lcm(B,U[1],V[1])
            predicted=F(sum(v for k,v in rs.items() if B%k),U[1]*V[1])
            assert refined(0,period-1,U,V,B)==predicted
            rp.append(predicted)
            exact.append(refined(x,y,U,V,B))
        expected={
          6586:([F(20,3087),F(2,343),F(0)],[F(49419,7458361),F(114,19117),F(0)]),
          106:([F(-1,3087),F(-1,1029),F(0)],[F(-2470,7458361),F(-19,19117),F(0)])}
        assert ([rp[i] for i in (0,1,3)],[exact[i] for i in (0,1,3)])==expected[k]
        emit('conductors',dict(shifts=[h,k],coarse_fiber_count=y-x+1,periods=[21,147],common=g,
                               B=[1,3,7,21],ramanujan=rs,period_values=rp,actual_values=exact))
    # The coarse support {d,e} gets projected, even if one could be deleted at the new stage.
    assert effective(10,48,11,63) is None

def main():
    zones()
    conductors()

if __name__=='__main__':
    main()
