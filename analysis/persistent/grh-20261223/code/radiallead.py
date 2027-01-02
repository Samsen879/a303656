"""After bash code/radiallead.sh 1, 2 and 3, here:
python3 -I -B -S code/radiallead.py check | cmp - code/receipts/radiallead_check.txt
python3 -I -B -S code/radiallead.py price | cmp - code/receipts/radiallead_price.txt"""
from fractions import Fraction as F
from functools import cache
from math import gcd,ceil,prod
from pathlib import Path
from collections import Counter,defaultdict
import sys,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialdegree import fk,invI,price,fac,ds,psi,active,low
from radialgrid import hi,cut,read,S
from pairedsift import mask
types=(0,1,2,31,4,5)
def inputs(s,test=False):
    path=Path('.work' if test else 'code/receipts')/(f'radiallead_{s}.'+('test'if test else'csv'))
    a=path.read_text().splitlines()
    assert a[0]==('lead,105,137,4,'if test else 'lead,15015,251,8,')+str(s)+','+str(S)
    d={}
    for l in a[1:]:
        h,*v=map(int,l.split(','))
        assert not v[0] and len(v)==11
        d[h]=[F(x,S)for x in v]
    assert tuple(d)==types
    for v in zip(*d.values()):
        assert v[0]>=v[3]>=v[1]>=v[2]>=0 and v[1]>=v[4]>=v[5]>=0
    return d
@cache
def coefficient(e,h):
    if e==1:return F()
    P=sorted(fac(e),reverse=True)
    if h==0:return F(1)
    if h==31:return F(1,P[0]+1)if P[0]>31 else F(1)
    if h<=2:return F(1,prod(l+1 for l in P[:h]))
    return F(int(fac(e)[P[0]]>=2 and (h==4 or P[0]>31)),P[0]+1)
@cache
def lead(m):
    b=1;vals=[F() for i in types];old=[]
    for l,h in sorted(fac(m).items()):
        t=l**h*invI(l)-1
        L=F(1,l+1)
        vals[0]+=b*t;vals[1]+=b*t*L
        vals[2]+=L*t*(1+sum(c for r,c in old))
        vals[3]+=b*t*(1 if l<=31 else L)
        if h>=2:
            w=(t-(l*invI(l)-1))*L*b
            vals[4]+=w
            if l>31:vals[5]+=w
        old.append((l,b*t*L))
        b*=1+t
    return vals
@cache
def ray(l,p):
    m=p//2
    assert m%l==0
    x=pow(9,m//l,p);y=pow(25,m//l,p)
    return x,y
def lines():
    n=nr=0
    for p in fk.inert_primes(7,12000):
        M=p//2
        for l in fac(M):
            if l>101:continue
            a,b=ray(l,p)
            zero=a==b==1;nr+=zero
            flags=[int(a*pow(b,j,p)%p==1)for j in range(l)]+[int(b==1)]
            assert sum(flags)==1+l*zero
            assert sum((x*(l+1)-sum(flags))**2 for x in flags)==l*(l+1)*(1-zero)
            n+=1
    print('one-prime mixed tests, zero vectors',n,nr)
def direct():
    # Direct small range of true M, over all q between 97 and 137.
    a=defaultdict(Counter);steps=cnt=0
    for u in range(1,16384,2):
        for q in fk.primes_upto(137)[25:]:
            if max(fac(u),default=1)>=q:continue
            for v in [q,q*q]:
                M=u*v
                if M<4096:continue
                for s in (1,2,3):
                    if mask(M,s,105):
                        for e in ds(u)[1:]:
                            a[s,q][e]+=F(1,M*invI(u));steps+=1
    for s in (1,2,3):
        D=inputs(s,True)
        t=Counter()
        for (z,q),row in a.items():
            if z!=s:continue
            for e,m in row.items():
                for k in types:t[k]+=m*m*price(e)*coefficient(e,k);cnt+=1
        for k in types:assert 0<t[k]<=D[k][1],(s,k,t[k],D[k][1])
        print('first group explicit lower x1e15',s,*(int(t[k]*10**15)for k in types))
    print('labels by divisor, terms',steps,cnt)
def check():
    for m in range(1,4096,2):
        for j,h in enumerate(types):
            z=sum((price(e)*coefficient(e,h) for e in ds(m)[1:]),F())
            assert z==lead(m)[j]
        for e in ds(m)[1:]:
            l=max(fac(e))
            if m%(e*l)==0:
                assert l*price(e)<=price(e*l)
    print('largest one and two primes, square price: odd m below 4096 PASS')
    lines();direct();print('lead check PASS')
def costs():
    print('s g raw one two over31 square squareOver31 all x1e18')
    for s in [1,2,3]:
        D=inputs(s)
        with contextlib.redirect_stdout(io.StringIO()):B=read(s)
        for g in range(1,11):
            print(s,g,*(ceil(D[k][g]*10**18)for k in types))
        print('all',s,*(ceil(sum(D[k])*10**18) for k in types))
        R=F([0,483639456032706,630413999980905,549283309270499][s],10**18)
        for n,j,g in ((28,160,6),(32,192,7),(40,0,8)):
            ext,_,_,end=cut(B,n,96,96,j)
            for h,z in ((1,0),(2,0),(31,0),(1,4),(31,5)):
                A=R+ext+sum(D[h][1:g+1])
                W=sum(D[z][1:g+1])if z else F()
                print('sample',s,n,j,h,z,ceil(A*10**18),ceil(W*10**18),
                      ceil(hi(end)*10**15),*(ceil(hi(A+(hi(W)+hi(end)+F(x,100))**2)*10**15)for x in [0,1,2,4]))
    print('outward lead costs PASS')
if __name__=='__main__':{'check':check,'price':costs}[sys.argv[1]]()
