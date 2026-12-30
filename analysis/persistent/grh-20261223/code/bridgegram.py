"""Here: python3 -I -B -S code/bridgegram.py | cmp - code/receipts/bridgegram.txt"""
from fractions import Fraction as F
from itertools import product,combinations
from math import isqrt,gcd,lcm,ceil
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from q31range import fk
from tilted import I


def upper_sqrt(a):
    # Round a rational square root upwards, exactly, on the 2^-48 grid.
    w=ceil(F(a)*2**96)
    return F(isqrt(w-1)+1,2**48) if w else F(0)


class Label:
    def __init__(self,p):
        self.p=p
        self.h=h=fk.order(9,p)
        self.g=g=fk.order(25,p)
        self.n=n=gcd(h,g)
        self.D=D=lcm(h,g)
        self.k=k=D//n
        self.C=(p-1)//(2*D)
        self.q=q=fk.top_prime(p)
        self.Q=Q=q**fk.factorize(D)[q]
        self.r=r=D//Q
        self.kap=F(4,3) if q<=31 else F(1)
        self.v=self.kap*I(r)/D
        self.leg=tuple(1 if pow(a,(p-1)//2,p)==1 else -1 for a in (3,5))
        self.gamma=F(1)
        if 16*k*k>D:
            l,u=0,1
            while u**3*D<41**3*k*k:
                l,u=u,2*u
            while u>l+1:
                w=(l+u)//2
                if w**3*D<41**3*k*k:
                    l=w
                else:
                    u=w
            self.gamma=min(F(D,max(h,g)),F(u,16))
        a,b,z=(p-1)//h,(p-1)//g,(p-1)//D
        f=a*b-a-b-z+2
        assert f>=0
        self.E=min(h,g,(p-2+(a+b+z-3)+isqrt(f*f*p))//(a*b))
        self.L=(self.v,self.v*min(self.gamma,F(self.E,n)))
        self.T=upper_sqrt(p)/n
        self.m=F(self.E,n)

    def active(self,c):
        a,b=self.leg
        return a**(c//2)*b**(c%2)==-1

    def relative(self,e):
        M=max(self.h//gcd(e,self.h),self.g//gcd(e,self.g))
        assert self.D%(e*M)==0
        return self.D//(e*M)

    @cache
    def direction(self,e):
        # A primitive point on the projection, used only for e<=64.
        assert self.D%e==0 and 1<e<=64
        a,b=pow(9,self.D//e,self.p),pow(25,self.D//e,self.p)
        for i in range(e):
            if pow(b,i,self.p)==a:
                return (1,i)
            if pow(a,i,self.p)==b:
                return (i,1)
        raise ArithmeticError('not prime power')


def table(l,r):
    p,t=l.p,r.p
    assert p==t or l.q==r.q
    e=gcd(l.r,r.r)
    u=gcd(e,l.h,r.h)
    v=gcd(e,l.g,r.g)
    w=gcd(u*(l.D//l.h),v*(l.D//l.g))
    z=gcd(u*(r.D//r.h),v*(r.D//r.g))
    assert e%w==e%z==0
    b=gcd(w,z)
    if p!=t:
        for s,j in fk.factorize(b).items():
            d=s
            for i in range(j):
                if d>64:
                    break
                a0,a1=l.direction(d)
                if pow(9,a0*(r.D//d),t)!=pow(25,a1*(r.D//d),t):
                    b//=s**(j-i)
                    break
                d*=s
    else:
        assert b==e
    scale=l.kap*I(lcm(l.r,r.r))/(l.D*r.D)
    U=e*min(l.gamma*r.gamma,l.relative(e)*r.gamma,r.relative(e)*l.gamma)
    def term(x):
        return F(x.D,x.n)+F(u*v*x.E,x.n*x.n)
    nn=min(l.m*r.m+(u*v-1)*l.T*r.T,upper_sqrt(term(l)*term(r)))
    return scale*U,tuple(scale*min(U,x) for x in (b,r.m+(w-1)*r.T,l.m+(z-1)*l.T,nn))


def production(q,R,count=12):
    # A reproducible, deliberately correlated subset. No density inference.
    lo=(1<<40)//(q*R)
    d=(lo+1)|1
    rows=[]
    while len(rows)<count and d<=lo+200000:
        if d==1 or max(fk.factorize(d))<q:
            p=2*q*R*d+1
            if fk.is_inert(p):
                a=Label(p)
                if a.q==q and a.C<=4095:
                    assert 2**41<p<2**64 and a.D>R
                    rows.append(a)
        d+=2
    return rows


def raw_matrices(rows):
    n=len(rows)
    H=[[None]*n for _ in range(n)]
    K=[[None]*n for _ in range(n)]
    for i,l in enumerate(rows):
        for j,r in enumerate(rows[:i+1]):
            u,v=table(l,r)
            c,a,b,d=v
            H[i][j]=H[j][i]=u
            K[i][j]=v
            K[j][i]=(c,b,a,d)
    return H,K


def typed(rows,K,c):
    T={}
    def entry(i,s,j,t):
        a,b=rows[i],rows[j]
        return min(K[i][j][2*s+t],a.L[s]/b.Q,b.L[t]/a.Q)
    for i,a in enumerate(rows):
        for j,b in enumerate(rows):
            for s,t in product(range(2),repeat=2):
                if (s==0 and not a.active(c)) or (t==0 and not b.active(c)) or (i==j and s!=t):
                    z=F(0)
                else:
                    d=a.D*b.D
                    w=entry(i,s,i,s)*entry(j,t,j,t)
                    z=min(entry(i,s,j,t),upper_sqrt(w*d*d)/d)
                T[i,s,j,t]=z
    return T


def network(w,J):
    # Power-of-two denominators are not assumed. Data are scaled to integers.
    n=len(w)
    src,sink=2*n,2*n+1
    N=2*n+2
    graph=[[0]*N for _ in range(N)]
    const=0
    for i,a in enumerate(w):
        k=2*i+(a<0)
        const+=abs(a)
        graph[src][k]+=abs(a)
        graph[k^1][sink]+=abs(a)
    for (i,j),a in J.items():
        for d in (0,1):
            u,v=2*i+d,2*j+(d^(a<0))
            graph[u][v]+=abs(a)
            graph[v][u]+=abs(a)
    R=[row[:] for row in graph]
    total=0
    while True:
        pred={src:-1}
        queue=[src]
        for u in queue:
            if sink in pred:
                break
            for v,t in enumerate(R[u]):
                if t and v not in pred:
                    pred[v]=u
                    queue.append(v)
        if sink not in pred:
            break
        edges=[]
        v=sink
        while v!=src:
            u=pred[v]
            edges.append((u,v))
            v=u
        flow=min(R[u][v] for u,v in edges)
        assert flow>0
        total+=flow
        for u,v in edges:
            R[u][v]-=flow
            R[v][u]+=flow
    # Independently check the flow, conservation, and cut.
    for i in range(N):
        assert min(R[i])>=0
        assert all(R[i][j]+R[j][i]==graph[i][j]+graph[j][i] for j in range(N))
        assert sum(graph[i])-sum(R[i])==(total if i==src else -total if i==sink else 0)
    cut=sum(graph[i][j] for i in pred for j in range(N) if j not in pred)
    assert cut==total
    z=[1+int(2*i in pred)-int(2*i+1 in pred) for i in range(n)]
    return const-total,z


def cut_value(T,n,scale=1,verify=False):
    # The diagonal includes unary terms. Entries are allowed to be signed.
    den=lcm(*(x.denominator for x in T.values()))
    M={k:int(v*den) for k,v in T.items()}
    assert all(M[i,s,j,t]==M[j,t,i,s] for i,s,j,t in M)
    base=sum(M[i,0,j,0] for i in range(n) for j in range(n))
    U=[M[i,1,i,1]-M[i,0,i,0]+
       2*sum(M[i,1,j,0]-M[i,0,j,0] for j in range(n) if j!=i) for i in range(n)]
    J={(i,j):M[i,1,j,1]+M[i,0,j,0]-M[i,1,j,0]-M[i,0,j,1] for i,j in combinations(range(n),2)}
    w=[v+sum(a for ij,a in J.items() if i in ij) for i,v in enumerate(U)]
    # x_i=z_i/2 equals (1+y_i^+-y_i^-)/2.
    surplus,z=network(w,J)
    value=2*base+2*sum(-a for a in J.values() if a<0)+sum(w)+surplus
    def at(z):
        return 2*base+sum(v*b for v,b in zip(U,z))+2*sum(
            a*(min(z[i],z[j]) if a>=0 else max(0,z[i]+z[j]-2)) for (i,j),a in J.items())
    assert at(z)==value
    if verify:
        assert value==max(at(k) for k in product(range(3),repeat=n))
        for k in product(range(2),repeat=n):
            assert at([2*t for t in k])==2*sum(M[i,s,j,t] for i,s in enumerate(k)
                                               for j,t in enumerate(k))
    pair=sum(max(M[i,s,j,t] for s,t in product(range(2),repeat=2))
             for i in range(n) for j in range(n))
    row=sum(max(M[i,s,i,s]+sum(max(M[i,s,j,0],M[i,s,j,1]) for j in range(n) if j!=i)
                for s in range(2)) for i in range(n))
    assert value<=2*row
    if min(M.values())>=0:
        assert row<=pair
    return F(pair,den)*scale,F(row,den)*scale,F(value,2*den)*scale,z


def certify(x):
    p,D=x.p,x.D
    assert x.C<D and 2*x.C*D==p-1 and p%4==3
    assert all(pow(a,D,p) in (1,p-1) for a in (3,5))
    assert all(gcd(p,pow(9,D//d,p)-1,pow(25,D//d,p)-1)==1 for d in fk.factorize(D))
    for a,h in ((9,x.h),(25,x.g)):
        assert D%h==0 and pow(a,h,p)==1
        assert all(pow(a,h//d,p)!=1 for d in fk.factorize(h))
    assert x.q==max(fk.factorize(D))


def example():
    n=3
    G={(i,s,j,t):F(i!=j and s!=t)
       for i,s,j,t in product(range(n),range(2),range(n),range(2))}
    pair,row,cut,z=cut_value(G,n,verify=True)
    assert pair==row==cut==6 and z==[1,1,1]
    assert max(sum(G[i,y[i],j,y[j]] for i in range(n) for j in range(n))
               for y in product(range(2),repeat=n))==4
    print('triangle',pair,row,cut,z)
    for k in range(12):
        n=6
        G={}
        for i in range(n):
            for j in range(i,n):
                for s,t in product(range(2),repeat=2):
                    if i==j and s!=t:
                        v=0
                    else:
                        v=(((k+1)*(1+s+i)**3+(k+7)*(t+3+j)**2)%43-21)
                    G[i,s,j,t]=G[j,t,i,s]=F(v,1+((i+j+k)%7))
        cut_value(G,n,verify=True)
    print('signed',12,n,12*3**n,12*2**n)


def psd(U):
    n=len(U)
    assert n==24
    total=sum(map(sum,U))
    def check(z,h):
        assert min(z)*max(z)+h>=0
        num=sum(U[i][j]*(h+x*y) for i,x in enumerate(z) for j,y in enumerate(z))
        rat=F(num,h*total)
        print('positive',h,ceil(10**36*F(num,h)),10**12-ceil(10**12*rat),z)
        return rat
    r0=check([-1000,-806,-227,881,577,-586,-834,78,-132,-217,-43,219,1024,
              -882,582,909,-670,-904,-677,-674,297,825,-677,253],1024000)
    size=4096
    def coord(hi):
        lo=size**2//hi
        z=[size*(((i+1)*17+(i+1)**5)%23-11)//11 for i in range(n)]
        for sweep in range(96):
            old=z[:]
            for i in range(n):
                if U[i][i]==0:
                    z[i]=0
                    continue
                s=-sum(x*y for x,y in zip(U[i],z))+U[i][i]*z[i]
                z[i]=max(-lo,min(hi,(2*s+U[i][i])//(2*U[i][i])))
            if z==old:
                break
        return check(z,size**2)
    r1=coord(size)
    r2=coord(3328)
    assert 0<r2<F('0.949554')<r1<F('0.95052')<r0<F('0.97407')


def run():
    example()
    count=0
    for q,b in ((37,18),(101,16),(251,14),(1009,12),(10007,9),(50021,7),
                (1000003,4),(10000019,3),(100000007,4)):
        rows=production(q,3**b,24)
        for x in rows:
            certify(x)
        n=len(rows)
        assert n==24 and len({x.p for x in rows})==n
        H,K=raw_matrices(rows)
        print('primes',q,b,*[x.p for x in rows])
        for c in range(4):
            T=typed(rows,K,c)
            assert all(T[i,s,j,t]<=H[i][j] for i,s,j,t in T)
            pair,row,cut,z=cut_value(T,n)
            assert 0<cut<=row<=pair<=sum(map(sum,H))
            m=6
            test={k:v for k,v in T.items() if k[0]<m and k[2]<m}
            cut_value(test,m,verify=True)
            print('prices',q,b,c,sum(x.active(c) for x in rows),
                  *(ceil(w*10**36) for w in (sum(map(sum,H)),pair,row,cut)),z.count(1))
            if q==37 and c==3:
                assert cut<F('0.999')*pair<row
            if q==10000019 and c==0:
                assert pair==row==cut
                psd([[T[i,1,j,1] for j in range(n)] for i in range(n)])
            count+=1
    print('checked',count,count*n*n*4,count*3**6,count*2**6)


if __name__=='__main__':
    run()
