"""From here: python3 -I -B -S code/radical.py | cmp - code/receipts/radical.txt"""
import sys
from pathlib import Path
from collections import Counter,defaultdict
from math import prod,ceil,gcd,lcm,isqrt
from fractions import Fraction as F
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors,expbounds
from kernelcheck import coeffs

def constants():
    assert expbounds(F('.41'))[0]>F(3,2)
    assert expbounds(F('.7'))[0]>2 and expbounds(F('.69'))[1]<2
    assert F(3,2)*F('.41')+F('.7')/2<1 and expbounds(F(1))[1]<3
    assert F(3,2)+1/F('.69')<3
    assert 2+F(9,4)/F('.69')<6
    assert 2+(F(9,4*9)+F(3,4))/F('.69')<4
    assert 100*44*4+44**2+4000+16<2**15 and 44<4**3
    assert (F(513,512)**4/F(4,5))**8<2**3
    assert 2**20*512**4*5<2**(192-133)
    assert 12*2**2<4*11**2 and 511>4*11**2
    assert F(80,2**44)<F(1,2**37)
    assert F(1096261885,10**15)+F(2,2**34)<F('0.0000011')
    assert F(36*2**8,2**(104-90))<1
    print('constants PASS')

@cache
def rad(x):return prod(fac(x))
@cache
def J(x):return prod(p**max(0,e-2) for p,e in fac(x).items())
def shape(A,w):
    R=prod(p for p in fac(w) if p not in A)
    H=prod(p**(e if p in A else max(0,e-2)) for p,e in fac(w).items())
    return R,H
def sets(K):
    return ({max(fac(K))} if K>1 else set()),set(fac(K))
def check_shapes():
    X=1<<14;u=0;v=[0,0];seen=[0,0]
    for D in range(1,X,2):
        u+=-(-10**8//rad(D))
        for K in divisors(D):
            w=D//K;mult=1<<len(fac(K))
            for i,A in enumerate(sets(K)):
                R,H=shape(A,w);seen[i]+=mult
                assert H*R*R>=w
                if i==1:assert R*rad(K)==rad(D)
                assert max(F(s,shape(A,s)[0]**2) for s in divisors(w))==H
                v[i]+=mult*(-(-10**8//(rad(K)*R)))
    assert u<=2**12*10**8 and max(v)<=2**28*10**8
    print('odd D <',X,'assignments',seen,'radical sums up x1e8',u,*v)

def sample():
    S=10**6
    cnt=Counter();tab=defaultdict(Counter);FJ=Counter()
    for p in fk.inert_primes(7,1<<21):
        h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g)
        if D<=1:continue
        k=D//n;f=min(h,g);j=p.bit_length()-1;B=D.bit_length()-1
        q=max(fac(D));a=fac(D)[q];Q=q**a;r=D//Q
        U=gcd(Q,k);b=fac(U).get(q,0)
        K=k//U;d=n//(Q//U);L=max(h,g)//n
        assert k==h//n*(g//n) and U<=L and K*d==r
        if a==b:
            if rad(f)>rad(r):cnt['short-wrong']+=1
            f=h if h%q else g
            assert r%f==0 and rad(f)<=rad(r)
            cnt['missing']+=1
        FJ[f]+=j
        if a==1 and b==0 and rad(k)**2<=r<k**2:cnt['firstGain']+=1
        if a>1 and rad(r)**2<=r and r>1:cnt['repeatLow']+=1
        A,T=sets(k)
        R,H=shape(A,n);R2,H2=shape(T,n)
        if H2>H:cnt['overlap']+=1
        c=int(b>0);W=Q//U if c else q**max(a-2,0)
        assert H2>=H>=W*J(d) and rad(k)==q**c*rad(K)
        assert rad(k)*R2==q*rad(r)
        # Clear sixth powers independently for each row in section 4.2.
        assert D**4*rad(k)**6*(W*J(d))**2<=D**4*q**(6*c)*rad(K)**6*H**2
        assert D**2*rad(k)**6*k*k*R2**3==D**2*q**(3*(1+c))*(rad(r)*rad(K))**3*K*K*U*U
        assert D**5*rad(k)**6*k*k*U**4*(W*J(d))**3<=D**5*q**(6*c)*rad(K)**6*K*K*L**6*H**3
        assert D**2*rad(k)**6*k**8*R2**6*U**4<=D**2*q**6*rad(r)**6*K**8*L**12
        tab[B,h//n,g//n][n]+=7*(1+j)
        cnt['actual']+=1
    assert all(j<8*f for f,j in FJ.items())
    checked=Counter()
    for (B,x,y),nums in tab.items():
        k=x*y;L=max(x,y);Y=1<<B
        a={w:-(-v*S//(10*w*k)) for w,v in nums.items()}
        assert max(a.values())*L<=4*S
        assert sum(v**4 for v in a.values())*k*k<=44**4*max(3,B)*S**4
        checked['pairs']+=len(a)
        for A in sets(k):
            # Upper ln p by .7(j+1), round the square roots upwards and
            # use *only* the divisors attaining the maximum for some w.
            total=0;sel=set()
            for w,v in a.items():
                R,H=shape(A,w);total+=v*(1+isqrt(H-1))
                z=prod(p**e for p,e in fac(w).items() if p in A or e>=3)
                assert w%z==0 and shape(A,z)[0]**2*H==z
                sel.add(z)
            N=sum(F(1,shape(A,z)[0]) for z in sel)
            assert (total*k)**2<=10**6*S**2*Y*N*N
            checked['scaled']+=len(sel)
    print('labels',*sorted(cnt.items()),'chosen periods',len(FJ),'groups',len(tab),*sorted(checked.items()))

def endpoints():
    count=0
    for A in range(2,81):
        for i in range(13):
            o=F(i,12);H=2+3*o;s=2-F(3,A)
            f=H/(H+2-F(3,2*A))
            b0=(H+1)/(H+1+s)
            b1=(H+3)/(H+3+s+F(2,A))
            assert f<min(b0,b1)
            x=s/(H+1)
            assert H/(H+s-x)==(H+3)/(H+3+s+2*x)==b0
            for b in range(1,A+1):
                y=F(b,A)
                assert (H+3+s+2*y)/3>=F(1,2)
                if y<=x:assert (H+s-y)/3>=F(1,2)
                assert min(H/(H+s-y),(H+3)/(H+3+s+2*y))<=min(b0,b1)
                count+=1
    assert [min(F(13*A,17*A-2),F(9*A,13*A-6)) for A in (2,6,16)]==[F(13,16),F(3,4),F(72,101)]
    print('high power exponents',count)
    # In order: (701) with omega=1,1/2, zero and unrestricted nonzero.
    etas=[(j,F(1,j),val) for j,val in enumerate((0,0,2,4,9,19,39,83,182,415,978,2362,5829)) if j]
    etas += [(j,F(1,j),4**j) for j in range(13,90)]
    # (702) A1: a=1,b=0,rad k <= sqrt r. A2: same with k=1, J(r)>=sqrt r.
    # T2,T4: a=2,omega=1/2, b=0,1. T4' with omega=5/6.
    rows=[(F(2,3),F(1,2),F(0),1),(F(2,3),-F(1,6),F(0),1),
          (F(1,3),F(5,6),F(1,4),2),(F(1,3),F(11,6),F(1,6),2),
          (F(1,3),F(13,6),F(1,6),2)]
    print('log2 L0; z up x1e6: Z1 N1 Zhalf Nhalf A1 A2 T2 T4 T4max')
    params=coeffs()
    for m in (12,16,20,24,28,32,40,48,64,96,128):
        L=1<<m;rt=1<<((m+1)//2);rt3=1<<((2*m+2)//3)
        eta,j=min((v+F(e,L),j) for j,v,e in etas)
        a=eta+F(52+2*m+3*rt,L)
        short=[ceil(10**6*(o+u+a)/(1+o)) for o in (F(1),F(1,2)) for u in (F(0),F(1,3))]
        big=[];choice=[]
        for la,mu,nu,i in rows:
            fix=eta+la+mu+F(112+3*m+6*(rt if i==1 else rt3),L)
            z,s=min(((fix+t+F(E,L))/(1+mu-nu+t),s) for s,t,E in params)
            big.append(ceil(10**6*max(z,F(1,2))));choice.append(s)
        print(m,*short,*big,'j,t',j,*choice)
if __name__=='__main__':
    constants();check_shapes();sample();endpoints()
