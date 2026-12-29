"""Here: python3 -I -B -S code/lowpower.py | cmp - code/receipts/lowpower.txt"""
from math import comb,prod,gcd,isqrt,lcm
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from liftpower import fk,ds
N=1<<32
def cr(a,k):
    # ceil(N a^(-1/k))
    L=0;H=N
    while L+1<H:
        m=(L+H)//2
        if m**k*a>=N**k:H=m
        else:L=m
    assert L**k*a<N**k<=H**k*a
    return H
def up(a,b):return (a+b-1)//b
def local(p,t,V=12):
    beta=0 if t==4 else 1
    assert t in (2,4)
    x=cr(p if t==4 else p**4,6)
    y=cr(p,4)
    tab={}
    for e in range(V+1):
        for d in range(e+1):
            n=0
            for u in range(e+1):
                j=max(0,d-u)
                term=up(N*x**u*y**j,N**(u+j))
                n+=term
                if u!=e:n+=up(term,p**(beta*(e-u)))
            tab[e,d]=n
    c=N**2
    b,h=(4,3) if p<=31 else (2,1)
    for e,f in product(range(V+1),repeat=2):
        if e+f==0:continue
        d=min(e,f)
        w=b*tab[e,d]*tab[f,d]*p**d
        base=h*N*N*comb(e+t-1,e)*comb(f+t-1,f)
        c+=up(max(0,w-base),h*p**(e+f))
    # omitted max(e,f)>=V+1, consecutive ratios <=(3/2)/p for V>=12
    assert 2*(2*V+5)**3<3*(2*V+3)**3
    c+=up(4*(2*V+3)**3*N*N,p**V*(2*p-3))
    return c

def euler():
    for t in (4,2):
        x=N*N
        for p in fk.primes_upto(4096):
            if p!=2:x=up(x*local(p,t),N*N)
        assert x<N*N*2**(9 if t==4 else 3)
        print('t, product through 4096 up x2^64, ceil bits',t,x,((x-1)//(N*N)).bit_length(),flush=True)
    assert F(9,10)**6>F(1,2) and F(4,5)**3>F(1,2)
    assert 4*F(1,6)*F(1,4)*10+18*F(1,6)*F(1,16)*5+F(251,4096)<4*F(69,100)
def thresholds():
    assert F(100,69)**2*100*25700<2**24
    assert (F(100,69)**2*25*8*44**2)**2*2<2**44
    assert (F(100,69)*5*20*2)**2*2<2**18
    assert F(100,69)**2*36*2<2**8
    assert F(7,10)**3>F(1,3)
    assert F(10,2**37*511)<F(1,2**40)
    assert F(1,512)+F(694,6000)<F(1,8)
    rows=[('I',F(2),F(1,3),8,96,20)]
    for a in (2,3,4,5,6):
        rows.append(('II'+str(a),F(7,3)-F(1,2*a),F(2,3)-F(1,2*a),8,100,24))
    for a in (2,3):
        rows.append(('III'+str(a),F(10,3)-F(1,3*a),F(2,3)-F(1,3*a),4,96,22))
    rows.extend([('IV',F(5),F(1),4,88,12),('V',F(10,3),F(2,3),4,96,22)])
    for name,d,z,b,h,m in rows:
        assert m-h<=-74 and z/d<=F(1,3)
        if name=='I':assert z/d<=F(1,6)
        a0=1-z/d
        if name.startswith('II') and not name.startswith('III'):
            a=int(name[2:]);assert a0==F(10*a,14*a-3)
        if name.startswith('III'):
            a=int(name[3:]);assert a0==F(8*a,10*a-1)
        print(name,'base',a0,'ceil x1e6',*(-(-(a0+(h+z+b*j)/(2**j*d))*10**6//1) for j in (9,10,12,16,20,24,32)))
    print('constants PASS')

def arithmetic():
    # Integration check on small full low-period factorizations.
    total=0
    for r in range(1,250,2):
        for d in ds(r):
            v=fk.factorize(d)
            for t in (4,2):
                f=F(1)
                for p,e in fk.factorize(r).items():
                    u=F(cr(p if t==4 else p**4,6),N)
                    z=F(cr(p,4),N)
                    f*=sum(u**j*z**max(0,v.get(p,0)-j)*
                           (1+(j<e)*F(1,p**((e-j)*(t==2)))) for j in range(e+1))
                g=F(0)
                for w in ds(r):
                    for x in ds(r//w):
                        if gcd(x,r//(w*x))>1:continue
                        a=F(1,x if t==2 else 1)
                        for p,u in fk.factorize(w).items():a*=F(cr(p if t==4 else p**4,6),N)**u
                        for p,u in fk.factorize(d//gcd(w,d)).items():a*=F(cr(p,4),N)**u
                        g+=a
                assert f==g;total+=1
    print('local products',total)

def primecheck():
    cnt=[0]*4
    X=defaultdict(lambda:defaultdict(lambda:defaultdict(F)))
    masks={}
    tests=0
    for p in fk.primes_upto(680000):
        if p%4!=3 or p<=5:continue
        h,g=fk.periods(p);D=lcm(h,g);k=D//gcd(h,g);C=p//(2*D)
        a0=fk.factorize(D);q=max(a0);a=a0[q];Q=q**a;r=D//Q
        if Q<r:continue
        b=fk.factorize(k).get(q,0)
        x,y=(h,g) if h%Q==0 else (g,h)
        assert x%Q==0 and y%(q**(a-b))==0
        x//=Q;y//=q**(a-b)
        w=gcd(x,y);xi=x//w;zeta=y//w
        assert r==w*xi*zeta and k==q**b*xi*zeta
        for d in ds(r):
            assert gcd(d,x)**2<=xi**2*gcd(d,w)*d
            assert (d//gcd(d,w))**3<=k**4*(q**(a-b))**6//D**2
            tests+=1
        B=D.bit_length()-1
        assert masks.setdefault((B,q,r),a)==a
        if b==0:
            cnt[a!=1]+=1
            X[B,w,xi,zeta,h%Q==0][q][a]+=F(69*(p.bit_length()-1),100*D)
        else:cnt[2+(b==a)]+=1
    n=0
    for (B,w,xi,zeta,order),rows in X.items():
        r=xi*zeta*w
        assert all(len(v)==1 for v in rows.values())
        V=[next(iter(v.values())) for v in rows.values()]
        assert sum(t*t for t in V)**3*(xi*zeta)**4*w<=25700**3*2**B
        n+=1
    print('positions full a=1, full a>=2, partial, missing; local tests, full fibres',*cnt,tests,n)

if __name__=='__main__':
    euler();thresholds();arithmetic();primecheck();print('PASS')
