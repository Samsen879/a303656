"""Here: python3 -I -B -S code/sharprowaudit.py | cmp - code/receipts/sharprowaudit.txt"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import isqrt,prod,factorial,ceil,gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk

def primes(n):
    p=bytearray(b'\1')*(n+1)
    p[0]=p[1]=0
    for d in range(2,isqrt(n)+1):
        if p[d]:p[d*d::d]=bytes(n//d-d+1)
    return p
P=primes(181)
ell=[n for n in range(3,182,2) if P[n]]
assert ell==fk.primes_upto(181)[1:]
S=10**16
R=10**48
# Alternate Taylor bounds, independent of the search.
def tay(m):return sum(F((-1)**i,16**i*factorial(i)) for i in range(m+1))
a=ceil(R*tay(28));b=int(R*tay(27))
U=[R];L=[R]
for j in range(8192):
    U.append((U[-1]*a-1)//R+1);L.append((L[-1]*b)//R)
def audit():
    rows=Path('code/receipts/sharprow-index.txt').read_text().splitlines()
    assert len(rows)==8193
    k=[];types=Counter()
    for i,line in enumerate(rows):
        j,r,w,b=map(int,line.split())
        assert j==i and -2<=r<=40 and (not k or 0<b<=k[-1])
        if r<0:
            x=F(R+U[j],2*R) if r==-1 else F(64,16+j)
            types['base']+=1
        else:
            p=ell[:r]
            h=prod((1-F(3*l+2,9*l*l) for l in p if l<=31),start=F(1))
            H=prod((F(23,9) if l<=31 else F(2) for l in p),start=F(1))
            if w==0:
                assert r
                x=h*prod(1-F(1,l) for l in p)/2+(H+F(p[-1]+2,4))*F(U[j],R)
                types['periodic']+=1
            else:
                assert 0<w and 2*w<=j and U[w]*max([8]+p)<R
                x=h*16/(w+8)+F(U[j-w],R)+H*F(U[j-2*w],R)
                types['sieve']+=1
        assert x<=F(b,S),(j,r,w,b,x)
        k.append(b)
    print("kernel",len(k),sorted(types.items()))
    return k

def compose(k):
    B={n:prod((F(4*l if n%(l*l)==0 else 6*l,9*(l-1))
         for l in ell[:10] if n%l==0),start=F(1)) for n in range(1,50,2)}
    C,A=F(197,500),F(22,25)
    idx={n:next(i for i,y in enumerate(U) if y*n<=R) for n in B}
    assert all((i==0 and n==1) or L[i-1]*n>R for n,i in idx.items())
    Z=idx[49]
    assert Z<=64
    weights=Counter()
    for n,m in B.items():weights[idx[n]]+=m/n
    weights[Z]+=(49*C+A-sum(B.values()))/49
    assert max(weights.values())>=1 and min(weights.values())>=0
    H=prod(x.denominator for x in weights.values())
    wt=[(n,int(x*H)) for n,x in weights.items()]
    cap=[(44,1211),(50,1208),(60,1190),(70,1133),(80,1084),(96,1045),
        (112,997),(128,962),(144,934),(160,912),(192,894),(224,867),
        (256,848),(320,833),(512,815)]
    last=8;peak=F()
    for stop,b in cap:
        for i in range(16*last,16*stop):
            z=F(sum(k[i-t]*x for t,x in wt),H)
            z+=C*sum(k[i//2:i+2-Z])/16
            z+=F(17,1000)*((C+A)*k[i//2]+C*sum(k[i//2:i+1])/16)
            assert 2*z*1000<S*b,(stop,i,z)
            peak=max(peak,z)
        last=stop
    print("integrals",16*(last-8),"ceil peak x1e10",ceil(2*peak*10**10/S))
    total=F();last=0;H=176
    for x,y in [(8,1223)]+cap[:-1]+[(None,815)]:
        t=F(H,H+last);s=F(H,H+x) if x else F()
        total+=F(y,1000)*(t-s+(t*t-s*s)/H)
        last=x
    assert total<F(973,1000)
    print("integral x1e15",ceil(total*10**15))
def concrete(k):
    M=8500;limit=151;P=primes(2*M*limit+1)
    N=3**20
    V=[0]*M;I=[0]*M
    for n in range(1,M,2):V[n]=N;I[n]=N
    for l in range(3,M,2):
        if not P[l]:continue
        for n in range(l,M,2*l):
            if l<=31:
                V[n]=V[n]*2//3
                if n%(l*l)==0:V[n]=V[n]*2//3
                I[n]=I[n]*4//3
            else:I[n]*=2
    prodv=[0]*M
    for i in range(1,M,2):
        for j in range(1,(M-1)//i+1,2):prodv[i*j]+=V[i]*V[j]
    assert all(prodv[n]>=I[n]*N for n in range(1,M,2))
    cut=[0]*M
    for n in range(1,M,2):cut[n]=max(i for i in range(160) if L[i]*n>=R)
    ntest=0
    for b in range(1,limit+1,2):
        f=sum(gcd(b,t)==1 for t in range(1,b+1))
        a=h=0
        for n in range(1,M,2):
            if P[2*b*n+1]:
                a+=V[n];h+=I[n]
            assert a*S*f<=k[cut[n]]*b*n*N
            assert h*1000*f<=1223*b*n*N
            ntest+=1
    print("convolution",M//2,"two weighted counts",ntest,"PASS")
if __name__=="__main__":
    k=audit();compose(k);concrete(k)
