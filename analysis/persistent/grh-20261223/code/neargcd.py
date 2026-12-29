"""Here: bash code/neargcd.sh; or python3 -I -B -S code/neargcd.py code/receipts"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mainterm import fk

N=8*255
def read(root,free):
    path=root/('gcdwide.txt' if free else 'neargcd.txt')
    h,*t=path.read_text().splitlines()
    shift=68 if free else 80
    assert h.endswith('2^'+str(shift))
    u=[];v=[]
    for s in t:
        i,a,b=map(int,s.split())
        assert i==len(u) and 0<=min(a,b)<=max(a,b)<2**122
        if i:assert a<=u[-1]
        u.append(a);v.append(b)
    assert len(v)==N+1 and v[0]==1<<shift
    return u,v,1<<shift
def geo(a,q,t,rev):
    # Sum a[i-j*t]/q**j for j>=1, either saturating at zero, or dropping past zero.
    r=[(a[0]+q-2)//(q-1) if rev else 0]*(t+int(rev))
    for i in range(1 if rev else 0,len(a)-t):
        r.append((a[i]+r[i]+q-1)//q)
    return r
def dp(free):
    S=1<<(68 if free else 80)
    u=[0]*(N+1);a=[S]+[0]*N;b=a[:]
    primes=fk.primes_upto(65536)[1:]
    assert len(primes)==6541
    for p in primes:
        r=(p**8).bit_length()
        l=geo(a,p,r,True)
        f=geo(a,p*p,r,True)
        z=geo(b,p,r-1,False)
        if p<=31:
            l=[(4*v+2)//3 for v in l]
            f=[(4*v+2)//3 for v in f]
            b=[x+(8*y+2)//3 for x,y in zip(b,z)]
        else:
            l=[v+v for v in l]
            b=[x+4*y for x,y in zip(b,z)]
        if free:
            f=[v+(2*v+p-2)//(p-1) for v in f]
            l=[v+(2*v+p-2)//(p-1) for v in l]
            if p<=31:a=[v+(8*v+3*p-4)//(3*p-3) for v in a]
            else:a=[v+(4*v+p-2)//(p-1) for v in a]
        a=[x+y for x,y in zip(a,l)]
        u=[x+y for x,y in zip(u,f)]
    for k in range(16,255):
        eps=F(1,1<<min(10,k//4))
        s=(1+F('1.62')*eps)/k
        z=(F('.722')+F('1.53')*eps)/k
        g=s*(F('2.001') if free else 2)
        r=8*(k+1)
        assert 4*s<1 and 4001*s<=280
        t=[ceil(a[0]/(1-g))]
        for i in range(1,N+1):
            t.append(a[i]+ceil(g*t[max(0,i-r)]))
        for i in range(8*k,N+1):
            b[i]+=ceil(4*s*b[i-8*k])
        if free:
            x=F('4.001')*s
            for i,v in enumerate(t):
                y=ceil(v*x)
                t[i]+=y+ceil(F(3,5)*x*y)
        a=t
        d=1<<(2*k)
        w=[a[0]+(2*a[0]+d-1)//d]
        for i in range(1,N+1):
            j=max(0,i-r)
            w.append(a[j]+(w[j]+d-1)//d)
        for i in range(N+1):
            x=ceil(z*w[i])
            if free:x+=ceil(F(x,1<<(k-2)))
            u[i]+=ceil(F(x,1<<k))
    return u,b,S
def price(A,b,X,Y,Bs,L=32):
    # Class k has floor log-sum at least j/8. Class m has ceil log-sum at most 255 after clipping.
    tot=0
    for j,v in enumerate(b):
        if not v:continue
        i=min(8*c+r*j for c,r in Bs)
        z=1
        while True:
            h=i+(z**(8*L)).bit_length()-1
            if 2*h+j>2*N:break
            tot+=(2*z-1)*v*A[h]
            z+=1
    return F(tot,X*Y)
def allprice(T,Y,B,L=32):
    return F(sum((2*z-1)*T[8*B+(z**(8*L)).bit_length()-1] for z in range(1,128)
                 if z**L<=1<<(255-B)),Y)
def local():
    # Check the gcd kernel ratio directly on all odd orders up to 1201, including unequal top powers.
    from math import gcd,lcm
    primes=fk.primes_upto(1201)
    def I(x):return prod(F(4,3) if p<=31 else 2 for p in primes if x%p==0)
    from math import prod
    from functools import cache
    I=cache(I)
    def data(d):
        q=max(p for p in primes if d%p==0)
        r=d
        while r%q==0:r//=q
        return q,r,d//r
    data=cache(data)
    count=power=0
    for d in range(3,1202,2):
        q,r,a=data(d)
        for e in range(3,1202,2):
            z,s,b=data(e)
            if q!=z:continue
            m=gcd(d,e);k=d*e//m**2
            _,n,t=data(m)
            assert I(lcm(r,s))*n*t*t*k<=I(n)*I(k)*a*b*lcm(r,s)
            count+=1;power+=a!=b
    print('direct odd pairs, unequal top powers PASS',count,power)
def run(root,quick=False):
    A,b,S=read(root,False)
    T,_,Y=read(root,True)
    if not quick:
        for f in (False,True):
            assert dp(f)==read(root,f)
            print('independent integer DP PASS',f,N+1)
    local()
    H=10**15
    print('B, diagonal and unrestricted coprime factors up x1e15')
    for B in (32,40,48,64,96,120,128,144,160,192,216):
        print(B,ceil(F(A[8*B]*H,S)),ceil(F(T[8*B]*H,Y)))
    W=[(40,6),(64,2),(96,1)]
    small=price(A,b,S,S,W)
    large=allprice(T,Y,160)
    assert 128**32>1<<(255-160)
    print('restricted, free, sum up x1e15',*(ceil(H*v) for v in (small,large,small+large)))
    assert small+large<F('.00246')
    assert F('.00614')+F('.00246')==F('.0086')
    prob=F('3.176615e-9')/(F('.00614')-F('.004552321'))**2+F(1,2**145)
    assert prob<F('.001261')
    print('model risk up x1e15',ceil(H*prob))
if __name__=='__main__':
    run(Path(sys.argv[1]),len(sys.argv)==3 and sys.argv[2]=='quick')
