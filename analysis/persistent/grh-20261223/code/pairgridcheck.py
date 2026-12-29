"""Here: g++ -O3 -std=c++17 code/pairgrid.cpp -lgmpxx -lgmp -o .work/gridtest && python3 -I -B -S code/pairgridcheck.py .work/gridtest"""
from collections import defaultdict,Counter
from functools import lru_cache
from itertools import product
from math import gcd,lcm,prod,isclose
from decimal import Decimal as F,getcontext
getcontext().prec=110
RES={}
from pathlib import Path
from subprocess import check_output
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac
from needle import gamma16
from selector import params,line,active
cnt=Counter()
def quadratic(c):
    return sum(i*(i-1) for i in c)
def curve(m,t):
    if m==0:
        assert t==0
        return 0
    j=t//m
    return (2*j+1)*t-j*(j+1)*m
def within(x,y):return x<=y+1.e-10*max(1,abs(y))
def testlocal():
    # All primitive normal lines in each given local ring, including infinity.
    for l,j in [(3,5),(5,3),(7,2),(11,2),(13,2)]:
        n=l**j
        dirs=[(1,y)for y in range(n)]+[(x,1)for x in range(0,n,l)]
        st={}
        for x,y in dirs:
            u,v=gcd(x,n),gcd(y,n)
            for X,Y in dirs:
                a,b=gcd(X,n),gcd(Y,n)
                data=u,v,a,b
                w=gcd(x*Y-X*y,n)
                if (u,v)!=(a,b):
                    assert w==min(min(u,a)if u!=a else n,min(v,b)if v!=b else n)
                else:
                    assert w%(u*v)==0
                st.setdefault(data,set()).add(w);cnt['local']+=1
        for (u,v,a,b),s in st.items():
            if (u,v)==(a,b):
                assert min(s)==u*v and max(s)==n
            else:assert len(s)==1
            cnt['local_patterns']+=1

@lru_cache(None)
def grid(p,c,U,V):
    _,_,h,g,n,D,_,_,r=params(p)
    H=h//U;G=g//V;T=gcd(H,G);L=U*V
    X=[(3**(c//2)*pow(9,i,p)%p,i%U)for i in range(h)]
    Y=[(5**(c%2)*pow(25,j,p)%p,j%V)for j in range(g)]
    a=[[0]*L for _ in range(p)]
    for x,i in X:
        for y,j in Y:
            a[(x+y)%p][V*i+j]+=1
    assert sum(a[0])==n*active(p,c)
    C=(p-1)//(2*D)
    B=((H-1)*(G-1)-(T-1)**2)//2+(T*T-1)//4-active(p,c)*(T-1);B-=B%2
    assert 0<=B
    for j in a[1:]:
        E=sum(j);R=quadratic(j)
        assert R<=B and max(j)<=min(H,G)
        assert (2*C*E-n)**2<=4*C*C*p
        assert (E+R)*L-E*E<=(L-1)*p
        if h==g==(p-1)//2:
            assert p-3<=4*E<=p+1-4*active(p,c)
        cnt['nonzero']+=1
    return tuple(a[0]),tuple(sorted(set(map(tuple,a[1:])))),B
def actual(p,t,c,e):
    _,_,h,g,n,D,_,_,_=params(p);_,_,f,k,m,P,_,_,_=params(t)
    U=gcd(e,h,f);V=gcd(e,g,k);L=U*V
    A,x,B=grid(p,c,U,V);Z,y,R=grid(t,c,U,V)
    best=0
    def dot(i,j):return sum(a*b for a,b in zip(i,j))
    if active(p,c) and active(t,c):
        z=dot(A,Z)
        assert L*z==len(line(p,e)&line(t,e))*m*n
        best=z;cnt['zero']+=1
    for P0,z,y0,r,den in [(p,A,y,R,n),(t,Z,x,B,m)]:
        if p==t or not active(P0,c):continue
        _,_,h0,g0,_,D0,_,_,_=params(P0)
        w=gcd(U*(D0//h0),V*(D0//g0))
        assert L%w==0 and sum(v!=0 for v in z)==L//w
        assert all(not v or L*v==w*den for v in z)
        for j in y0:
            K=sum(v for v,b in zip(j,z)if b)
            F=sum(j)-K
            assert w*K*den==L*dot(j,z)
            assert curve(L//w,K)-K+curve(L-L//w,F)-F<=r
            best=max(best,dot(j,z));cnt['mixed']+=1
    for i,j in (product(x,y)if p!=t else ((i,i)for i in x)):
        s=dot(i,j);best=max(best,s);cnt['nzpair']+=1
        a,b=sum(i),sum(j)
        assert 2*s<=2*min(a,b)+B+R
        for u,v in [(1,1),(3,2),(2,3),(1,5),(7,1)]:
            assert 2*u*v*s<=u*u*(a+B)+v*v*(b+R)-curve(L,u*a-v*b)
            cnt['slope']+=1
    return (L*best)/(m*n*e)
def reference(p,t,e,h,g,k,l,lo,hi,a,b):
    U,V=gcd(h,k,e),gcd(g,l,e)
    L=U*V
    def one(p,h,g,c):
        n=gcd(h,g);D=lcm(h,g);C=(p-1)//(2*D)
        I=F(gamma16(D,h,g) if D>300001 else 16*D//max(h,g))/16
        w=gcd(D//h*U,D//g*V)
        H=h//U;G=g//V;T=gcd(H,G)
        J=F(D)/max(H,G)
        q=F(p).sqrt()/n
        z=active(p,c)if p<=500 else pow(3**(c//2)*5**(c%2),D,p)==p-1
        if h==g==(p-1)//2:
            loE=F((p-3)//4);E=F((p+1-4*z)//4);m=E/n
        else:
            loE=max(F(0),F(n)/(2*C)-F(p).sqrt())
            E=min(n*I,F(n)/(2*C)+F(p).sqrt());m=E/n
        B=((H-1)*(G-1)-(T-1)**2)//2+(T*T-1)//4-z*(T-1)
        B-=B%2
        bounds=[loE,E]
        if 2*loE<=L<=2*E:bounds.append(F(L)/2)
        v=min(F((L-1)*p),L*B+max(d*(L-d)for d in bounds))/(n*n)
        assert v>=0,(v,p,h,g,U,V,H,G,T,C,z,n,B,E,bounds)
        A=min(I,F(D)/(e*max(h//gcd(h,e),g//gcd(g,e))))
        def line(w,lo):
            return min(w*m,m+(w-1)*q-(lo-1)*(F(p).sqrt()-1)/(p-1),F(D)/p+w*q,
                       m+(F(w-1)*v).sqrt(),J)
        return (I,A,z,w,m,J,E,B,n,(E+B)*L/(n*n),v,line)
    out=[0]*18
    for c in range(4):
        I,A,z,w,m,J,E,B,n,S,v,line=one(p,h,g,c)
        K,D,y,W,u,T,Q,R,o,G,d,branch=one(t,k,l,c)
        out[:2]=[I*K,min(I*D,K*A)]
        f=min((S*G).sqrt(),m*u+(v*d).sqrt(),m*T,u*J)
        r=min(f,L*(min(E,Q)+F(B+R)/2)/(n*o))
        for i,(j,k0,s)in enumerate(((1,e,r),(lo,hi,r),(a,b,r),(a,b,f))):
            q=[s]
            if z and y:q.append(F(k0))
            if p!=t and z:q.append(branch(w,j))
            if p!=t and y:q.append(line(W,j))
            out[2+c+4*i]=min(out[1],max(q)/e)
    return list(map(float,out))
def factor(e,p):
    if p not in RES:return fac(e)
    y=e;ret={}
    for l in RES[p]:
        if y%l:continue
        j=0
        while y%l==0:
            y//=l;j+=1
        ret[l]=j
    assert y==1
    return ret
def submit(exe,source):
    'p t e h g f k'
    items=list(source)
    def make(p,t,e,h,g,f,k):
        r=factor(e,p)
        return ' '.join(map(str,[p,h,g,t,f,k,len(r)]+[v for y in r.items()for v in y]))
    table='\n'.join(make(*x)for x in items)+'\n'
    res=check_output([exe,'factors'],text=True,input=table)
    for y,raw in zip(items,res.splitlines(),strict=True):
        p,t,e,h,g,f,k=y
        r=raw.split()
        pp,tt,d,lo,hi,a,b=map(int,r[:7])
        assert (pp,tt,d)==(p,t,e)
        assert a%lo==b%a==hi%b==e%hi==0
        x=list(map(float,r[7:]));assert len(x)==18 and x[0]>=x[1]
        def gamma(h,g):
            D=lcm(h,g)
            return gamma16(D,h,g)/16 if D>300001 else D//max(h,g)
        assert isclose(x[0],gamma(h,g)*gamma(f,k),rel_tol=1e-14)
        U0=V0=1
        for l,j in factor(e,p).items():
            u=l**j
            i=gcd(lcm(h,g)//h,u),gcd(lcm(h,g)//g,u)
            v=gcd(lcm(f,k)//f,u),gcd(lcm(f,k)//k,u)
            if p==t:
                U0*=u;V0*=u
            elif i==v:
                U0*=prod(i);V0*=u
            else:
                r=min(min(r,s)for r,s in zip(i,v)if r!=s)
                U0*=r;V0*=r
        assert (lo,hi)==(U0,V0)
        vals=reference(p,t,e,h,g,f,k,lo,hi,a,b)
        for i,(v,w)in enumerate(zip(vals,x,strict=True)):
            assert isclose(v,w,rel_tol=1e-10,abs_tol=0.),(v,w,i,p,t,e)
            cnt['decimal']+=1
        for c in range(4):
            assert 0<x[10+c]<=x[6+c]<=x[2+c]<=x[1]
            assert x[10+c]<=x[14+c]<=x[1]
            cnt['order_gain']+=x[6+c]<x[2+c]
            cnt['short_gain']+=x[10+c]<x[6+c]
            cnt['integer_gain']+=x[10+c]<x[14+c]*(1-1e-12)
        yield y,(lo,hi,a,b),x
def mini(exe):
    data=defaultdict(list)
    for p in fk.inert_primes(7,500):data[fk.top_prime(p)].append(p)
    rows=[]
    for rr in data.values():
        for p in rr:
            for t in rr:
                h,g=params(p)[2:4];f,k=params(t)[2:4]
                e=gcd(params(p)[-1],params(t)[-1])
                rows.append((p,t,e,h,g,f,k))
    for (p,t,e,h,g,f,k),(lo,hi,a,b),x in submit(exe,rows):
        z=len(line(p,e)&line(t,e))
        assert z%lo==hi%z==0 and a==b==z
        cnt['primesmall']+=1
        for c in range(4):
            y=actual(p,t,c,e)
            assert within(y,x[10+c]),(p,t,c,y,x)
            cnt['maxcheck']+=1
    print('small',sum(map(len,data.values())),len(rows),grid.cache_info().currsize,max(r[2] for r in rows))
    grid.cache_clear()
def large(exe):
    # Earlier exact-order witnesses. Independently reconstruct the missing factors.
    groups=defaultdict(dict)
    for x in sorted(Path('code/receipts').glob('rangeprobe_3094132_45000_32_*.samples')):
        for r in x.read_text().splitlines():
            p,D,c,_,_,*l=map(int,r.split())
            if p>2**256:continue
            primes=l[::2];q=primes[0];d=D//q**l[1]
            assert prod(u**v for u,v in zip(primes,l[1::2]))==D and p==2*c*D+1
            assert all(pow(u,D,p)==1 for u in (9,25))
            assert all(fk.is_prime(v)and gcd(p,pow(9,D//v,p)-1,pow(25,D//v,p)-1)==1 for v in primes)
            def get(z):
                t=D
                for v in primes:
                    while t%v==0 and pow(z,t//v,p)==1:t//=v
                return t
            h,g=get(9),get(25);assert lcm(h,g)==D
            groups[q][p]=(d,h,g)
            RES[p]=primes[1:]
    rows=[]
    for q,r in sorted(groups.items()):
        for i,p in enumerate(r):
            for t in list(r)[max(0,i-8):i+1]:
                d,h,g=r[p];u,f,k=r[t]
                e=gcd(d,u)
                if e>=2**32:cnt["big_modulus"]+=1
                rows.append((p,t,e,h,g,f,k))
    for (p,t,e,h,g,f,k),(lo,hi,a,b),x in submit(exe,rows):
        cnt['primelarge']+=1
        cnt['unresolved']+=a!=b
        if p==t:assert lo==hi==e
        if p==t:continue
        # Compare a generator from p with the second relation modulo every measured local power.
        pD,tD=lcm(h,g),lcm(f,k)
        for l,j in factor(e,p).items():
            u=1
            for z in range(j):
                if u*l>4096:break
                u*=l
                def search(p):
                    r=pow(9,pD//u,p);s=pow(25,pD//u,p)
                    if pow(r,u//l,p)!=1:
                        x=1
                        for i in range(u):
                            if x==s:return i,1
                            x=x*r%p
                    else:
                        y=1
                        for i in range(u):
                            if y==r:return 1,i
                            y=y*s%p
                    raise AssertionError
                i,v=search(p)
                assert pow(9,i*pD//u,p)==pow(25,v*pD//u,p) and gcd(i,v,u)==1
                same=pow(9,i*tD//u,t)==pow(25,v*tD//u,t)
                assert same==(a%u==0)==(b%u==0)
                cnt['local_direct']+=1
        if e<=4096:
            assert a==b
            cnt['direct']+=1
    print('large',sum(map(len,groups.values())),len(rows),max(r[2] for r in rows))
def main():
    testlocal()
    mini(sys.argv[1]);large(sys.argv[1])
    for k,n in sorted(cnt.items()):print(k,n)
    print('PASS')
if __name__=='__main__':main()
