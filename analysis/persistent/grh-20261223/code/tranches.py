"""Here: bash code/tranches.sh or python3 -I -B -S code/tranches.py on the committed tables"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from functools import lru_cache
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from capacity import read,pow2_hi,S,load
from compare import small,large,reference,prefix,sqhi
from moments import expbounds
from complement import loglo
caps=(1423,2639,3352,827,860,972,1114,1700,1773,2087,2792,3898,4222,10100,15152,18905,14347,11301,5468,1919,60,3,1)
levels=(18,54,52,76,84,90,98,106,120,128,140,150,158,172,173,170,164,142,60,0,0,0,0)
mult=(64,64)+(1,)*(len(levels)-2)
def split():
    B=read()
    h,rows=load("code/receipts/dyadic_ext.csv")
    tips=list(small)+[-b for b in large]
    tr=list(csv.reader(open('code/receipts/top_sums.csv')))
    assert list(map(lambda r:int(r[0]),tr))==tips
    g=[]
    for j,row in enumerate(tr):
        u=list(map(int,row[1:]))
        assert len(u)==2049
        if j in (0,len(small)):prev=[0]*len(u)
        z=[v-w for v,w in zip(u,prev)]
        assert z[-1]>=0 and all(x>=y for x,y in zip(z,z[1:]))
        if j==len(small)-1:assert u==[a for a,b in rows]
        if j==len(tips)-1:assert u==[b for a,b in rows]
        g.append(z)
        prev=u
    before=F(4*h[-2],S*240*2**240)
    assert all(F(sum(r[i] for r in g),3*S)+before==p for i,p in enumerate(B))
    g[-1]=[v+ceil(before*(3*S)) for v in g[-1]]
    return g

@lru_cache(None)
def stair(l,b):
    assert 0<=b<=l<=1987
    a=pow2_hi(min(1792,l)-b,32)
    if l>1792:a*=F(l,1792)**38
    return a

@lru_cache(None)
def end(b):
    ln=loglo(2)
    assert 1792*ln>64*19 and 1987*ln>1377
    return stair(1792,b)*(1377/(ln*1792))**38*expbounds(F(-149,2),220)[1]

def price(row,b):
    # Equivalent to positive increments. Row holds ADDENDS in numerator units.
    # Use the right endpoint of each stair interval, never subtract exact tail bounds.
    a=F()
    for j in range(b,1987):
        v=row[j]-row[j+1] if j<1986 else row[j]
        if v:a+=v*stair(j+1,b)
    return a/(3*S)+end(b)
def verify():
    g=split()
    assert len(g)==len(levels)
    out=[m*m*price(v,b) for v,b,m in zip(g,levels,mult)]
    assert len(caps)==len(out) and all(x<F(y,10**6)**2 for x,y in zip(out,caps))
    assert sum(out)<F('.033631')**2
    return out
if __name__=='__main__':
    out=verify()
    print('q_end b mult norm*1e6 remainder*1e18')
    for n,b,m,c in zip([*small,*['2^%d'%h for h in large[:-1]],'infinity'],levels,mult,out):
        print(n,b,m,ceil(sqhi(c)*10**6),ceil(m*m*end(b)*10**18))
    print('total upper',float(sqhi(sum(out))))
    assert sum(out)<F('.033631')**2
