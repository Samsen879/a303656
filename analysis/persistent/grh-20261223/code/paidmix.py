"""Here: python3 -I -B -S code/paidmix.py 12 | cmp - code/receipts/paidmix12.txt"""
import sys,contextlib,io
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import ceil,sqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from matchaudit import new,cells,root,base,pre,A,Z,schur,sqrtup,grid
from frontbands import fees,cuts,b
from polarprice import reprice
from ordgroups import ranges
from ordpay import data,sr
from ordtrim import parts
# Bins 0 = q<2^18, i=1..30 for dyadic q, 31 = q>2^48.
bound=[2]+[1<<j for j in range(18,49)]+[1<<300]
size=len(bound)-1
def sp(lo,hi):
    v=tuple(i for i,(l,h) in enumerate(zip(bound,bound[1:])) if max(lo,l)<min(hi,h))
    assert v
    return v
def append(rows,key,slots,val):
    assert val>=0 and slots
    if val:rows[key,tuple(slots)]+=val

@lru_cache(None)
def front(sig):
    with contextlib.redirect_stdout(io.StringIO()):
        sm,d=reprice(1024,[4,sig],'sign')
    return [[sm[c],F(0)]+[v*v for v in a[2:]] for c,a in enumerate(d)]
def original(rows,sig,col,early=None):
    for s,z in enumerate((front(sig) if early is None else early)[col]):
        append(rows,'P',sp(cuts[s],cuts[s+1]),z)
    h=[2]+[1<<e for e in [18,21,24,28,32]]+[bound[-1]]
    for l,u,v in zip(h,h[1:],fees):append(rows,'A',sp(l,u),v*v)
    append(rows,'B',sp(1<<21,bound[-1]),b*b)
    assert b==F('.0002931')
@lru_cache(None)
def band(sig,col,b0):
    c=[0,1,0,2][col]
    rec=root/f'match{sig}_{c}'
    lines=rec.with_suffix('.txt').read_text().splitlines()
    z=(root/(rec.name+'_check.txt')).read_text().splitlines()
    assert z[-1].endswith(' PASS')
    i,=[i for i,v in enumerate(lines) if v.startswith(f'match J b0 c fee18 schur12 256 {b0} {c} ')]
    fee,high=map(int,lines[i].split()[-2:])
    B=list(map(int,lines[i+2].split()[1:]))
    plan=list(map(int,lines[i+3].split()[1:]))
    low,strips,late,right,fixed,h,tri=map(int,lines[i+4].split()[-7:])
    assert len(B)==len(plan) and plan==sorted(plan) and plan[-1]==56 and B[-1]==0
    assert F(high,10**12)>=schur(48) and right==1
    assert sqrtup(F(base(256)[plan[0]-20],Z))<=F(low,10**12)
    terms=[]
    for k in range(144,385):
        t=next(y for y0,y in zip(B,plan) if 8*y0>k or y0==48)
        opts=[]
        for s in range(5,min(9,t//4)+1):
            l=t-4*s
            opts.extend((ceil(grid(256,s)[k][l]*Z),cells(256,s)[k][l]))
            if k>8*b0:opts.append(new(256,s,c)[k][l])
        v=min(opts)
        assert v>0
        u=tuple(i for i in range(1,31) if (i+17)*8<k+1 and (i+18)*8>k-1)
        assert 1<=len(u)<=2
        terms.append((u,v))
    line,=[v.split() for v in z if v.startswith(f'row 256 {b0} ')]
    assert int(line[4])==fee and int(line[6])==sum(t for _,t in terms)
    assert F(h+50,10**12)>=sqrtup(F(int(line[6]),Z)+F(high,10**12)**2)
    # matchaudit independently bounds fixed by (fixed+1)/1e12. Keep its
    # low portion as an independent square using the actual root lower endpoint.
    low2=F(base(256)[plan[0]-20],Z)
    rest=F(fixed+1,10**12)-sqrtup(low2)+F(1,10**24)+F(fee,10**18)
    return terms,low2,rest,high
@lru_cache(None)
def Hvec(mode):
    d=data(32,2,True)
    assert len(d[304])==52
    assert mode in (1,2,3)
    if mode==1:rules=[(304,0),(400,0)]+[(l,e-1) for l,e in parts if l>=480]
    elif mode==2:rules=parts
    else:rules=[(220,0)]+parts[1:]
    a=[sum(d[l][i]*2**e for l,e in rules) for i in range(52)]
    return (a,F(117,1<<27)+F(1,1<<18)) if mode!=3 else (a,F(117,1<<22)+F(1,1<<14))
def rows_for(sig,col,b0,mode=0,late=None,early=None):
    rows=defaultdict(F);original(rows,sig,col,early)
    vals,low2,rest,high=band(sig,col,b0)
    append(rows,'R',(0,),low2)
    for u,v in vals:append(rows,'R',u,F(v,Z))
    if late is not None:
        assert late<=high
        high=late
    append(rows,'R',(31,),F(high,10**12)**2)
    if mode:
        a,later=Hvec(mode)
        for j,w in enumerate(a):
            append(rows,'H',sp(ranges[j],ranges[j+1]),w*w)
        rest+=later
    return rows,rest+A+F('.000369633')+F('.000652790895')+F('.000192225784')

def pivots(rows,cycles=80):
    # Untrusted coordinate ascent. Each row may be split over its support.
    z=defaultdict(float)
    allocations={}
    roles=sorted({d for d,g in rows})
    for (d,g),w in rows.items():
        v=[float(w)/len(g)]*len(g)
        for i,x in zip(g,v):z[d,i]+=x
        if len(g)>1:allocations[d,g]=v
    for _ in range(cycles):
        for (d,g),v in allocations.items():
            for i,x in zip(g,v):z[d,i]=max(0,z[d,i]-x)
            c=[sum(sqrt(z[e,i]) for e in roles if e!=d)**2+1e-45 for i in g]
            p=[z[d,i] for i in g]
            active=list(range(len(g)))
            S=float(rows[d,g])
            while True:
                lam=(S+sum(p[j] for j in active))/sum(c[j] for j in active)
                u=[j for j in active if p[j]<lam*c[j]]
                if not u:break
                if len(active)==len(u):break
                active=u
            for j,i in enumerate(g):
                v[j]=max(0,lam*c[j]-p[j]);z[d,i]+=v[j]
    return {(d,i):1+int(10**24*sqrt(z[d,i])) for d,g in rows for i in g}

def cert(rows,P):
    # Only this exact check and the input tables are used in the bound.
    assert set(P)=={(d,i) for d,g in rows for i in g}
    assert all(type(x)==int and x>0 for x in P.values())
    price={}
    for i in range(size):
        V=[d for d,j in P if j==i]
        if not V:continue
        w=sum(P[d,i] for d in V)
        for d in V:price[d,i]=F(w,P[d,i])
        assert sum(1/price[d,i] for d in V)==1
    return sum(y*max(price[d,i] for i in g) for (d,g),y in rows.items())

def estimate(rows):
    old=sum(sqrtup(sum(v for (k,_),v in rows.items() if d==k)) for d in sorted(set(d for d,s in rows)))
    p=pivots(rows)
    val=sqrtup(cert(rows,p))
    return val,old,p

def solve(sig,mode,late,detail=True,early=None):
    print('sig mode late',sig,mode,late)
    out=[]
    for col,b0 in enumerate((22,20,22,22)):
        rows,rest=rows_for(sig,col,b0,mode,late,early)
        newprice,old,piv=estimate(rows)
        M=10**12
        print('col b0 1e12 outside sum_joint sum_triangle free',
             col,b0,ceil(rest*M),ceil(newprice*M),ceil(old*M),int((F(1,5)-newprice-rest)*M),flush=True)
        out.append((F(1,5)-newprice-rest,piv))
        if detail:
            for d in sorted(set(d for d,i in piv)):
                print('weights',col,d,*(piv.get((d,i),0) for i in range(size)))
    return out
if __name__=='__main__':
    sig=int(sys.argv[1])
    late=None
    if len(sys.argv)>2:
        from lateflat import audit
        late=audit(256,768,48,sys.argv[2])
    for mode in (0,1,2,3):solve(sig,mode,late)
