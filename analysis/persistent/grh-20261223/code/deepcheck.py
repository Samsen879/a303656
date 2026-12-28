"""Here: python3 -I -B -S code/deepcheck.py
Recheck extremal rows with long integer arithmetic and a direct 81 by 81 array.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import ceil,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linefive import old5,local,root
from deepprice import S,M
bins=(151,751,811,2251,4051,11251,33751)
def grid(P):
    D={}
    for p in (11,31,251,271,*bins):
        h,g=P[p]
        a=gcd(h,81);b=gcd(g,81)
        for i,j in product(range(a),range(b)):
            t,n=local(p,h,g,81,[(i,j)])
            assert S%n==0
            if p in (31,271):assert n==5 and len(t)==5
            D[p,i,j]=t[0]*(S//n),max(v for r,v in t.items() if r)*(S//n),tuple(t)
    def lookup(i,j,p):
        h,g=P[p]
        return D[p,i%gcd(h,81),j%gcd(g,81)]
    return lookup
def ramp(a,d):
    assert S>=a>=d
    # Floor after forming 1-L rather than subtracting the rounded L.
    b=(S-4*a+3*d)*S//(4*(S-a)) if 4*a<=S else d*S//(4*a)
    a=max(d//4,S//4-a+d)
    assert 0<=a<=b<=S//4
    return a,b
def single(m,k,r,P,get):
    U=[]
    for i,j in product(range(81),repeat=2):
        X=2*i+1;Y=2*j
        if k<m:ok=(Y-k*X)%m==0 and X%3==r
        else:ok=(X-3*(k-m)*Y)%m==0 and Y%3==r
        if ok:U.append((i,j))
    n=len(U)
    assert n*3*m==81**2
    C=sorted(set((i%m,j%m) for i,j in U))
    assert len(C)==m//3
    # Keep the histogram at 36451 compact.
    def score(p,nz):
        h,g=P[p]
        A=[3*pow(9,u,p)%p for u in range(h)]
        B=[pow(25,u,p) for u in range(g)]
        h0=gcd(m,h);g0=gcd(m,g)
        v=[0]*p
        for i,j in C:
            Y=B[j%g0::g0]
            for a in A[i%h0::h0]:
                for b in Y:v[(a+b)%p]+=1
        assert sum(v)*3*m==h*g
        return ceil(F(S*max(v[nz:]),sum(v)))
    e=sum(ceil(F(S,max(h//gcd(h,m),g//gcd(g,m))))
          for p,(h,g) in P.items() if p>36451)
    # The C++ remainder uses min(m/H, 1/H5), computed independently here.
    H=0
    for p,(h,g) in P.items():
        if p<=36451:continue
        while h%3==0:h//=3
        while g%3==0:g//=3
        H+=ceil(F(S,max(h,g,max(P[p])//m)) if max(P[p])%m==0 else
                min(F(S,max(h,g)),F(S*m,max(P[p]))))
    assert e<=H
    extra=H+score(21871,0)+score(36451,0)
    R8=score(811,1);R4=score(4051,1)
    hit31=set()
    groups=Counter()
    for i,j in U:
        fun=lambda p:get(i,j,p)
        hit31.update(fun(31)[2])
        v=fun(11)[1]+fun(251)[1]
        groups[v,tuple(fun(p)[:2] for p in bins),fun(271)[2]]+=1
    assert len(hit31)==5
    low=[(S,-1)]*272
    for idx in range(128):
        df=[0]*272;dg=[0]*272
        base=full=0
        for (u,W,points),ct in groups.items():
            Z=[a for i,(a,b) in enumerate(W) if (idx>>i)&1]
            a=u+sum(Z)+sum(b for i,(_,b) in enumerate(W) if not (idx>>i)&1 and i not in (2,4))
            d=max(Z,default=0)
            v,w=ramp(a,d)
            base+=ct*v;full+=ct*w
            for t in points:
                l,h=ramp(a+S//5,d if t else S//5)
                df[t]+=(l-v)*ct;dg[t]+=(h-w)*ct
        delta=extra+(0 if idx&4 else R8)+(0 if idx&16 else R4)
        for t in range(272):
            lo=max(0,(base+df[t]-n*delta)//n,(full+dg[t])//n-ceil(F(4*delta,3)))
            low[t]=min(low[t],(lo,idx))
    return (extra,R8,R4),hit31,low
def check(m,k,v,P,get):
    C=[single(m,k,r,P,get) for r in range(3)]
    assert list(x for E,_,_ in C for x in E)==v[:9]
    tab=[[] for _ in range(3)]
    for p in range(32):
        sel=[i for i in range(3) if p not in C[i][1]]
        if not sel:
            assert p==0
            continue
        for t in range(272):
            z=sorted([C[i][2][t][0] for i in sel],reverse=True)
            for r in range(3):tab[r].append((sum(z[:r+1]),p,t))
    for j,vals in enumerate(tab,1):
        x,p,t,*z=v[9*j:9*j+9]
        assert min(vals)==(x,p,t)
        assert list(a for _,_,rows in C for a in rows[t])==z
    print('checked',m,k,*[min(a)[0] for a in tab],flush=True)
def main():
    P=old5()
    assert P=={int(p):(int(h),int(g)) for k,p,h,g in (s.split() for s in
        (root/'linefive.txt').read_text().splitlines() if s.startswith('old '))}
    get=grid(P)
    a={};mins={}
    for line in (root/'deepfive.txt').read_text().splitlines():
        key,*values=line.split()
        m,*v=map(int,values)
        if key=='unit':assert m==S
        elif key=='dir':
            k,*w=v
            assert (m,k) not in a and len(w)==36
            a[m,k]=w
        else:
            assert key=='min'
            mins[m]=v
    assert list(a)==[(m,k) for m in M for k in range(4*m//3)]
    assert list(mins)==list(M)
    for m in M:
        selected=[]
        for z in (9,18,27):
            x,k=min((w[z],t) for (r,t),w in a.items() if r==m)
            assert x==mins[m][z//9-1]
            selected.append(k)
        for k in sorted(set(selected)):check(m,k,a[m,k],P,get)
    A=F(1276043-201000-859700-200000,10**9)
    s=F(2,5*2*3)+F(2,15*3*4)
    assert A+F(1,5000)*s+F(1,10**9)<F(31,10**6)
    assert F(3,4)**50*2**23>1
    assert (F(290,289)**2/F(3,4))**50<2**23
    assert 80*289**2*10**9<2**132
    assert F(4,3)**2 * 5 < 9
    print('PASS')
if __name__=='__main__':main()
