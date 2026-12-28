"""Here: python3 -I -B -S code/dense.py"""
from fractions import Fraction as F
from math import prod, gcd, lcm
from itertools import product, permutations
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lowkernel import inflation

# Prove each affine inequality by a nonnegative combination of the given rows.
# Find coefficients by a phase I simplex, then check the original identity.
DIM=14
class Aff(tuple):
    def __new__(cls,x):
        if isinstance(x,cls):return x
        return tuple.__new__(cls,tuple(x) if isinstance(x,(tuple,list)) else
                             (F(x),)+(F(0),)*(DIM-1))
    def __add__(self,x):return Aff([a+b for a,b in zip(self,Aff(x),strict=True)])
    def __neg__(self):return Aff([-a for a in self])
    def __sub__(self,x):return self+-Aff(x)
    def __rsub__(self,x):return Aff(x)+-self
    def __mul__(self,x):return Aff([a*F(x) for a in self])
    def __truediv__(self,x):return self*(F(1)/F(x))
    __radd__=__add__
    __rmul__=__mul__

def positive(R,v):
    R=[Aff(1)]+list(map(Aff,R))
    n=len(R)
    v=Aff(v)
    A=[]
    for i,t in enumerate(v):
        sg=(-1 if t<0 else 1)
        A.append([sg*r[i] for r in R]+[F(i==z) for z in range(DIM)]+[sg*t])
    b=list(range(n,n+DIM))
    cost=[-sum(row[a] for row in A) for a in range(n)]+[F(0)]*DIM+[-sum(map(abs,v))]
    for stage in range(501):
        k=next((i for i,c in enumerate(cost[:-1]) if c<0),None)
        if k is None:break
        _,_,l=min((row[-1]/row[k],b[z],z) for z,row in enumerate(A) if row[k]>0)
        p=A[l][k]
        row=[x/p for x in A[l]]
        for z,s in enumerate(A):
            if z!=l and s[k]:
                A[z]=[a-s[k]*x for a,x in zip(s,row)]
        A[l]=row
        cost=[a-cost[k]*x for a,x in zip(cost,row)]
        b[l]=k
    sol=[F(0)]*n
    for i,a in zip(b,A):
        if i<n:sol[i]=a[-1]
    assert min(sol)>=0 and sum((c*r for c,r in zip(sol,R)),Aff(0))==v, (cost[-1],v)
    return sum(c!=0 for c in sol)

def exponents():
    L=262;j=1<<L;nu=(1<<34)+4096
    E=F((nu+512)*(L+1),j)
    assert E<F(1,2**219) and F(8192*(L+1),j)<E/2**20
    assert 2*F('.202')+F('.004')+F(1,11)<F('.499')
    assert 2048+37-(nu-2**34)<-101
    assert F('.71')+F('.013')/3+F('.201')<F('.92')
    assert F('.1976')*2>F('.2021') and F('.0998')+F('.097')>F('.2021')-F('.097')/2+F('.04')
    unit=[Aff([F(i==t) for t in range(DIM)]) for i in range(DIM)]
    one,R,s,e,D,l,c,h,y,f,g,a,z,f0=unit
    x=s+F('.2')
    ncnt=0
    for name,delta in [('I-free',0),('I-free',1),('I-pair',0),('I-pair',1),('II',0)]:
        I=name!='II'
        base=[e,E-e,D,e/2**20-D,l, D-l, # l = 1-lambda M
              s+2*D,F('.001')-s,R-(1-l+3*x)/2,(1-l+3*x)/2-R,
              h,F('.00084')-h,c,f,g,a,y-R/4-3*h/4,x+D-y,
              4*x-2*y-2*f-2*g+2*e-a,
              1-l+c-R+a-z]
        if I:
            base += [h/2-c,f-(R-h)/8]
        else:
            base += [c-f0,3*f+2*f0-R+h,y-h-f,y-h-2*f0,y-2*c,
                     f-F('.1976'),f0-F('.0988')]
        Cnt=1+y+g-2*x+a/2-e+delta*f-z
        Mult=f+c+y+g-2*x+a/2-e
        targets=[F(5,6)*s+2*D-h,f+y-c-x-e,F('.2021')-2*x+y]
        if I:targets+=[f-F('.0998'),f-F('.1')-s/12+e]
        def check(RR,vs):
            for i,v in enumerate(vs):
                try:yield positive(RR,v)
                except AssertionError:
                    print('FAIL',name,delta,i)
                    raise
        counts=list(check(base,targets))
        if name=='I-pair':
            base+=[z-F('.5')-y-g+2*x-a/2-delta*f+2*e]
            goals=[a-F('.2')+s/4-h/2-2*g-2*delta*f+10*e,F('.202876')-a]
            counts+=list(check(base,goals))
            if delta:counts+=list(check(base,[-one]))
            else:
                base+=[y-2*c-a]
                counts+=list(check(base,[z-F('.4')+7*s/4+10*e,F('.4')-s/2+10*e-z,
                    Cnt-F('.5')+5*s/16+10*e,z-a-F('.1981874')]))
        elif name=='II':
            counts+=list(check(base,[f+y-(R+h)/2,f+c+y-5*R/8-3*h/8,F('.002501')-a,
                     Mult-F('.1')+17*s/16-3*h/8-g-a/2+10*e,Mult-F('.0989374'),
                     Mult-c+5*s/4-h/2-g-a/2+10*e]))
            base+=[h-a,y-2*c-a,z-F('.5')-y-g+2*x-a/2+2*e]
            counts+=list(check(base,[z-F('.3')+13*s/8+10*e,F('.3')-7*s/12+10*e-z,
                    Cnt-F('.5')+5*s/16+10*e,z-F('.2983749'),Cnt-F('.4996874')]))
        else:
            base+=[h-2*c-a]
            counts+=list(check(base,[F('.2')-2*s/3+10*e-z,F('.201')-z,
                     Cnt-F('.6')+s/8-delta*f+10*e]))
            if delta:counts+=list(check(base,[Cnt-F('.69995')]))
            t=(R-h)/8
            base+=[2*x-y-t-g-a/2+2*e-f,
                   z-F('.5')-y+2*x+t-g-a/2+2*e]
            counts+=list(check(base,[F('.1')+23*s/16+10*e-f,z-F('.2')+29*s/16+10*e,z-F('.1981874')]))
        print(name,delta,'rational certificates',len(counts),'max nonzero',max(counts))
        ncnt+=len(counts)
    assert F('.1981874')-F('.00168')>F('.1965') and F('.2983749')-F('.00168')>F('.29669')
    print('certificates',ncnt)


def counts():
    # Artificial six-point tables. Use F in the two inequalities of (984)
    # as a free positive rational number, without an asymptotic payment.
    r=[105]*3+[315]*3
    q=11;C=[57,59,61,33,35,37];X=2**17
    D=[q*t for t in r]
    rows=range(len(r))
    assert all(X<2*C[i]*D[i]+1<=2*X for i in rows)
    ds=[[d for d in range(1,R+1) if R%d==0] for R in r]
    z=[inflation(t)/d for t,d in zip(r,D)]
    def log(y):
        k=y.numerator.bit_length()-y.denominator.bit_length()
        return k-(y<2**k)
    counts=Counter()
    for case in range(4):
        b=[{d:F(7+(i+d)%7,7) for d in ds[i]} for i in rows]
        marks=[{d:(C[i].bit_length(),log(inflation(r[i])),log(b[i][d]),
                   i%2 if case%2 and d%3 else 0) for d in ds[i]} for i in rows]
        channel={(i,d):[v for v in rows if marks[v].get(d)==marks[i][d]]
            for i in rows for d in ds[i]}
        @lru_cache(None)
        def check(i,mask):
            a=[]
            for d in ds[i]:
                peers=[t for t in channel[i,d] if mask>>t&1]
                left=F(d*len(peers),X)
                right=F(sum(D[i]==D[t] for t in peers),q*C[i])
                th=F(([49,41,26,75,55,23],[12,34,42,74,55,22],
                    [49,46,30,66,46,41],[42,38,19,73,52,13])[case][i],10000)
                if min(left,right)>th:return ()
                a.append((d,left<=th,th))
            return tuple(a)
        @lru_cache(None)
        def verify(cuts):
            cell=defaultdict(F);left=defaultdict(F);right=defaultdict(F)
            target=0;L=0;R=0
            for i,T in cuts:
                for d,isleft,th in T:
                    m=marks[i][d]
                    val=z[i]*b[i][d]
                    cell[d]+=val
                    if isleft:left[d,m]+=val;L+=d*val*val*th*X/d
                    else:right[d,m,D[i]]+=val;R+=val*val*th*X
                    target+=val*val*th*X
            both=defaultdict(F)
            for (d,m,D0),t in right.items():both[d,m]+=t
            assert sum(d*t*t for (d,m),t in left.items())<=32*L
            assert sum(d*t*t for (d,m),t in both.items())<=64*R
            P=max(len({marks[i][d] for i in rows if d in marks[i]}) for d in cell)
            assert sum(d*t*t for d,t in cell.items())<=128*P*target
            counts['mixed charges']+=bool(L and R)
            counts['checked prefixes']+=1
        sets=set()
        for order in permutations(rows):
            mask=63;cuts=set()
            while True:
                for i in order:
                    if mask>>i&1 and (v:=check(i,mask)):
                        cuts.add((i,v))
                        counts['later']+=not check(i,63)
                        mask^=1<<i
                        verify(frozenset(cuts))
                        break
                else:break
            counts['orders']+=1
            sets.add(mask)
        assert len(sets)==1
        print('case',case,'left',sets.pop())
    print('dynamic',sorted(counts.items()))
    assert counts['later'] and counts['mixed charges']

def pack():
    # Enumerate the exact best prefix among all admissible divisors.
    ps=[3,5,7,11,13,17]
    ex=[17,11,7,6,5,5]
    divs=[]
    for t in product(*(range(a+1) for a in ex)):
        n=prod(p**k for p,k in zip(ps,t))
        divs.append((n,t,prod(k+1 for k in t)))
    divs.sort()
    lim=divs[-1][0]
    table=[(n**11,t,r) for n,t,r in divs if n**11<=lim]
    peak=F(1)
    nontriv=0
    for n,t,r in divs:
        best=1
        for c,v,w in table:
            if c>n:break
            if w>best and all(a<=b for a,b in zip(v,t)):best=w
        nontriv+=best>1
        peak=max(peak,F(r,best**11))
    assert peak<=2**11
    print('packing',len(divs),'nontrivial',nontriv,'max tau/tau(t)^11',peak)
if __name__=='__main__':
    exponents()
    counts()
    pack()
