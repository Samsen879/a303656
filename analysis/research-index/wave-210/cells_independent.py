"""Generate the signed cells independently and certify their uniform intervals."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import ceil,floor,gcd,isqrt

size=12
def poly(*cs):
    return tuple(Q(cs[i]) if i<len(cs) else Q(0) for i in range(size))
def add(a,b):
    return tuple(u+v for u,v in zip(a,b))
def scale(a,c):
    return tuple(c*u for u in a)
def mul(a,b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(size))
def series(a,k):
    assert a[0]==1
    b=add(a,poly(-1))
    out=term=poly(1)
    coeff=Q(1)
    for j in range(1,size):
        coeff=coeff*(k-j+1)/j
        term=mul(term,b)
        out=add(out,scale(term,coeff))
    return out
P=poly(1,178,1)
root=series(add(mul(P,P),poly(0,0,17600)),Q(1,2))
f=add(poly(1),scale(series(scale(add(P,root),Q(1,2)),-2),-1))
g=scale(mul(poly(0,1),add(poly(1),scale(f,-1))),-356)
assert f[9:]==(-604900434875565165700,57420663277835484346434,5266236614520914721304716)
rows=[(j,m,int(c[j])) for m,c,d in ((2,f,11),(1,g,6)) for j in range(1,d+1)]
assert all(c[j].denominator==1 for m,c,d in ((2,f,11),(1,g,6)) for j in range(1,d+1))
q=4*39480499**2-3
assert q==6234839205156001
sig=550**2
tail=6*10**36
N=16
assert sig*(sum(abs(c) for _,_,c in rows)*q**(2*N-2)+tail)<q**(2*N)
# Uniform combined Cauchy bound after scaling.
r=Q(1,1000)
u=Q(1,10**15)
assert (4*r**-12+2*r**-7)/(1-u/r)+6*10**12<tail

def cuts(low,high):
    events={Q(low),Q(high)}
    def record(num,den):
        if den and low<Q(num,den)<high:
            events.add(Q(num,den))
    for j,m,c in rows:
        record(j,m)
    for (i,m,_),(j,k,_) in combinations(rows,2):
        record(i-j,m-k)
        record(i+j,m+k)
    return sorted(events)

def eval_at(line,r):
    return line[0]+line[1]*r

def residual(lo,hi):
    at=(lo+hi)/2
    out=Counter()
    for j,m,c in rows:
        v=m*at-j
        if v>0:
            line,coeff=(-j,m),-c
        elif v<0:
            line,coeff=(j,-m),c
        else:
            continue
        key=(eval_at(line,at),0) if lo==hi else line
        out[key]+=coeff
    return sorted(((k,c) for k,c in out.items() if c),key=lambda x:eval_at(x[0],at))

def strict_gap(fixed,error):
    lo,hi=-sig*error,sig*error
    for e,c in fixed:
        a,b=Q(sig*c,q**e),Q(sig*c,(q+1)**e)
        lo+=min(a,b)
        hi+=max(a,b)
    k=floor(lo)
    assert k<lo<=hi<k+1
    return k

def exponent_one(data,lo,hi):
    a,b=data[0][0]
    if lo==hi:
        n=1/a
        if n.denominator!=1 or n<N or (lo*n).denominator!=1:
            return None
        return strict_gap([(int(x*n),c) for (x,y),c in data],Q(tail,q**(2*int(n))))
    # ell/n = A + B/n. Intersect an open interval in 1/n first.
    A,B=Q(-a,b),Q(1,b)
    left,right=sorted(((lo-A)/B,(hi-A)/B))
    if right<=0:
        return None
    first=max(N,floor(1/right)+1)
    last=None if left<=0 else ceil(1/left)-1
    n=next((i for i in range(first,first+abs(b)) if (1-a*i)%b==0),None)
    if n is None or (last is not None and n>last):
        return None
    if last is not None:
        last-=(last-n)%abs(b)
    fixed=[]
    err=Q(tail,q**(2*n))
    for (x,y),c in data:
        rate,constant=x+y*A,y*B
        if rate:
            end=n if rate>0 else last
            assert end is not None
            exponent=rate*end+constant
            assert exponent.denominator==1 and exponent>=1
            err+=Q(abs(c),q**int(exponent))
        else:
            assert constant.denominator==1 and constant>=1
            fixed.append((int(constant),c))
    return strict_gap(fixed,err)

results={}
for low in (2,3,4):
    ends=cuts(low,low+1)
    partition=list(zip(ends,ends[1:]))+[(x,x) for x in ends[1:]]
    assert len(partition)==12
    summaries=[]
    for lo,hi in partition:
        data=residual(lo,hi)
        lead,c=data[0]
        def difference_bound(line):
            end_min=min(eval_at(line,lo),eval_at(line,hi))
            if lo==hi:
                period=lo.denominator
                smallest=ceil(Q(N,period))*period
                return int(end_min*smallest)
            modulus=gcd(*map(abs,line))
            assert modulus and end_min>=0
            return max(modulus,ceil(N*end_min))
        tgap=(2-lead[0],-lead[1])
        assert min(eval_at(tgap,lo),eval_at(tgap,hi))>0
        err=Q(tail,q**difference_bound(tgap))
        for line,coeff in data[1:]:
            delta=tuple(r-s for r,s in zip(line,lead))
            k=difference_bound(delta)
            assert k>=1
            err+=Q(abs(coeff),q**k)
        assert err<abs(c)
        hit=exponent_one(data,lo,hi)
        summaries.append((str(lo),str(hi),hit))
    results[low]=sorted(h for _,_,h in summaries if h is not None)
    print("band",low,"exact cells",summaries)
assert results=={2:[-9,-1,-1,8],3:[-674059,0,0,674058],
                 4:[-29348372192,-41,-1,29348372191]}
assert cuts(4,5)==[4,Q(17,4),Q(13,3),Q(9,2),Q(14,3),Q(19,4),5]

pell=[(1,0)]
for i in range(90):
    X,Z=pell[-1]
    pell.append((39480499*X+250*2496966*Z,2496966*X+39480499*Z))
def native(i):
    z=pell[i][1]
    return 100*z**4+36*z*z+5
count=0
for n in range(1,16):
    for ell in range(4*n+1,5*n+1):
        m=native(n)*native(n+ell)
        assert isqrt(m)**2!=m
        count+=1
assert count==120
print("factor-six",count,"small original products")
