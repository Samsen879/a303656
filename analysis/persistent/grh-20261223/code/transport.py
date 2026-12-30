"""Replay from this directory: python3 -I -B -S code/transport.py | cmp - code/receipts/transport.txt"""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter, deque
from random import Random
from math import gcd, lcm, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import params,fk

def positions(a):
    return [(i,j) for i in range(len(a)) for j in range(len(a[i]))]

def linesamp(L):
    t=sorted(set(L))
    if not t:
        yield F()
        return
    yield t[0]-1
    for x,y in zip(t,t[1:]): yield (x+y)/2
    yield t[-1]+1

def cells(W,U,V):
    # sample each chamber: z W_i - y U_i - V_j
    scores=[(w,-u,-v) for w,u in zip(W,U) for v in V]
    breaks=set()
    lines=set()
    for (a,b,c),(x,y,z) in combinations(scores,2):
        if a!=x:lines.add((F(y-b,a-x),F(z-c,a-x)))
        elif b!=y:breaks.add(F(z-c,b-y))
    for (a,b),(x,y) in combinations(lines,2):
        if a!=x:breaks.add(F(y-b,a-x))
    ny=len(V)
    seen=set()
    for y in linesamp(breaks):
        for z in linesamp([a*y+b for a,b in lines]):
            order=tuple(divmod(a,ny) for _,a in sorted(
              (-(z*b+y*c+h),i) for i,(b,c,h) in enumerate(scores)))
            if order not in seen:
                seen.add(order)
                yield order

def optimal_path(R,V,C,order):
    # R real and dummy row capacities, V column masses, C arc capacities.
    a,b=len(R),len(V)
    N=sum(V)
    X=[0]*a
    T=[0]*b
    M=[[0]*b for _ in R]
    def path(i,j):
        if X[i]==R[i] or T[j]==V[j]:return
        queue=deque([i])
        prev={i:None}
        while queue:
            k=queue.popleft()
            if k<0:
                if ~k==j:
                    out=[]
                    while k!=i:
                        u=prev[k]
                        out.append((u,~k,1) if k<0 else (k,~u,-1))
                        k=u
                    return out
                for u in range(a):
                    if M[u][~k] and u not in prev:
                        prev[u]=k
                        queue.append(u)
            else:
                for u in range(b):
                    if M[k][u]<C[k][u] and ~u not in prev:
                        prev[~u]=k
                        queue.append(~u)
    yield (tuple(X),tuple(T))
    for i,j in order:
        assert X[i]<=R[i] and T[j]<=V[j]
        used=False
        while (p:=path(i,j)):
            t=min(R[i]-X[i],V[j]-T[j],
                  min(C[u][v]-M[u][v] if z>0 else M[u][v] for u,v,z in p))
            assert t>0
            X[i]+=t;T[j]+=t
            for u,v,z in p:M[u][v]+=t*z
            used=True
        if used:yield (tuple(X),tuple(T))
    assert tuple(T)==tuple(V)

def mix(a,b,j):
    return tuple(x+j*(y-x) for x,y in zip(a,b))

def candidates(R,V,C,W,U,H,d,orders=None):
    req=d*sum(V)
    if orders is None:orders=cells(W,U,H)
    for order in orders:
        old=0
        for x,t in optimal_path(R,V,C,order):
            a=sum(t)
            if old<req<a:
                u=(req-old)/(a-old)
                yield mix(ox,x,u),mix(ot,t,u)
            if a>=req:yield x,t
            old=a;ox=x;ot=t

def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),F())

def value(x,t,V,W,U,H,d,which):
    n=sum(V);a=sum(t)
    assert n>=a==sum(x)>=d*n
    k=1/(4*d*(1-d))
    z=dot(x,W)/n
    this=k*z*(z if which==0 else F(5*a,n))
    return this-dot(x,U)/n+(dot(H,V)/n-d*dot(t,H)/a)/(1-d)

def brute(R,V,C,d):
    # Integer flows on a common denominator, including some nonvertices.
    a,b=len(R),len(V)
    n=sum(V)
    m=(d*n).denominator
    r=[i*m for i in R]
    v=[j*m for j in V]
    def rec(k):
        if k==a*b:
            if sum(v)<=n*m*(1-d):
                yield (tuple(i-F(j,m) for i,j in zip(R,r)),
                       tuple(i-F(j,m) for i,j in zip(V,v)))
            return
        i,j=divmod(k,b)
        for h in range(1+min(m*C[i][j],r[i],v[j])):
            r[i]-=h;v[j]-=h
            yield from rec(k+1)
            r[i]+=h;v[j]+=h
    return set(rec(0))

def verify_orders():
    rd=Random(6100)
    cnt=Counter()
    for k in range(264):
        a=2+k%2;b=2+(k//2)%2
        n=(4,6,8)[k//4%3]
        d=(F(1,4) if n!=6 else F(1,2))
        if k%26==0:
            a=b=2;d=F(1,3);n=4
        v=[1]*b
        for _ in range(n-b):v[rd.randrange(b)]+=1
        r=[n]+[rd.randrange(1,n+1) for _ in range(a-1)]
        c=[v]+[[rd.randrange(x+1) for x in v] for _ in range(a-1)]
        w=[0]+[rd.randrange(-2,5) if k%3==1 else rd.randrange(5) for _ in range(a-1)]
        u=[0]+[rd.randrange(-4,7) for _ in range(a-1)]
        h=[rd.randrange(6) for _ in range(b)]
        full=brute(r,v,c,d)
        orders=list(cells(w,u,h))
        test=set(candidates(r,v,c,w,u,h,d,orders))
        assert test<=full
        cnt['orders']+=len(orders);cnt['flows']+=len(full);cnt['paths']+=len(test)
        for which in range(1+(min(w)>=0)):
            def val(t):return value(*t,v,w,u,h,d,which)
            assert max(map(val,full))==max(map(val,test)), (r,v,c,w,u,h,k,which)
            cnt['branch'+str(which)]+=1
    print('paths',sorted(cnt.items()),flush=True)

def mixture():
    # An elementary free-path move, plus a forced row. All masses in [0,1].
    rd=Random(6104)
    cnt=Counter()
    for k in range(4200):
        N=120
        d=F(1,4) if k%3==0 else F(1,2)
        l,h=sorted(rd.sample(range(int(N*d),N+1),2))
        if h-l<2:continue
        mid=rd.randrange(l+1,h)
        zero=rd.randrange(0,l)
        u=rd.randrange(0,l-zero+1)
        r=rd.randrange(0,l-zero-u+1)
        ax=rd.randrange(0,l-zero+1)
        V=[F(z,N) for z in (N-zero-l+zero+ax, l-zero-ax,zero)]
        # Test the moments of one augmenting path with row index k%2 (0 is dummy).
        f=F(mid-l,h-l)
        def state(a,change=False):
            da=a-l
            y=u+da*(k%2) if not change else u
            x=(F(y,N),F(r,N),F(zero,N))
            t=(F(ax+da,N),F(l-zero-ax,N),F(zero,N))
            A=F(a,N)
            p=tuple((v-d*m/A)/(1-d) for m,v in zip(t,V))
            assert sum(x)<=A==sum(t) and min(p)>=0 and sum(p)==1
            return x,p,A
        orig,P,A=state(mid)
        g=f*F(h,mid)
        pts=[(1-g,*state(l)),(f,*state(h)),(g-f,*state(h,True))]
        def E(op):return sum((b*op(x,p,a) for b,x,p,a in pts),F())
        assert E(lambda x,p,a:a)>A
        for i in range(3):
            assert E(lambda x,p,a:x[i])==orig[i]
            assert E(lambda x,p,a:p[i])==P[i]
            assert E(lambda x,p,a:a*x[i])>=A*orig[i]
            for j in range(3):
                inc=E(lambda x,p,a:x[i]*x[j])-orig[i]*orig[j]
                assert inc==((k%2)*f*(1-f)*F(h-l,N)**2 if i==j==0 else 0)
        cnt['adjusted' if k%2 else 'dummy']+=1
        if any((1-f)*state(l)[1][j]+f*state(h)[1][j]!=P[j] for j in range(3)):
            cnt['need_gamma']+=1
    print('moments',sorted(cnt.items()),flush=True)

def raycap(p,Q,q,H,G,b1,b2):
    r1=H//gcd(H,b1)
    r2=G//gcd(G,b2)
    R=lcm(r1,r2)
    if R==1:return R,F(1)
    K=params(p)[5]//Q
    same=pow(9,b1*K,p)==pow(25,b2*K,p)
    z=1 if r1*r2==R or same else (1+isqrt(4*R-3))//2
    return R,min(F(1),F(z,R-R//q))

def checks():
    import csv
    ps=[p for p in fk.inert_primes(7,4096) if p>=7]
    big=[]
    for name in ['toptilt.rows','mask43']:
        with open('code/receipts/'+name+'.csv') as fh:
            for row in csv.reader(fh):
                p,q,a,b=map(int,row)
                Q=lcm(a,b)
                while Q%q==0: Q//=q
                if lcm(a,b)//Q<=31:
                    big.append(p)
                    if len(big)==48 and name=='toptilt.rows':break
    ps.extend(big)
    cnt=Counter()
    for p in ps:
        _,q,h,g,n,D,_,_,r=params(p)
        Q=D//r
        if Q>51:continue
        H=gcd(Q,h);G=gcd(Q,g)
        assert fk.is_prime(p) and fk.is_inert(p)
        cnt['p']+=1;cnt['p_big']+=p>10**7;cnt['p_A']+=p>2**41
        units=[k for k in range(Q) if k%q]
        pts=set()
        for b1,b2 in product(range(Q),repeat=2):
            if (b1,b2) in pts: continue
            ray={(b1*k%Q,b2*k%Q) for k in units}
            pts.update(ray)
            R,cap=raycap(p,Q,q,H,G,b1,b2)
            act={k%R for k in units}
            assert len(act)==R-R//q
            ideals={(a%H,b%G) for a,b in ray}
            assert len(ideals)==len(act)
            cnt['orbits']+=1
            cnt['strict']+=cap<1
            cnt['higher']+=R>q
            for c in range(4):
                Z=Counter()
                for a,b in ray:
                    def ix(t,s):
                        j=(p+c+t*t)%r
                        return j+r*((pow(2*r,-1,Q)*(s-t-2*j))%Q)
                    i=ix(c//2,a);j=ix(c%2,b)
                    z=(pow(3,2*i+c//2,p)+pow(5,2*j+c%2,p))%p
                    if z:Z[z]+=1
                cnt['nonzero']+=len(Z)
                cnt['hits']+=sum(Z.values())
                assert max(Z.values(),default=0)<=len(ray)*cap
        assert len(pts)==Q*Q
    print('rays',sorted(cnt.items()),flush=True)

def example():
    import selector as sc
    import sharedzero as sz
    p=16406251
    future=[14033251,21656251,25259851,75779551,1624218751,26312343751]
    _,q,h,g,n,D,_,_,r=params(p)
    assert (q,D//r,gcd(h,q),gcd(g,q))==(7,7,1,7)
    assert fk.is_inert(p) and fk.is_prime(p)
    for t in future:
        assert fk.is_inert(t) and fk.is_prime(t) and sc.active(t,2)
        _,l,_,_,_,D,_,_,m=params(t)
        assert l==11 and D//m==11 and m%7==0 and m%49
    V=[(0,0),(0,1)]+[(1,j) for j in range(7)]
    nxt=[set().union(*(sz.kernel(t,11) for t in future if v in sz.kernel(t,7))) for v in V]
    assert sorted(len(z) for z in nxt)[:8]==[0,0]+[11]*6
    assert all(b!=0 for (a,b),z in zip(V,nxt) if not z)
    # After the 3,5 origin, q=11 is the final step.
    H=[F(4,3)*F(len(z),121)**2 for z in nxt]
    Vmass=[1]+[6]*8
    cap=[int(m*raycap(p,7,7,1,7,*v)[1]) for v,m in zip(V,Vmass)]
    assert sum(cap[i] for i,v in enumerate(nxt) if not v)==2
    d=F(1,4);W=[0,F(1,3)];U=[0,0];R=[49,7]
    result=[]
    for C in [Vmass,cap]:
        pts=set(candidates(R,Vmass,[Vmass,C],W,U,H,d))
        val,x,t=max((value(x,t,Vmass,W,U,H,d,0),x,t) for x,t in pts)
        result.append(val)
        print('q7-11',len(pts),'price',val,'row',F(x[1],49),'total',F(sum(t),49))
    sep=F(4,3)*F(1,21)**2+(dot(H,Vmass)-F(1,4)*H[1])/(49*(1-d))
    assert H[1]==F(4,363) and sep==result[0]>result[1]
    print('future',*[len(z) for z in nxt],'caps',*cap)
    print('saved',result[0]-result[1],'relative floor x1e9',int(10**9*(1-result[1]/result[0])))

    import zeromask
    from functools import lru_cache
    @lru_cache(None)
    def step(flag,mask):
        selected=[t for i,t in enumerate(future) if mask>>i&1]
        A=[set().union(*(sz.kernel(t,11) for t in selected if v in sz.kernel(t,7))) for v in V]
        h=[F(4,3)*F(len(z),121)**2 for z in A]
        C=cap if flag else Vmass
        if not selected:return F(4,3)*F(1,21)**2
        return max(value(x,t,Vmass,W,U,h,d,0) for x,t in
                   candidates(R,Vmass,[Vmass,C],W,U,h,d))
    def earlier(price,sigs,mask):
        dist=Counter()
        for v,n in sigs.items():dist[price(v&mask)]+=n
        N=sum(dist.values())
        rem=F(N,4);s=F()
        for h,n in sorted(dist.items()):
            u=min(rem,n);rem-=u;s+=(n-u)*h
        assert rem==0
        return s*4/(3*N)
    s3,s5=(zeromask.signatures(future,b) for b in [3,5])
    def root(k):
        return earlier(lambda v:earlier(lambda x:step(k,x),s5,v),s3,63)
    a=root(0);b=root(1)
    assert a>b>0
    print('before q3 masks',len(s3),len(s5),'states',step.cache_info().currsize)
    print('root',a,b,'saving',a-b)
    print('root floors',*[int(t*10**40) for t in (a,b,a-b)])

if __name__=='__main__':
    verify_orders()
    mixture()
    checks()
    example()
