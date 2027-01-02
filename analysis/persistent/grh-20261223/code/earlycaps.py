"""Here: python3 -I -B -S code/earlycaps.py | cmp - code/receipts/earlycaps.txt"""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import ceil,isqrt,prod,gcd,lcm
from pathlib import Path
from collections import defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordscale import R,floorroot,fk
from marginal import I,J,phi,divisors,roundup
def root(x,n,d=96):
    y=x.numerator<<(d*n)
    q=x.denominator;v=y//q
    # Use an integer Newton iteration with exact final comparisons.
    z=1<<((v.bit_length()+n-1)//n)
    while z:
        w=(z*(n-1)+v//z**(n-1))//n
        if w>=z:break
        z=w
    assert z**n*q<=y<(z+1)**n*q
    return F(z,1<<d),F(z+1,1<<d)
def constants():
    c=F('1.071')
    assert F(4,3)**5<3*c**5 and F(4,3)**5<5 and 2**5<37
    assert 32<37 and F('1.664')>F('.79227139')*(F(1,64)+F('2.08'))
    assert 1<=(1<<255) and 300001>64**3
    m=1<<20; Q=1<<96; f=[True]*(m+1)
    a=b=Q;s=0;u=0;cnt=0
    for t in range(3,m,2):
        if not f[t]:continue
        if t*t<=m:f[t*t:m+1:2*t]=[False]*(1+(m-t*t)//(2*t))
        cnt+=1
        x,y=(4,3) if t<=31 else (2,1)
        r,z=(8,9) if t<=31 else (1,1)
        w=roundup(r*r*a*a*b,z*z*Q*Q*(t-1)**2)
        k=root(F(w,Q)**4,5)[1]*Q
        assert k.denominator==1
        s+=k.numerator
        a+=roundup(a*(x-y),y*(t-1))
        b+=roundup(b*x*(y*(t+1)-x),y*y*(t-1)**2)
    assert cnt==82024 and F(s,Q)<F('2.003')
    print('S head upper x1e12',ceil(F(s,Q)*10**12),'primes',cnt)
    # Primes are in eight reduced residue classes mod 30.
    w=F('.117')*F('1.19')**4*(1+F(1,m))**2
    # 14^(16/5)*m^(-3/5) * w^(4/5)
    const=root(w**4*14**16/F(m)**3,5)[1]
    tail=8*const*(F(1,m)+F(1,30)/(F(3,5)-F(16,65)))
    assert tail<F('.27') and F('2.003')+tail<F('2.28')
    assert 13<20*F('.693')<20*F('.694')<14
    V=1/(255*F('.693')**2)
    assert V<F('.008166')
    assert (c*F('2.28'))**5<F('1.748')**8
    t=5*(F('1.664')+2*F('1.748'))
    price=F('.008166')*t/50
    assert price<F('.0043')
    assert (1+t*t*F('.008166')/115)*F('.00849')<F('.0943')**2
    assert F('.0081')+115*F('.008166')/2500<=F('.00849')
    print('tail upper x1e12',ceil(10**12*tail),'K',t,'price',price,'quadratic',ceil((1+t*t*F('.008166')/115)*F('.00849')*10**15))
def lines(t,b):
    # One representative of each primitive direction up to units.
    A=[]
    for u in range(b+1):
        r=t**u
        forms=[(0,0)] if not u else [(1,k) for k in range(r)]+[(k,1) for k in range(0,r,t)]
        for a,c in forms:
            H=r//gcd(a,r);G=r//gcd(c,r);n=gcd(H,G)
            assert lcm(H,G)==r
            pts={((c*i)%r,(-a*i)%r) for i in range(r)}
            assert len(pts)==r
            A.append((r,a,c,n,r//n,pts))
    return A
def local():
    tot=0;failure=0
    for t,b in [(3,3),(5,2),(7,2),(11,1),(31,1),(37,1),(41,1)]:
        A=lines(t,b)
        for r,a,c,n,k,L in A:
            for d,e,f,m,h,S in A:
                if d>r:continue
                nd=sum(1 for x,y in L if (x%d,y%d) in S)
                G=gcd(d,a*f-c*e)
                # Project direction from the larger modulus to the smaller one.
                assert nd*d==r*G
                assert G**2<=k*h*gcd(n,m)**2
                l=(I(lcm(r,d))*G)**2
                rhs=I(lcm(n,m))**2*gcd(n,m)**2*k*h
                if l>rhs:failure+=1
                assert l<=rhs*I(k)*I(h)
                tot+=1
    assert failure>0
    print('local pairs',tot,'without extra factors fails',failure)
def sample(name):
    L=[];count=0
    for p in range(10000003,10500001,4):
        if not fk.is_inert(p):continue
        count+=1
        M=p//2
        h,g=fk.periods(p);D=lcm(h,g);n=gcd(h,g);H=h*g;C=M//D
        if H**3>=M**5:continue
        q=max(fk.factorize(D))
        while n%q==0:n//=q
        L.append((n,isqrt((1<<124)//H),int(C**6>1<<23)))
    hist=defaultdict(lambda: [[0,0,0],[0,0,0]])
    for n,v,c in L:
        for key in divisors(n):
            if key==1:continue
            e=max(fk.factorize(key))
            if key%(e*e)==0:continue
            i=prod(t**j for t,j in fk.factorize(n).items() if t<e)
            w=I(i)*59049;assert w.denominator==1
            for k in range(c+1):
                h=hist[key][k]
                h[0]+=1;h[1]+=int(w)*v;h[2]+=int(w)*(v+1)
    rows=defaultdict(lambda:[0]*8)
    for i,H in hist.items():
        t=max(fk.factorize(i));b=t if name=='earlygroup' else i.bit_length()-1
        z=J(i//t)*(1<<32);assert z.denominator==1
        for k,(a,v,u) in enumerate(H):
            for idx,w in enumerate([a,int(a>0),int(z)*v*v,int(z)*u*u]):rows[b][4*k+idx]+=w
    head=['window',23,count,len(L),sum(v for n,v,c in L),sum(c for n,v,c in L),sum(c*v for n,v,c in L)]
    output=[' '.join(map(str,head))]+[' '.join(map(str,[23,b]+rows[b])) for b in sorted(rows)]
    assert output==(R/(name+'_0_1_10500000.txt')).read_text().splitlines()
    print('sample PASS',name,*head[1:4],len(hist),len(rows))
    # The definition by ordered pairs, independent of divisor expansion.
    data=[]
    for n,v,c in L:
        e=1;T={}
        for t,k in sorted(fk.factorize(n).items()):
            T[t]=e;e*=t**k
        data.append((T,v,c))
    values=[0]*4;terms=[0,0]
    for A,v,c in data:
        for B,u,d in data:
            for t in A.keys()&B.keys():
                g=gcd(A[t],B[t]);z=g*I(lcm(A[t],B[t]))*(1<<32)*59049**2
                assert z.denominator==1
                for k in range(min(c,d)+1):
                    terms[k]+=1
                    for side in (0,1):values[k*2+side]+=int(z)*(v+side)*(u+side)
    assert values==[sum(x[a] for x in rows.values()) for a in (2,3,6,7)]
    print('direct pairs',*terms,'expanded terms',*[sum(x[a] for x in rows.values()) for a in (0,4)])
if __name__=='__main__':
    constants();local();sample('earlysquare')
    if 'group' in sys.argv:sample('earlygroup')
