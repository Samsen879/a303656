"""Here: python3 -I -B -S code/twosides.py 288 40 6 4
Two separate order thresholds in the pair kernel. See the accompanying note.
"""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import ceil,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from edgeweight import bins,top,finer as u,step,mass,small,minus,delta,loglo
from tranches import split,S as old
from capacity import pow2_hi

@lru_cache(None)
def negative(a,b):
    k,r=divmod(a,b)
    assert k<=0
    return pow2_hi(r,b)/(1<<(-k))
S=2**168
L=768*u
def geom(T,p,b):
    H=[top(T[0],p-1)]
    for i in range(1,len(T)):
        j=max(0,i-b)
        H.append(top(T[j]+H[j],p))
    return H
def marginal(T,p,b):
    # sum over the second exponent at the small primes, after Cauchy
    # local series is 1 + I (2x+x^2+(1+x)/(p-1)), x=z/(p-z)
    a=geom(T,p,b); c=geom(a,p,b)
    q,r=(4,3) if p<=31 else (2,1)
    return [t+top(q*((2*h+k)*(p-1)+t+h),r*(p-1)) for t,h,k in zip(T,a,c)]
def weights(y):
    if not y:return [S]*64
    assert 3<=y<=15
    data=Path(__file__).resolve().parent/'receipts/linecount.txt'
    rows=[list(map(int,r.split())) for r in data.read_text().splitlines()[1:]]
    assert [r[0] for r in rows]==list(range(64))
    assert all(len(row)==15 and all(10**9>=v>=w>0 for v,w in zip(row[2:],row[3:])) for row in rows)
    return [top(S*row[y-1],10**9) for row in rows]

def sieved(steps,y,size=L):
    # Sum over the second support after Cauchy, retaining alpha(S)*alpha(T).
    a=weights(y)
    W=[[v]+[0]*size for v in a]
    for i,(b,w,p,j) in enumerate(steps[:6]):
        assert p==[3,5,7,11,13,17][i] and j
        m=1<<i
        for r in range(64):
            if r&m:continue
            x,z=W[r],W[r+m]
            h=geom(x,p,b);k=geom(z,p,b);g=geom(k,p,b)
            W[r]=[v+top(4*w,3*(p-1)) for v,w in zip(x,z)]
            W[r+m]=[top(4*((v+w+t)*(p-1)+w),3*(p-1)) for v,w,t in zip(h,k,g)]
    out=[top(sum(v*w for v,w in zip(a,col)),S) for col in zip(*W)]
    assert all(v>=w>=0 for v,w in zip(out,out[1:]))
    return out

endbit=80
def records(cut=31,y=0):
    steps=list(bins())
    V=[S]+[0]*L
    W=sieved(steps,y) if y else V.copy()
    off=6 if y else 0
    while steps[off][2]<=cut:
        b,w,p,single=steps[off];assert single
        W=marginal(W,p,b);off+=1
    for k,a,r,single in steps[off:]:
        x=F(2,r) if single else 2*a
        y=F(1,r)+(0 if single else a)
        step(k,x,y,V)
        step(k,x,y,W)
    for k in range(small*u+1,endbit*u+1):
        # The endpoint of a cumulative bound is not in the permanent update.
        X=V.copy();Y=W.copy()
        for A,B,end in [(X,Y,True),(V,W,False)]:
            x=2*mass(k,1,end)
            y=F(1,1<<small)+x/2
            step(k,x,y,A);step(k,x,y,B)
        H=geom(X,1<<small,k)
        P=[v+h for v,h in zip(X,H)]
        assert all(i>=j for t in (P,Y) for i,j in zip(t,t[1:]))
        yield k,P,Y
def topp(k):
    assert 18*u<k<=endbit*u
    t=delta(k-1,2)-(0 if k==endbit*u else delta(k,2))
    t+=(minus(4*(k-1))-minus(4*k)+F(1,(1<<80)*(1<<((k-1)//u))))*u/((k-1)*loglo(2))
    assert t>0
    return F(ceil(t*S),S)
def powers(m):
    w=(m-1)*u
    a=pow2_hi(1,w)
    M=[S]
    for i in range(L):
        M.append(top(M[-1]*a.numerator,a.denominator))
    return M

def norm2prime(M,T,D,b):
    # exact evaluation on the upper distributions (one S per distribution).
    # each returned value has denominator S^7.
    R=[0]*(L+1)
    R[-1]=T[-1]*M[-1]
    for i in reversed(range(L)):
        R[i]=R[i+1]+(T[i]-T[i+1])*M[i]
    W=[(a-d)*x*x for a,d,x in zip(D,D[1:]+[0],M)]
    return [v*v for v in R],W

def linear(R,W,M,s,m):
    # E[1_{d+v >= s} 2^((d+v-s)/((m-1)*u))] squared on v only
    assert 0<s<L
    f=sum(w*v for w,v in zip(W,R[s:0:-1]))+sum(W[s:])*R[0]
    return F(f,S**7)*negative(-2*s,(m-1)*u)

def grid(rec,J,m,Y):
    M=powers(m)
    fees={}
    for b,V,W in rec:
        H,Z=norm2prime(M,V,W,b)
        cost=topp(b)
        end=top(b,u)
        if end not in fees:fees[end]=[0]*len(Y)
        for iy,y in enumerate(Y):
            s=(J-1-y)*u-b
            assert int(s)==s
            x=linear(H,Z,M,int(s),m)
            v=pow2_hi(y.numerator,y.denominator)
            value=x*cost*(v+1)**2/4
            fees[end][iy]+=top(value.numerator*10**28,value.denominator)
    return fees

def main(J,m,y=6,step=1):
    Y=[F(k,step) for k in range(max(3,y)*step,max(14,y)*step+1)]
    a=grid(records(y=y),J,m,Y)
    print('J,m,y',J,m,y,'square units 1e-28',*Y)
    for i in a:print(i,*a[i])
    for l,h in [(19,24),(25,28),(29,32),(33,40),(41,48),(49,64),(65,80)]:
        print('range',l,h,*(1+isqrt(sum(a[b][k] for b in range(l,h+1))//10**10) for k in range(len(Y))))
if __name__=='__main__':
    main(*map(int,sys.argv[1:]))
