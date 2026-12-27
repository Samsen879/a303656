"""In this directory: python3 -I -B -S code/selector.py
Compile code/selector.cpp as .work/selector first (see SELECTOR.md).
"""
from collections import Counter,defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod,isqrt,ceil
from pathlib import Path
import csv,sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import read,total
from moments import fk,fac
R=Path('code/receipts')
S=2**61
N=3**10*2**84

@lru_cache(None)
def params(p):
    h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g);q=fk.top_prime(p)
    r=D
    while r%q==0:r//=q
    m,l=gcd(h,r),gcd(g,r)
    return p,q,h,g,n,D,m,l,r
@lru_cache(None)
def coeff(p):
    _,_,h,g,n,D,_,_,_=params(p)
    P=p-1;a=P//h;b=P//g;c=P//D
    J=a*b
    s=F(1+isqrt(p<<20),1024)
    e=min(h,g,int((p-2+(a+b+c-3)+(J-a-b-c+2)*s)/J))
    t=S*F(1,n*D)
    z=ceil(F(S,D));low=int(t*(s-F(1025,1024)))
    return (z,ceil(t*e),ceil(t*s),low*h//P,low*g//P,low*n//P,
            ceil(F(z*z*e,n*n)),z*z*(D//n))
def infl(x,y):
    return F(4,3)**(1+len(set(fac(x[-1]))|set(fac(y[-1]))))
@lru_cache(None)
def line(p,d):
    D=params(p)[5]
    return {(a,b) for a in range(d) for b in range(d)
            if pow(9,a*(D//d),p)==pow(25,b*(D//d),p)}
@lru_cache(None)
def gen(p,d):
    D=params(p)[5]
    for a in range(d):
        if a>1:break
        for b in range(d):
            if gcd(a,b,d)==1 and pow(9,a*(D//d),p)==pow(25,b*(D//d),p):return a,b
    for a in range(d):
        if pow(9,a*(D//d),p)==pow(25,D//d,p):return a,1
    raise ValueError((p,d))
def w(x,y,d):
    # Compare the periodic supports one prime power at a time.
    return gcd(d,x[5]//x[2]*y[2],x[5]//x[3]*y[3])
def cut(x,y,d):
    p,t=x[0],y[0]
    if p==t:return d,d
    lo=hi=1
    for l,e in fac(d).items():
        v=1
        while v*l<=min(4096,l**e):
            a,b=gen(p,v*l)
            if pow(9,a*(y[5]//(v*l)),t)!=pow(25,b*(y[5]//(v*l)),t):break
            v*=l
        lo*=v;hi*=l**e if v*l>4096 else v
    return lo,gcd(hi,w(x,y,d),w(y,x,d))

def formula(p,t,top=False):
    x,y=params(p),params(t)
    assert x[1]==y[1]
    u,v,d=[gcd(i,j) for i,j in zip(x[-3:],y[-3:])]
    lo,hi=cut(x,y,d)
    if d<60:
        c=len(line(p,d)&line(t,d))
        assert lo<=c<=hi and c%lo==hi%c==0
    def mixed(x,y):
        Z,B,C,H,G,Q,_,_=coeff(y[0])
        k=w(x,y,d)
        tail=C*(k-1)-(gcd(v,x[5]//x[2])-1)*H-(gcd(u,x[5]//x[3])-1)*G-(lo-1)*Q
        assert tail>=0
        return coeff(x[0])[0]*(B+tail)
    def moment(p):
        *_,s,z=coeff(p);x=z+s*u*v
        return isqrt(x-1)+1
    a,b,c,*_=coeff(p);l,m,n,*_=coeff(t)
    zero=a*l*hi
    if top and p!=t:
        q=x[1];Q=x[5]//x[-1];R=y[5]//y[-1]
        z=1
        while z*q<=min(Q,R,4096):
            u0,v0=gen(p,z*q)
            if pow(9,u0*(y[5]//(z*q)),t)!=pow(25,v0*(y[5]//(z*q)),t):break
            z*=q
        if min(Q,R)<=64:
            assert len(line(p,min(Q,R))&line(t,min(Q,R)))==z
        zero=ceil(zero*F(Q-z,Q))
        zero=ceil(zero*F(R-z,R))
    z=(zero,mixed(x,y),mixed(y,x),min(moment(p)*moment(t),b*m+c*n*(u*v-1)))
    return tuple(int(infl(x,y)*N*ceil(F(t,2**38))/2**84) for t in z)

def active(p,o):
    D=params(p)[5]
    return pow(3**(o//2)*5**(o%2),D,p)==p-1

def compare(rows,program='.work/selector',top=False):
    data=''.join('%d,%d,%d,%d\n'%(p,*params(p)[1:4]) for p in rows)
    result=subprocess.check_output([program,'3','31','detail'],text=True,input=data)
    edges={};summary={}
    for r in csv.reader(result.splitlines()):
        if r[0]=='edge':
            p,t,*e=map(int,r[1:])
            assert (p,t) not in edges and tuple(e)==formula(p,t,top)
            edges[p,t]=tuple(e)
        else:
            q,n,pairs,_,_,_,*rest=map(int,r[1:])
            assert pairs==n*(n+1)//2
            summary[q]=[rest[i:i+6] for i in range(0,24,6)]
    groups=defaultdict(list)
    for p in rows:groups[params(p)[1]].append(p)
    assert len(edges)==sum(len(k)*(1+len(k))//2 for k in groups.values())
    counts=0
    for q,v in groups.items():
        if len(v)>17:continue
        for o in range(4):
            options=[[1,0] if active(p,o) else [1] for p in v]
            def cost(flag):
                return sum((1 if p==t else 2)*edges[p,t][2*i+j] for p,i in zip(v,flag)
                           for t,j in zip(v,flag) if t<=p)
            all1,ref,edge,star,dual,n=summary[q][o]
            assert all1==cost([1]*len(v)) and ref==cost([i[-1] for i in options])
            opt=max(map(cost,product(*options)))
            counts+=prod(map(len,options))
            assert opt<=min(star,edge,dual)
    print('rows, exact integer tables, enumerated assignments',len(rows),len(edges),counts)
    return edges

def grids(limit=140):
    rows=sorted((p for p in fk.inert_primes(7,limit) if fk.top_prime(p)<=31),key=lambda p:(fk.top_prime(p),p))
    edges=compare(rows)
    checks=angles=0
    for o in range(4):
        @lru_cache(None)
        def hist(p,d):
            _,_,h,g,n,D,*_=params(p)
            z=defaultdict(Counter)
            for i in range(h):
                for j in range(g):
                    target=(pow(3,2*i+o//2,p)+pow(5,2*j+o%2,p))%p
                    # Lift to D/D rather than presume each small grid projection primitive.
                    for a in range(i,D,h):
                        for b in range(j,D,g):z[target][a%d,b%d]+=1
            assert (0 in z)==active(p,o)
            return [(int(k!=0),v) for k,v in z.items()]
        for (p,t),cost in edges.items():
            x,y=params(p),params(t)
            d=gcd(x[-1],y[-1]);z=infl(x,y)*d*d/(x[5]**2*y[5]**2)
            c=len(line(p,d)&line(t,d))
            for a,A in hist(p,d):
                for b,B in hist(t,d):
                    n=sum(f*B[k] for k,f in A.items())
                    if a==b==0:assert n*d*d==c*x[5]*y[5]
                    assert n*z*N<=cost[2*a+b]
                    checks+=1;angles+=bool(a!=b and d>1)
        hist.cache_clear()
    print('whole-period target pairs, mixed d>1',checks,angles)
    assert angles

def price(sets):
    A=defaultdict(list)
    for path in sets:
        for row in csv.reader(open(path)):
            assert row[0]=='row'
            q,n,pairs,f,g,r,*z=map(int,row[1:])
            assert q not in A and len(z)==24 and pairs==n*(n+1)//2
            assert n==sizes[q] and all(0<=k<=pairs for k in (f,g,r))
            A[q]=(n,pairs,f,g,r,[z[i:i+6] for i in range(0,24,6)])
    assert set(A)==set(sizes)
    print('n, unordered pairs, unresolved c, strict d, d=1',*(sum(r[i] for r in A.values()) for i in range(5)))
    out=[]
    for o in range(4):
        data=[A[q][-1][o] for q in sorted(A)]
        for a,b,c,d,e,j in data:
            assert max(a,b)<=min(d,e) and d<=c and j>=0
        def up(t):return ceil(F(t,N)*10**18)
        u=sum(min(c,d,e) for _,_,c,d,e,_ in data)
        print('parity',o,'up 1e-18 all ref edge star dual best',*(up(sum(x)) for x in list(zip(*data))[:5]),up(u))
        out.append(F(u,N))
    return out

if __name__=='__main__':
    grids()
    sample=[];sizes=Counter()
    for p,q,h,g in (map(int,r) for r in csv.reader(open(R/'sel.csv'))):
        assert 10**7<p<2**39 and fk.is_inert(p) and (h,g)==fk.periods(p) and fk.top_prime(p)==q
        sizes[q]+=1
        if sizes[q]<=9 or sizes[q]%509==0:sample.append(p)
    compare(sample)
    assert sum(sizes.values())==46030
    assert sum(i*i for i in sizes.values())==526476582
    print('all verified against fibrekit',sorted(sizes.items()))
    prices=price([R/'sel_3_13.csv',R/'sel_17_31.csv'])
    _,_,a,_=read(R/'fee128_0_3.csv')
    _,_,b,_=read(R/'add256_0_3.csv')
    Y38=total(a,lambda k:k[0]<2);Y39=total(b,lambda k:k[0]<2)
    new=F('.009264327851967869')-Y38[1]+max(prices)
    print('1e-18 raw old down, whole down, whole up, new upper P38 with q<=31 up to 39',
          int(Y38[1]*10**18),int(Y39[1]*10**18),ceil(Y39[2]*10**18),ceil(new*10**18))
    # Same constants as (301), and the larger linear allowance in QUARTER.
    r=[F(x,10**9) for x in (38860,1585083,1019090,722950,439286,5290136)]
    w=list(map(F,('.096252','.001742','.000593','.000084','.000019','.0000041')))
    a=F('.00127534');b=F('.0002931')
    def squp(x):
        m=10**19
        return F(isqrt(int(m*m*x))+1,m)
    new=F(ceil(new*10**18),10**18)
    val=new+sum(x*x+2*x*y for x,y in zip(r,w))+b*b
    val+=2*b*squp(sum((x+y)**2 for x,y in list(zip(r,w))[2:]))
    out=a+squp(val)+F('.1031')
    print('with .1031: upper times 1e15',ceil(out*10**15))
    assert out<F('.2')
