"""Here: python3 -I -B -S code/degreeaudit.py | cmp - code/receipts/degreeaudit.txt"""
from fractions import Fraction as F
from math import gcd,lcm,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import R,fk,root,I,divisors
from logread import log2
def sample():
    # Compute the ordered-pair formula by direct modular tests, keeping the same floors.
    V=[]
    n=rare=0
    for p in range(10000003,10500001,4):
        if not fk.is_inert(p):continue
        n+=1;M=p//2
        used=False
        for u in divisors(M):
            if u**6<=1<<23:continue
            if pow(9,M//u,p)!=1 or pow(25,M//u,p)!=1:continue
            d=M//u;L={};a=1
            for l,v in sorted(fk.factorize(d).items()):
                L[l]=a;a*=l**v
            V.append((p,u,(1<<55)//p,L))
            used=True
        rare+=used
    y=[0,0];x=[0,0]
    for p,u,m,A in V:
        for i in (0,1):x[i]+=u*(m+i)
        for q,v,s,B in V:
            for l in A.keys()&B.keys():
                f=I(lcm(A[l],B[l]))*gcd(A[l],B[l])*59049**2*(1<<32)
                assert f.denominator==1
                for i in (0,1):y[i]+=u*v*(m+i)*(s+i)*int(f)
    keys=[a*l for p,u,m,L in V for l in L for a in divisors(L[l])]
    S=[23,n,rare,len(V),len(keys),len(set(keys)),*x,*y]
    assert S==list(map(int,(R/'degreeprofile_0_1_10500000.txt').read_text().split()))
    print('sample direct F and L2 PASS',*S[:6])
def table(a,b):
    def rows(name):
        return [list(map(int,z.split())) for z in (R/f'{name}_{a}_{b}_0.txt').read_text().splitlines()]
    for row,other,early in zip(rows('degreeprofile'),rows('dualrows'),heads(a,b),strict=True):
        j,n,c,count,key,dist,lo,hi,v,w=row
        i,m,*z=other
        assert i==j and m==n and 0<lo<hi and 0<v<w
        assert early[:2]==(j,n) and c==early[4] and 0<c<=count
        assert count==z[1]+z[5] and lo==z[2]+z[6] and hi==z[3]+z[7]
        assert 0<dist<=key and z[9]>=count
        # b0<=1.41 X^(2/3+1/32)/(256 V^2), b1<=2 X^(3/4)/(2560 V^3).
        assert (256*(F('.693')*j)**2/F('1.41'))**32>1<<(9*j)
        assert (2560*(F('.693')*j)**3/2)**3>1<<j
        X=1<<j
        def data(side):
            E=F(row[6+side],X<<32)
            R0=F(row[8+side],59049**2*(X*X<<96))
            N=root(R0,2)[side]
            Y=F(z[10+side],X<<52)
            P=F(4,3)*E+2*N
            K=F(10*X,X-1)*(P+F('1.664')*Y)
            V=j*log2()[side]
            return E,N,P,Y,K,V*V*E/F('.0025'),V*V*Y/F('.006')
        l=data(0);r=data(1)
        assert all(0<x<y for x,y in zip(l,r))
        print(j,n,c,count,key,dist,z[9],*(q for u,t in zip(l,r) for q in (int(u*10**12),ceil(t*10**12))))
        yield n,c,count,key,dist,z[9]
def heads(a,b):
    return [tuple(map(int,row.split()[1:])) for row in (R/f'earlysquare_{a}_{b}_0.txt').read_text().splitlines() if row.startswith('window ')]
if __name__=='__main__':
    sample()
    if 'sample' not in sys.argv:
        print('j n c terms keys distinct Yterms F L B Y K Fscore Yscore lo-hi x1e12')
        data=list(table(0,32))
        if 'part' not in sys.argv:data+=list(table(32,256))
        s=list(map(sum,zip(*data)))
        if 'part' not in sys.argv:assert len(data)==16 and s[:2]==[10575634156,683352]
        print('PASS',len(data),*s)
