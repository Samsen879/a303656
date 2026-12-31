# Replay including the temporary tiny inputs: bash code/lowexception_replay.sh verify
"""Verify the emitted prime labels and price all ordered pairs including diagonals."""
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt, gcd, prod, lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path("../../wave4/tools").resolve()))
import fibrekit as fk

R=Path("code/receipts")
P=[t for t in range(3,242,2) if all(t%i for i in range(3,isqrt(t)+1,2))]
Q=[t for t in P if t>=37]
S=1<<80
J=1<<20
A=10**24

def ceil(x):
    return -(-x.numerator//x.denominator)
def root(x):
    z=isqrt((x.numerator*A*A)//x.denominator)
    return F(z+(z*z*x.denominator<x.numerator*A*A),A)
def fact(x):
    d={}
    for t in P:
        while x%t==0:
            d[t]=d.get(t,0)+1
            x//=t
        if x==1:break
    assert x==1
    return d
def gamma16(h,g):
    d=lcm(h,g)
    k=d//gcd(h,g)
    if 16*k*k<=d:return 16
    lo=0
    hi=16*(d//max(h,g))
    if hi==16:return hi
    while lo+1<hi:
        s=(lo+hi)//2
        if s**3*d>=41**3*k*k:hi=s
        else:lo=s
    return hi
def weight(x):
    l=sum(t<=31 for t in x)
    return F(1<<(len(x)+l),3**l)
def divisors(r):
    D=[(1,J)]
    assert len(r)<=10
    for t,m in r.items():
        v=3 if t<=31 else 2
        size=len(D)
        for e in range(1,m+1):
            b=t**e
            k=v*t-4 if e==1 else v*(t-1)*t**(e-1)
            for i in range(size):
                n,j=D[i]
                assert j%4==0
                D.append((n*b,(j//4)*k))
    return D
def parse(x):
    lines=iter(x.read_text().splitlines())
    tag,*args=next(lines).split()
    assert tag=="range"
    points={}
    for line in lines:
        tag,*row=line.split()
        if tag=="end":
            counts=list(map(int,row))
            break
        assert tag=="point"
        p,*z=map(int,row)
        assert p not in points
        points[p]=z
    assert next(lines,None) is None and counts[-1]==len(points)
    return tuple(map(int,args)),points,counts
def tiny(a):
    A1,lo,hi=1019,12,25
    name="lowexception_tiny25.txt" if a==41 else "lowexception_tiny25b.txt"
    args,points,counts=parse(Path(".work")/name)
    assert args==(a,A1,lo,hi)
    T=[j for j in range(a,A1+1) if all(j%i for i in range(2,isqrt(j)+1))]
    Y=1<<hi
    top=[1]*(Y//a+1)
    for j in range(3,len(top),2):
        if top[j]==1:
            for i in range(j,len(top),2*j):top[i]=j
    nc=np=nz=nr=0
    mask=prod(t for t in P if t<=97)
    known={}
    for n in range(1,len(top),2):
        s=top[n]
        if s not in Q:continue
        for t in T:
            if t<s or n*t<=1<<lo:continue
            if n*t>Y:break
            nc+=1
            p=2*n*t+1
            if gcd(p,mask)>1:continue
            np+=1
            if pow(9,n,p)!=1 or pow(25,n,p)!=1:continue
            nz+=1
            isprime=all(p%d for d in range(3,isqrt(p)+1,2))
            assert isprime==fk.is_inert(p)
            if not isprime:continue
            nr+=1
            h,g=fk.order(9,p),fk.order(25,p)
            q=top[lcm(h,g)]
            if 37<=q<t:known[p]=[t,s,q,h,g]
    assert known=={p:z[:5] for p,z in points.items()}
    assert counts[2:]==[nc,np,nz,nr,len(known)]
    print("tiny",a,A1,lo,hi,*counts)
def inputs():
    totals=[0]*7
    byq=defaultdict(list);first=41;seen=set()
    allts={}
    for line in (R/"lowexception_count.txt").read_text().splitlines():
        t,n,tot,_,_=map(int,line.split())
        allts[t]=n
    for file in sorted(R.glob("lowexception_low_*.txt")):
        (a,b,lo,hi),points,counts=parse(file)
        assert (lo,hi)==(40,46) and a==first and b<=63000
        first=b+1
        assert counts[2]==sum(n for t,n in allts.items() if a<=t<=b)
        totals=[x+y for x,y in zip(totals,counts)]
        print("batch",a,b,*counts)
        for p,(t,s,q,h,g,w) in points.items():
            assert p not in seen and 1<<41<p<1<<47 and p%4==3
            seen.add(p)
            assert a<=t<=b and t in allts and 37<=q<=s<=t and q<t
            n,z=divmod(p-1,2*t)
            assert not z and max(fact(n))==s and max(fact(lcm(h,g)))==q
            if w>0:
                assert pow(w,p-1,p)==1
                assert all(pow(w,(p-1)//e,p)!=1 for e in [2,t]+list(fact(n)))
            else:
                assert w==-1 and all(p%e for e in range(3,isqrt(p)+1,2))
            for base,order in [(9,h),(25,g)]:
                assert n%order==0 and pow(base,order,p)==1
                assert all(pow(base,order//e,p)!=1 for e in fact(order))
            byq[q].append((p,h,g))
    print("total",first-1,*totals)
    return byq
def oldprice():
    data={}
    for fn in ("low","high"):
        for line in (R/("lowdirect_"+fn+".txt")).read_text().splitlines():
            t,q,*a=line.split()
            assert t==fn
            data[fn,int(q)]=list(map(int,a))
    for line in (R/"lowdirect_floor.txt").read_text().splitlines():
        if line.startswith("discount "):
            _,q,a,b=line.split()
            data["re",int(q)]=(F(int(a),A),F(int(b),A))
    prices={}
    for q in Q:
        l,x=data["low",q][-2:]
        h=data["high",q][1]
        a,b=data["re",q]
        l=F(l,1<<124)
        x=F(x,q<<98)
        h=F(h,1<<150)
        for c in (1,2):
            alpha=F(c,2)
            v=h-alpha*(2*a-alpha*b)
            prices[q,c]=l+v+2*min(x,root(l*v))
    assert ceil(root(sum(prices[q,1] for q in Q))*10**12)==30279871447
    assert ceil(root(sum(prices[q,2] for q in Q))*10**12)==30262590245
    return prices
def table(labels):
    dsum=energy=lower=gamma=links=0
    maxgam=0
    x=defaultdict(int);y=defaultdict(int)
    for p,h,g in labels:
        D=lcm(h,g);r=fact(D)
        del r[max(r)]
        e=gamma16(h,g)
        gamma+=(e>16);maxgam=max(maxgam,e)
        z=S*weight(r)/D
        v=ceil(z*F(e,16));u=z.numerator//z.denominator
        dsum+=v
        for n,j in divisors(r):
            energy+=j*(v+2*x[n])*v
            lower+=j*(u+2*y[n])*u
            x[n]+=v;y[n]+=u;links+=1
    return [len(labels),gamma,maxgam,len(x),links,F(dsum,S),F(lower,S*S*J),F(energy,S*S*J)]
def show():
    byq=inputs();rows={};old=oldprice()
    print("price_scale",A)
    print("q count gamma max_16gamma cells links direct floor_square ceil_square old_half_net old_full_net")
    for q in Q:
        row=table(byq[q])
        lo,hi=row[-2:]
        assert lo<=hi
        row+= [(root(old[q,c])+root(hi))**2 for c in (1,2)]
        rows[q]=row
        print("q",q,*row[:5],*(int(x*A) if i==1 else ceil(x*A) for i,x in enumerate(row[5:])))
    for a,b in [(37,97),(101,149),(151,199),(211,241),(37,241)]:
        block=[row for q,row in rows.items() if a<=q<=b]
        v=list(map(sum,zip(*block)))
        v[2]=max(r[2] for r in block)
        print("group",a,b,*v[:5],*(int(x*A) if i==1 else ceil(x*A) for i,x in enumerate(v[5:])),
              *(ceil(root(x)*A) for x in v[-3:]))
if __name__=="__main__":
    assert __debug__
    tiny(41);tiny(242);show()
