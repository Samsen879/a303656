"""Here: python3 -I -B -S code/spectral.py"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from math import factorial,gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,logbounds,expbounds

def constants():
    assert expbounds(F(1,3))[1]<F(7,5)
    assert expbounds(F(1,6))[1]<F(6,5)
    assert F(3,2)<logbounds(3)[0]/logbounds(2)[1]
    assert logbounds(10**7)[0]>16
    assert F(87,256)**8<F(1,2**12)
    assert F(7,10)*F(1,3*128)>F(1,550)
    assert F(32,3)**2<F(4,10**10)**2*(10**7)**3
    for b in range(24,1025):
        d=18*b;N=2**(b-1)
        assert 1+1800*d**3<N**2 and 896*b*b<N
        assert 6*(d-F(8*b-1,2))<=87*b
        assert F((b+1)**3,b**3)<2
    print("endpoints 24..1024, analytic tail and exponential bounds PASS")

def catalogue(N):
    # Every possible contribution above a prime divisor of M, including even powers.
    M=(N-1)//2
    tab={}
    for p,v in fac(M).items():
        a=p**v;H=M//a
        z=p
        while 10*z<7*N:z*=p
        if 5*z<=7*N and (z-1)%H==0:
            assert p not in tab and z!=N
            t,u=logbounds(F(z,N),12)
            assert 3*t>=F(1,a) or 3*u<=-F(1,a)
            tab[p]=z
    return tab

def scan(nmax=65536):
    # Reverse scan by prime-power norm n, then all M with n=1 mod M_(p').
    alt=defaultdict(dict);ordinary={};c=Counter()
    for p in fk.primes_upto(7*nmax//5):
        n=p;k=1
        while 5*n<=7*nmax:
            for H in divisors(n-1):
                if H%2==0:continue
                a=1
                while 2*a*H<nmax:
                    N=2*a*H+1
                    if 11<=N and 7*N<=10*n and 5*n<=7*N:
                        if a==1:
                            assert n==N and N not in ordinary
                            ordinary[N]=k
                            c['center prime' if k==1 else 'center higher']+=1
                        else:
                            assert n!=N and p not in alt[N]
                            alt[N][p]=n;c['other']+=1
                            c['other odd inert']+=(k%2 and p%4==3)
                    if p==2:break
                    a*=p
            k+=1;n*=p
    for N in range(11,nmax,4):
        assert catalogue(N)==alt[N]
        assert fk.is_inert(N)==(ordinary.get(N,0)==1)
        c['candidates']+=1
    print('prime-power scan',dict(c),'largest catalogue',max(map(len,alt.values())))
    return [n for n,r in alt.items() if r]

def examples():
    out=[]
    for p in fk.primes_upto(181)[1:]:
        n=p**3
        while n<=2**31:
            if n>=7*10**6:
                for H in divisors(n-1):
                    if H%2==0:continue
                    a=p
                    while 7*(2*H*a+1)<=10*n:
                        N=2*H*a+1
                        if N>10**7 and 5*n<=7*N:
                            assert catalogue(N)[p]==n
                            out.append(N)
                        a*=p
            n*=p
    print('larger reverse scan',len(set(out)),'closest by relative distance',
          min((abs(F(v,n)-1),n,v) for n in out for v in catalogue(n).values()))
    return sorted(set(out))

# Interval-wise power basis for Q. All logarithms enclosed by rational endpoints.
def mul(a,b):
    x,y=a;v,w=b
    return min(x*v,x*w,y*v,y*w),max(x*v,x*w,y*v,y*w)
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def scale(a,b):return mul(a,(b,b))

def calibrated(N):
    b=N.bit_length();B=8*b;M=N//2
    q=[(F(1),F(1))]
    for p,n in catalogue(N).items():
        l,u=logbounds(F(n,N),18);x=(-1/(3*l),-1/(3*u))
        assert x[0]<=x[1]
        for r in range(2):
            q=[plus(a,z) for a,z in zip(q+[(0,0)],[(0,0)]+[mul(f,x) for f in q])]
    qnorm=sum(max(abs(a),abs(z)) for a,z in q)
    assert qnorm<M**3
    # Integral moments on [-1,1] by integration by parts, with an exponential tail.
    h=32
    v=[F(2)*prod(F(2*a,2*a+1) for a in range(1,B+1)),F()]
    for j in range(h+len(q)+4):v.append(v[j]*F(j+1,j+2*B+3))
    def moment(m):
        I=(F(),F())
        for i,r in enumerate(q):
            a=i+m
            val=sum(v[a+k]/3**k/factorial(k) for k in range(h+1))
            I=plus(I,scale(r,(val+v[a]/N)/3))
        e=qnorm*F(1,3**(h+1)*factorial(h+1))
        return I[0]-e,I[1]+e
    i,j=moment(0),moment(2)
    d=2*B+len(q)+1
    assert d<=18*b and j[0]>F(1,550*d**3)
    base=F(2*M,N)*prod(F((p-1)**2,p*(p-2)) for p in fac(M))
    target=(base*F('1.320'),base*F('1.322'))
    eps=int(gcd(*fac(N).values())==1)
    a=mul(plus(target,scale(i,-eps)),(1/j[1],1/j[0]))
    assert max(map(abs,a))<1800*d**3
    check=plus(scale(i,eps),mul(j,a))
    assert check[0]<=target[0]<=target[1]<=check[1]
    assert check[1]-check[0]<F('.004')
    return int(bool(catalogue(N))),1-eps
if __name__=='__main__':
    constants();small=scan();big=examples()
    ns=[*small[:5],*big[:12],*big[-4:],3**15,11**9,15**7,2**31-1,10000019]
    rows=[calibrated(n) for n in sorted(set(ns))]
    print("calibrated weight intervals",len(rows),"ramified",sum(x for x,y in rows),
          "perfect powers",sum(y for x,y in rows))
