"""Here after bash code/nativesift.sh 15 2 and copying the csv: python3 -I -B -S code/nativecheck.py"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,ceil,isqrt
from collections import defaultdict
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spread import fk
root=Path('code/receipts')
def sr(x):
    y=isqrt((x.numerator<<352)//x.denominator)
    return F(y+int(F(y*y,1<<352)<x),1<<176)
S=1<<150
def rows(r,u):
    a,*b=csv.reader(open(root/f'nativesift_{r}_{u}.csv'))
    assert a==['R','u','p','price(2^-150)']
    out={}
    for x,y,p,z in (map(int,row) for row in b):
        assert x==r and y==u and z>0 and p not in out
        out[p]=F(z,S)
    assert sorted(out)==list(fk.primes_upto(97))[1:]
    return out
def norm(r,u,echo=True):
    t=rows(r,u)
    z=[sr(sum(v for p,v in t.items() if (p<=31)==q)) for q in (True,False)]
    full=[x+y for x,y in zip(z,(F('.000356423'),F('.003825075')))]
    if echo:print('sieve and native x1e15',r,u,*(ceil(v*10**15) for v in z+full))
    return full

# Lower approximation to the identical real recurrence using all powers and
# the exact periodic geometric tail in the residue. No fixed point iteration.
def test():
    r=15;u=2;fee=rows(r,u)
    E=1<<132;ct=0
    for lo,hi,n in ((3,31,54*u),(37,97,52*u)):
        W={(0,1):E}
        T={(i,a):0 for i in range(n+1) for a in range(r)}
        for a in range(r):
            T[0,a]=E*sum(gcd(2*C*a+1,r)==1 for C in range(1,128 if lo==3 else 2,2))
        maxgap=F(0)
        for p in fk.primes_upto(hi)[1:]:
            b=(p**u).bit_length()
            m=max(2,(n+b-1)//b)
            cycle=[pow(p,m,r)]
            while cycle[-1]*p%r!=cycle[0]:
                cycle.append(cycle[-1]*p%r);assert len(cycle)<=r
            d=len(cycle)
            g=[(k,pow(p,k,r),F(p**k)*(1 if k<m else (1-F(1,p**d)))) for k in range(1,m+d)]
            assert sum(F(1,w) for k,x,w in g)==F(1,p-1)
            I=F(4,3) if p<=31 else F(2)
            WW=defaultdict(int,W)
            for (i,a),v in W.items():
                if not v:continue
                for k,x,w in g:
                    y=I*(1-(I if k==1 else 1)/p)
                    WW[min(n,i+k*b),a*x%r]+=int((v*y)//w)
            H={}
            TT={}
            for (i,a),v in T.items():
                H[i,a]=sum(T[max(0,i-k*b),a*x%r]//w for k,x,w in g)
                TT[i,a]=v+int(H[i,a]*(1 if r%p==0 and a%p==0 else I))
            if p>=lo:
                k0=F(4,3) if p<=31 else F(1)
                z=k0*sum(v*H[n-i,a]**2 for (i,a),v in W.items())/E**3
                assert 0<z<=fee[p]
                ct+=1
                maxgap=max(maxgap,fee[p]-z)
            W,T=WW,TT
        print('exact periodic tail',lo,hi,'absolute difference x1e18 up',ceil(10**18*maxgap))
    assert ct==24
    print('prime prices',ct,'PASS')
if __name__=='__main__':
    test()
    for tag in sys.argv[1:]:
        norm(*map(int,tag.split('_')))
