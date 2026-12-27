"""From here: python3 -I -B -S code/kernelcheck.py"""
from fractions import Fraction as F
from math import isqrt,gcd,lcm,prod,ceil
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kernelprice import S,ms,fk,P,seed,power,local,logbounds
from moments import fac
ln,lh=logbounds(2)
def lg(x):
    return F(x.bit_length()-1) if x&(x-1)==0 else logbounds(x)[1]/ln
def constants():
    assert F('.69314718')<ln<lh<F('.69314719')
    # k>=33. Large k and finite rows use (121) only for Q and above.
    assert 33*3*F(1,2**17)<ln-F('.68')
    assert F('.68')/(1+F('.68')/33)>F('.5')
    assert F('1.733')**2>3 and F('.817')**2>F(2,3)
    assert F('1.733')*logbounds(F(1817,183))[1]<4
    assert (32*lh)**2<2**16*F('.01')
    assert F('2.07')/ln**2<F('4.32') and 8*F('1.415')/ln<18
    assert F(8*65536,65535)<F('8.01') and F('8.01')*F('1.102')/(2*ln**2)<10
    assert 2**39>90**6 and 39*ln>27
    assert F(1,2)+logbounds(60)[1]/27<F('.652')
    assert F(1,90)+lh/2<F('.358')
    mass=F('1.452')*F('1.36')*(F(1,27)+F(1,2))
    mass+=9*F('.652')*F(92,90)**3/6
    mass+=9*F('.358')*(2*F('.652')+3*(1+logbounds(39)[1])/39)
    assert mass<8
    assert F(48,39*2**29)<F('.000048')**2
    assert F(80,2**24)<F('.00000477')
    assert F('.199938074954742')+F('.00005277')<F('.2')
    assert F(4,3)**5<3*F('1.08')**5 and F(4,3)**5<5 and 2**5<37
    print('mass, total x1e15 up',ceil(mass*10**15),199938074954742+52770000000)

def coeffs():
    with open('code/receipts/kernelprice.csv') as f:
        a=[list(map(int,row)) for row in list(csv.reader(f))[1:]]
    assert [m for m,*_ in a]==list(ms) and all(x+y==z for m,x,y,z in a)
    pars=[(m,F(m,128),F(z,256)+6) for m,x,y,z in a]
    for k in range(33,279):
        Z=1<<k
        # round the entire bound for log2 Lambda to an integer
        A=ceil(F('4.32')*Z/(k*k))+18*(isqrt(Z)+1)+10*k
        pars.append((-k,F(1,k),A+(k*(k-1)).bit_length()-4))
    return pars
def table():
    pars=coeffs()
    Z=(25,40,50,70,75,80,90,100)
    print('rows J, zero or 16k^2<=D, beta times 1e4 for z percent',*Z,'; all k at 90,100')
    for J in (64,80,96,128,160,192,224,256,320,384,480,512,640,768,1024,2048,4096,65536,1<<24,1<<64,1<<224):
        row=[];picks=[]
        for u,z in [(0,z) for z in Z]+[(1,90),(1,100)]:
            a=F(z,100);ej=31+4*u+(4+2*u)*lg(J)
            vals=[(F(0),0)]
            for m,t,L in pars:
                w=a-t*(1-a)-F(2*u,3);e=(ej+L)/J
                if w<=0:continue
                b=min(1-e/w,(F(1,2)+w-e)/(3+w))
                assert (1-b)*w>=e+max(0,3*b-F(1,2))
                vals.append((b,m))
            x,choice=max(vals)
            row.append(int(x*10000));picks.append(choice)
        print(J,*row,'using',*picks)
    print('shorter order: z, L, margin x1e6, derivative margin x1e6 down')
    for z,L in ((90,38),(80,76),(75,140),(72,280),(70,800)):
        a=1-F(z,100); E=1-F('3.2')*a
        slack=E*L-24-(logbounds(F('1.08')*(1+a*L)**2/L)[1]/ln)
        # derivative of log2((1+a*l)^2/l) <= 1/(l*log(2))
        s=E-1/(L*ln)
        assert slack>0 and s>0 and F(z,100)>F(2,3)
        print(z,L,int(slack*10**6),int(s*10**6))

def checks():
    # Direct Bareiss elimination of a finite corner, using a rational
    # diagonal similarity. No tail bound or backward recurrence here.
    m0=10;count=0
    for p in P[:25]+[1013,1009,1031,65521]:
        h=seed(p)
        for m in ms:
            w=power(h[-1],m)
            assert p**m*w**128>=S**128
            lam=local(*h,m)
            den=3*(p*S)**m0
            a=[[int(i==j)*lam*(den//S)-
                ((3 if i==j==0 else (4 if p<=31 else 6))*
                 p**min(i,j)*w**j*(p*S)**(m0-j)) for j in range(m0+1)] for i in range(m0+1)]
            last=1
            for d in range(m0+1):
                assert a[d][d]>0
                for i in range(d+1,m0+1):
                    for j in range(d+1,m0+1):
                        v=a[d][d]*a[i][j]-a[i][d]*a[d][j]
                        a[i][j],r=divmod(v,last)
                        assert not r
                last=a[d][d]
            count+=1
    print('independent 11x11 leading minors',count,11*count,'PASS')
@lru_cache(None)
def inflation(r):
    return prod((F(4,3) if p<32 else 2 for p in fac(r)),start=F(1))
def examples():
    shells=defaultdict(lambda:defaultdict(list))
    for p in fk.inert_primes(4,1<<15):
        h,g=fk.periods(p); D=lcm(h,g); C=(p-1)//(2*D)
        if D==1:continue
        q=fk.top_prime(p);r=D
        while r%q==0:r//=q
        shells[q][D].append((p,C,r,h,g))
    n=hits=mix=both=cnt=0
    # t=1 permits all prices to be evaluated rationally.
    for q,H in shells.items():
        cost=F(0);raw=F(0);rows=[]
        for D,ps in H.items():
            n+=len(ps);hits+=len(ps)>1
            assert len(set(c for _,c,*_ in ps))==len(ps)
            a=F(0);b=F(0)
            for p,C,r,h,g in ps:
                y=F(1) if p%7!=3 else F(5,2)
                Z=1 if y<=1 else 2*C.bit_length()**2*y*y
                mix+=y>1
                a+=y;b+=C*Z
                if q**3>=D**2 and D>=4096:
                    assert 16*(D//gcd(h,g))**2<=D or min(h,g)<=r
                    both+=1
            assert a*a<=2*b
            cost+=a*a*r/D
            rows.append((r,a/D))
        for i,(r,a) in enumerate(rows):
            for j,(s,b) in enumerate(rows[:i+1]):
                raw+=(1 if i==j else 2)*inflation(lcm(r,s))*gcd(r,s)*a*b
                cnt+=1
        # t=1, log2 Lambda <= 170/256 < 1
        assert raw*(q-1)<=2*cost
    print('labels, repeated D, scaled, large-q dichotomy, term pairs',n,hits,mix,both,cnt,'PASS')
if __name__=='__main__':
    constants();table();checks();examples()
