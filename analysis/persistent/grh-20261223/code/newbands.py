"""Here: python3 -I -B -S code/newbands.py
Directed bounds for the unchanged masks of UNIONBANDS with harmonic prime prices.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from math import prod,ceil,floor
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unionbands import ln,ln1,power,high,mass,mcoef,ceilroot,euler
from bandprice import geo,rate,ex,loghi,loglo,fk
from complement import ehi
from refill import E,L,term
path=Path(__file__).resolve().parent/'receipts'
mu=F('.3691')
def common():
    # Savings for top at most 31, and the odd totient tail.
    K=F(4,3)**10
    assert K<18 and (F(290,289)**10/F(3,4))**25<2**16
    assert 80*K*289**10*10**24<2**184
    u=prod(1+F(1,p*(p-1)) for p in fk.primes_upto(10000)[1:])*ehi(F(1,10000))
    assert u<F('1.296')
    for y,t,chi in [(19,1,F('.64804')),(11,2,F('.3286'))]:
        assert F('.648')/t+(F('1.36')*(1+y*ln1/2)+F(8,3))/2**y<chi
    assert (F('1.36')*(1+10*ln1)+4)/2**20<F('.00002')
    assert F(25,2**43)<1
    assert (F('.506')+F(1,2**200))*2<F('1.013')
    assert 2*F('3.141')*(164*ln1+loghi(320))/(288*ln)<F('3.8')
    assert F('3.141')*(F(3,4)+loghi(960)/199)<F('2.47')
    print('constants x1e8',ceil(10**8*u),'PASS')
def rawrows():
    # Replay every rational choice in the raw rows; no floating optimization here.
    A={}
    for s in open(path/'refill.txt'):
        if not s.startswith('raw '):continue
        v,k,val,*plan=map(int,s.split()[1:])
        assert v in (160,480) and 16<=k<=46 and len(plan)==23
        e=F(k,100)
        u=F('.242')*(e+(F('4.2') if e*v>=32 else F(7))/v)
        total=4*u
        for i,b in enumerate(plan,2):
            if b==-1:
                assert i<24
                w=2**i*min(u,F('.242')*((1-2*e)/(i-1)+F(7,v)))
            else:
                assert 0<=b<=70
                w=term(e,v,i,b)
            assert w>0
            total+=w
        assert ceil(total*10**5)==val and (v,k) not in A
        A[v,k]=F(val,10**5)
    assert len(A)==62
    return A
def rows(A,v):
    out={}
    for k in range(16,47):
        e=F(k,100)
        a=(1-(F(1,2)-e)/(3-e))*v
        assert a>=160
        x=A[480 if a>=480 else 160,k]
        out[k]=min(x,out.get(k-1,x))
    return out
def dualtail(v,y,m,t,e):
    h,r=rate(v,e)
    assert r>0
    if h<=0:return geo(F(t,m))/2**(y*t)
    if r==F(1,m):return min(geo(F(t,m))/2**(y*t),ex(-h*t)*geo(t*r))
    # Lower rays for each of the two logs. Use the more expensive threshold
    # in each part, split near intersection or truncate the split point at 1800.
    z=(h-y*ln)/(ln*(F(1,m)-r))
    j=min(1800,max(0,ceil(z)))
    seq=[(y*ln,F(1,m)),(h,r)]
    if r<F(1,m):seq.reverse()
    lo,a=seq[0];hi,b=seq[1]
    assert a<=b
    # Finite geometric sum, subtract an explicitly rounded-down endpoint.
    def exp_hi(x):
        assert x>=0
        return high(ex(-min(F(52),x)))
    # The first ratio is at most exp(-t*a*ln); use the upper geometric
    # factor and subtract a lower bound on the power.
    r0=F(0) if t*a*j>80 else 1/ehi(t*a*j*ln1)
    tail0=exp_hi(t*lo)*geo(t*a)*(1-r0)
    tail1=exp_hi(t*(hi+b*j*ln))*geo(t*b)
    s=geo(F(t,m))/2**(y*t)
    return high(min(s,tail0+tail1,exp_hi(t*h)*geo(t*r)))
def medium(A,i):
    v,y,m,z,chi=(532,19,49,F(1),F('.64804')) if i==0 else (199,11,66,F('.571'),F('.3286'))
    assert v<=(768 if not i else 288)*ln
    t=1+i
    R=rows(A,v)
    prev=F(0);S=geo(F(t,m))/2**(y*t)
    bound=F(0)
    for k in range(46,15,-1):
        w=R[k];assert w>=prev
        bound+=(w-prev)*S
        prev=w
        S=dualtail(v,y,m,t,F(k,100))
    cost=5*mu*chi*z*bound
    return high(cost)
def large(i):
    if i==0:v,z,R,sig,M,be=532,F(1),5,F('.065'),36,F('.18')
    else:v,z,R,sig,M,be=199,F('.571'),2,F('.015'),F('7.9'),F('.25')
    h,r=rate(v,F('.16'))
    assert h>20*ln1
    w=F(1,R)
    a=1+i-(2-sig)*w
    assert a>=F(1,2) and a*r>w*sig
    t=w*(M+sig*v)-a*h+(1-w)*loghi(F('.507')/v)
    p=z*(F('.648')/a+F('.00002'))*ex(t)*geo(a*r-sig*w)
    d=2-i-(1+sig)*w
    n=(1-w)/2-sig*w-d*be
    assert n>0 and d>0
    b=z*max(1,1/(2*d))*ex(w*M+(1-w)*loghi(F('2.47'))-n*v)*geo(n)
    return high(5*p),high(5*b)
def short(A,j,k):
    if (j-k-1)*ln<160:return None
    for a in range(46,15,-1):
        e=F(a,100)
        if (2-e)*(k+1)*ln1+loghi(60*j*ln1)<=(F(1,2)-e)*j*ln:
            return 2*mu*A[a]*F(1<<k,(1<<k)-1)
    return None
def early(A):
    r=[F()]*2;c=[0]*2;w=F()
    B=rows(A,199)
    # In this application the support bound uses log(X/y_k)>=160.
    assert B=={k:min(A[160,a] for a in range(16,k+1)) for k in range(16,47)}
    for j in range(288,540):
        t=21 if j<336 else 24 if j<390 else 28 if j<444 else 32
        e=F('1.013')*F('.64804')/(j*ln*2**50)+F('3.8')*power(50+t-j//2)
        w+=high(ceilroot(e*e*mcoef(j,2,1598),3))
        for k in range(t,64):
            z=F(1<<k,(1<<k)-1)
            d=F('1.013')*z/(j*ln)+F('3.8')*power(2*k+2-j//2)
            p=short(B,j,k)
            x=ceilroot(d**3*mcoef(j-k-1,4,2403)*power(k+1),4)
            i=int(p is None or x<p)
            c[i]+=1
            r[i]+=high(mass(k)*(x if i else p))
    f=5*F('1.142')
    print('early pieces x1e12',*[ceil(u*f*10**12) for u in r+[w]],'cells',*c)
    return high(f*(w+sum(r)))
@lru_cache(None)
def support(a,d):
    # If D is charged by (207) or (208), it has z_D>=1. Hence
    # max v_p(D) >= 1+tau for the least tau below.
    tau=1
    while (1<<((a+1)*tau))<=50000*a*(a+1):tau+=1
    m=d+tau;b=m.bit_length()-1
    C=F(2**(b+1)-m,2**b*(b+1)*(b+2))+F(1,b+2)
    W=1-F(tau,tau+1)**d
    return C+W
def support_price():
    L=19;n=1<<L
    d=bytearray(n)
    for p in fk.primes_upto(n)[1:]:
        for u in range(p,n,p):d[u]+=1
        for u in range(p*p,n,p*p):d[u]=100
    # Exclude non-squarefree numbers; all others have recorded omega.
    A=Counter();q=10**15;num=0
    for m in range(3,n,2):
        if d[m]>=100:continue
        a=m.bit_length()-1
        assert 0<d[m]<a+1
        A[a,d[m]]+=(q+m-1)//m;num+=1
    u=sum(F(v,q*a*(a+1))*support(a,b) for (a,b),v in A.items())
    t=ln1/L
    print('support #rad, finite, tail, 1e-12',num,ceil(u*10**12),ceil(t*10**12),ceil((u+t)*10**12/5000))
    return high((u+t)/5000)
def main():
    common();euler()
    A=rawrows()
    out=F(1,10**24)
    for i in (0,1):
        T=medium(A,i),*large(i)
        out+=sum(T)
        print('first',i,'x1e12',*(ceil(v*10**12) for v in T))
    out+=early(A)
    s=support_price()
    print('sums x1e12',ceil(out*10**12),ceil(s*10**12))
    total=out+s+F(216343,10**9)
    print('bill, ceiling x1e9',ceil(total*10**9))
if __name__=='__main__':main()
