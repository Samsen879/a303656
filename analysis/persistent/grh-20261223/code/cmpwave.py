"""Here: python3 -I -B -S code/cmpwave.py 0 | cmp - code/receipts/cmpwave0.txt"""
# CMPMEAN, fixed precision 192 fractional bits. No transcendental library calls.
from pathlib import Path
import sys
from math import prod,ceil
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,expbounds,logbounds
from mainterm import root_up
W=192
S=1<<W
cut=144
def sf(a):return int(a*S)
def mul(x,y):return (x[0]*y[0]-x[1]*y[1])>>W,(x[1]*y[0]+x[0]*y[1])>>W
def powers(x,k):
    out=[(S,0)]
    for i in range(k):out.append(mul(out[-1],x))
    return out
def logunit(x): # fixed x in [0,1/3]
    t=0;v=x
    for i in range(80):
        t+=v//(2*i+1)
        v=(v*x*x)>>(2*W)
    return 2*t
l2=logunit(S//3)
def logint(p):
    k=p.bit_length()-1
    return k*l2+logunit((p-(1<<k))*S//(p+(1<<k)))
def phase(x):
    assert abs(x)<=32*S
    x=x//64
    a,b=S,0
    r,i=S,0
    for j in range(1,61):
        a,b=(-b*x)//(S*j),(a*x)//(S*j)
        r+=a;i+=b
    c=(r,i)
    for _ in range(6):
        c=mul(c,c)
    return c

# (lo,hi], alpha numerator / 100, frequency / 1000, c0,c1..4,s1..4 per million
data=[
 (2,31,0,150,[252896,347364,214542,128797,61402,85670,59130,26190,6431]),
 (31,97,0,240,[313987,335416,188943,112777,53877,154079,80375,32206,7581]),
 (97,251,4,240,[356521,316902,175476,105478,50623,182767,85945,33479,7803]),
 (251,997,4,190,[313919,334869,189322,112907,53983,152997,79838,32035,7555]),
 (997,9973,10,135,[343839,320714,180275,108239,51932,170550,82654,32559,7609]),
 (9973,65521,14,90,[386990,296832,169250,102560,49367,179544,81970,32006,7472]),
]
def grid(i):
    lo,hi,a,t,v=data[i];k=512
    h=F(1,k);r=F(t,1000);u=F(1,6)-F(a,100)
    assert u>0 and min(v)>=0 and sum(v)<1500000
    n=ceil(F(710,113)/r*k)
    assert n<40000
    z=sf(r*h);c=phase(z)
    # shift one grid point away from the peak, both half-lines
    B=ceil(h*r*sum(j*(v[j]+v[4+j]) for j in range(1,5))*S)
    ep=ceil(S*expbounds(-u*h,32)[1]);em=ceil(S*expbounds(-(1-u)*h,32)[1])
    assert max(ep,em)<=S and logbounds(2)[1]*41<F('28.42')
    best=1000000;idx=0;f=g=S;val=(S,0)
    for j in range(n):
        p=powers(val,4)
        la=v[0]*S+sum(v[d]*p[d][0] for d in range(1,5))
        lb=sum(v[4+d]*p[d][1] for d in range(1,5))
        L=la-B-(S>>70)
        m=min(L+lb-(f*2842*k*1000000+2842*k+100*j-1)//(2842*k+100*j),L-lb-g*1000000)
        assert m>0,(i,j,m/S)
        if m//S<best:best=m//S;idx=j
        val=mul(val,c)
        f=(f*ep+S-1)//S;g=(g*em+S-1)//S
    print('grid',i,n,best,idx)
def gridall():
    for i in range(len(data)):grid(i)
    print('PASS')

def fw(J):
    b=[]
    for i in range(1,J+1):
        r=F(i,3)
        f=F(1,3)/(F(1,9)+r*r)+F(2)/(1+r*r)-F(7,3)/(F(49,9)+r*r)
        assert f>0
        b.append(f*F(113,1065))
    return [F('1.0019')-sum(b)]+b
def amps(J,a,t,v):
    out=[];w=fw(J)
    assert min(w)>0
    for j in range(-4,5):
        x=(v[abs(j)],(1 if j<0 else -1)*v[4+abs(j)]) if j else (2*v[0],0)
        u=phase(-j*t*40*l2//1000)
        h,k=mul((x[0]*S//2000000,x[1]*S//2000000),u)
        out.extend((h*e.numerator//e.denominator,k*e.numerator//e.denominator) for e in w)
    return out
def downwardroot(q,p,k):
    if not p:return S
    n=(S**k)//(q**p)
    x=root_up(n,k)
    x-=int(x**k>n)
    assert x**k*q**p<=S**k<(x+1)**k*q**p
    return x
def local(p,J,a,t):
    lg=logint(p);n=0;z=1
    while z*p<=1<<cut:
        z*=p;n+=1
    assert 1<=n<=91
    r=downwardroot(p,a,100)
    w=S+p*S//(p*p-p-1)
    z=powers(phase(lg//6),J*n)
    # prefix sums of the phases with parity fixed
    co=[[0]*(n+1) for _ in range(J+1)]
    for f in range(J+1):
        d=[0,0]
        for k in range(1,n+1):
            y=z[k*f][0]
            # two endpoint terms, remaining cosines are k-2,k-4,...,-k+2
            v=d[k%2]+(S if k%2==0 else 0)
            co[f][k]=(2*p*y+(p-1)*v)//(p+1)
            d[k%2]+=2*y
    # complex partial sums of A_p(k) and top terms
    table=[];top=[]
    for j in range(-4,5):
        sh=powers(mul((r,0),phase(j*t*lg//1000)),n)
        for f in range(J+1):
            x=y=0;u=1
            pr=[S];pi=[0];w0=0;w1=0
            for k in range(1,n+1):
                c=w*co[f][k]>>W
                x,y=c*sh[k][0]>>W,c*sh[k][1]>>W
                pr.append(pr[-1]+x);pi.append(pi[-1]+y)
                u*=p;w0+=x//u;w1+=y//u
            table.append((pr,pi));top.append((w0,w1))
    return n,table,top
def process(i,J):
    lo,hi,a,t,v=data[i]
    assert J in (4,6,8,10,12,16) and 0<=a<=14
    coeff=amps(J,a,t,v)
    cnt=len(coeff)
    # all unordered pairs, including both conjugate entries
    ind=[(u,w) for u in range(cnt) for w in range(u+1)]
    on=[S]*len(ind);im=[0]*len(ind)
    ans=0;num=0
    for p in fk.primes_upto(hi)[1:]:
        n,tab,T=local(p,J,a,t)
        e,f=(4,3) if p<=31 else (2,1)
        d=0
        if p>lo:
            U=[mul(x,y) for x,y in zip(coeff,T)]
            km=4 if p<=31 else 1
            kn=3 if p<=31 else 1
            for k,(i0,i1) in enumerate(ind):
                x,y=mul(U[i0],U[i1])
                z=(on[k]*x-im[k]*y)>>W
                d+=(1 if i0==i1 else 2)*z
            ans+=km*d//kn
            num+=1
        # 1-I+I*(1-1/p) sum_k p^(-k) A(k)A'(k), down to k=0
        for k,(i0,i1) in enumerate(ind):
            x,y=tab[i0];z,w=tab[i1]
            u=v0=0
            for j in range(n,0,-1):
                u=(u+x[j]*z[j]-y[j]*w[j])//p
                v0=(v0+x[j]*w[j]+y[j]*z[j])//p
            h=S+e*((p-1)*u-S*S)//(p*f*S)
            l=e*(p-1)*v0//(p*f*S)
            on[k],im[k]=mul((h,l),(on[k],im[k]))
        if p<=13 or p in (31,97,251,997,9973,65521):
            print('product',p,max(map(abs,on+im)).bit_length()-W)
    assert ans>0
    # Rational upper for multiplier (1.846/(16 log2))^2 * 2^(-80*(1/6-alpha)).
    q=80*(F(1,6)-F(a,100))
    lower=logbounds(2)[0]
    h=root_up(1<<(96*q.denominator-q.numerator),q.denominator)
    upper=(F('1.846')/(16*lower))**2*F(h,2**96)
    bound=upper*(F(ans,S)+F(1,1<<36))
    print('sum',i,J,num,cnt,ans,ceil(bound*10**15),root_up(ceil(bound*10**30),2))
    print('PASS')
if __name__=='__main__':
    if sys.argv[1]=='grid':gridall()
    else:process(int(sys.argv[1]),10 if len(sys.argv)==2 else int(sys.argv[2]))
