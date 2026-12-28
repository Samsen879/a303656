"""Here: python3 -I -B -S code/newcheck.py
Independent high-precision comparisons with the finite windows. These diagnostics
are separate from the rational proof in newbands.py.
"""
from decimal import Decimal as D,getcontext
from math import gcd,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unionbands import samples
from moments import fk
getcontext().prec=48
root=Path(__file__).resolve().parent/'receipts'
q=D(2);l=q.ln();mu=D('.3691')
def cap(v):
    B={}
    for line in open(root/'refill.txt'):
        if not line.startswith('raw'):continue
        _,a,b,x,*_=line.split()
        e=D(b)/100
        if int(a)<=(1-(D('.5')-e)/(3-e))*v:
            B[e]=min(B.get(e,D(10)**12),D(x)/10**5)
    assert len(B)==31
    return {i:min(y for e,y in B.items() if e<=i) for i in B}
def medium(i):
    if not i:J,y,r,z,chi=768,19,49,D(1),D('.64804')
    else:J,y,r,z,chi=288,11,66,D('.571'),D('.3286')
    R=cap(int(J*l))
    mid=hi=err=D(0)
    a,s,m,f=(5,D('.065'),36,D('.18')) if not i else (2,D('.015'),D('7.9'),D('.25'))
    w=D(1)/a
    M=1+i-(2-s)*w
    d=2-i-(1+s)*w
    h=(1-w)/2-s*w-d*f
    for j in range(J,2048):
        V=j*l;U=(y+D(j-J)/r)*l
        last=D(0)
        L=(60*V).ln()
        for e in sorted(R,reverse=True):
            top=((D('.5')-e)*V-L)/(3-e)
            # On (last threshold, current threshold] only newly needed
            # coefficients are charged.
            mid+=(R[e]-last)*(-(1+i)*U).exp()
            last=R[e];U=max(U,top)
        hi+=(w*(m+s*V)-M*top).exp()*(D('.507')/V)**(1-w)
        err+=(m*w-h*V).exp()
    return (5*mu*chi*z*mid,5*z*(D('.648')/M+D('.00002'))*hi,
            5*z*max(1,1/(2*d))*D('2.47')**(1-w)*err)
def early():
    B=cap(D(199))
    H=P=D(0)
    for j in range(288,540):
        t=21 if j<336 else 24 if j<390 else 28 if j<444 else 32
        v=j*l;h=(60*v).ln()
        ep=D('1.013')*D('.64804')/(v*q**50)+D('3.8')*q**(50+t-D(j)/2)
        P+=(ep*ep*(D('15.98')+D('.02')*v).exp())**(D(1)/3)
        for k in range(t,64):
            U=(k+1)*l
            z=1/(1-q**(-k))
            d=D('1.013')*z/v+D('3.8')*q**(2*k+2-D(j)/2)
            u=(d**3*(D('24.03')+D('.04')*(v-U)+U).exp())**D('.25')
            if v-U>=160:
                for e,w in B.items():
                    if (2-e)*U+h<=(D('.5')-e)*v:u=min(u,2*mu*z*w)
            H+=u*(D('.722')+D('1.53')*q**(-D(k)/4))/(k*q**k)
    return 5*D('1.142')*(H+P)
def support():
    N=2**19
    mob=[1]*N;count=[0]*N
    for i in range(2,N):
        if count[i]:continue
        for j in range(i,N,i):count[j]+=1;mob[j]*=-1
        for j in range(i*i,N,i*i):mob[j]=0
    w=D(0);tot=0;coeff={}
    for r in range(3,N,2):
        if not mob[r]:continue
        a=r.bit_length()-1;d=count[r]
        if (a,d) not in coeff:
            t=next(t for t in range(1,32) if (1<<(t*(a+1)))>50000*a*(a+1))
            assert (1<<((t-1)*(a+1)))<=50000*a*(a+1)
            u=sum(max(0,2**(b+1)-max(2**b,d+t))/D((1<<b)*(b+1)*(b+2)) for b in range(8))
            u+=D(1)/9
            coeff[a,d]=(u+1-(D(t)/(t+1))**d)/a/(a+1)
        w+=coeff[a,d]/r;tot+=1
    assert tot==212487
    return (w+l/19)/5000
def balances(tables=('256_10','512_4','1024_4_8','1536_4_8')):
    shift=1276043-369633
    assert shift==906410 and shift%10==0
    for n in tables:
        lines=(root/f'signprice_{n}.txt').read_text().splitlines()[-4:]
        print('table',n)
        for k,line in enumerate(lines):
            j,sq,*_,b,c,t=map(int,line.split())
            assert j==k and b+c*10**7==t<2*10**14
            u=b-shift*10**6
            v=c+shift//10
            assert u+v*10**7==t
            print(k,u,v,t)
def main():
    samples()
    r=open(root/'newbands.txt').read().splitlines()
    out=D(0)
    for i in (0,1):
        v=medium(i)
        a=list(map(int,next(s for s in r if s.startswith('first '+str(i))).split()[-3:]))
        assert all(x*10**12<=b for x,b in zip(v,a))
        print('direct windows',i,*(ceil(x*10**12) for x in v),flush=True)
        out+=sum(v)
    v=early();p=support()
    b,c=map(int,next(s for s in r if s.startswith('sums ')).split()[-2:])
    assert (out+v)*10**12<=b and p*10**12<=c
    print('direct early and support x1e12',ceil(v*10**12),ceil(p*10**12))
    assert b+c+216343000<=369633000
    balances()
    print('PASS')
if __name__=='__main__':
    if sys.argv[1:]:balances(sys.argv[1:])
    else:main()
