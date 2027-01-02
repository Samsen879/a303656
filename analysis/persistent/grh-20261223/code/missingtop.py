"""Here: python3 -I -B -S code/missingtop.py >.work/missingtop.txt
Check: python3 -I -B -S code/missingtop.py verify .work/missingtop.txt
Rates are in units of 1e-18, including 5 and 2*.515 (p-1=2M).
"""
from fractions import Fraction as F
from functools import cache
from math import comb,ceil,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
S=10**18
L=F('.693147')
def up(a,b):
    return (a+b-1)//b
def root(a,n):
    b=1<<up(a.bit_length(),n)
    while True:
        d=((n-1)*b+a//b**(n-1))//n
        if d>=b:return b+int(b**n<a)
        b=d
def basic():
    p=fk.primes_upto(1<<18)[1:]
    assert prod(p[:64])>1<<390
    y=1<<100
    h=[y]*5
    v=y
    for l in p:
        v+=up(v*(16 if l<=31 else 4),(l-1)*(9 if l<=31 else 1))
        for a in range(1,5):
            h[a]+=up(h[a]*a,2*(l-1))
    assert v<913*y
    assert F(225,100)/L/F(2262,100)<F('.144')
    assert F(117,100)/L*L/F(2262,100)<F('.052')
    assert (F(2262,100))**4<2**18
    eta=F(1,(1<<18)-1)
    assert (1+eta)*(1+F('.144'))<F('1.15')
    assert (1+eta)*(F('.5')+F('.052'))<F('.56')
    # sum_{2^18 < prime <= 2^b} 1/(l-1) <= log(b/18)+.0082
    assert eta*2+(1+eta)*F('.144')/18 < F('.0082')
    assert (1-F('.0082'))*F('1.009')>1
    assert F('1.009')**4<F('1.037')
    return [F(up(w*10**6,y),10**6) for w in h]
@cache
def G(b):
    x=F(b,18)*F('1.009')
    y=root(ceil(x*10**20),2)
    return [w*F(y,10**10)**i for i,w in enumerate(bank())]
@cache
def bank():
    return basic()
def params(j,b):
    assert 226<=j<288 and 19<=b<=48
    u=j//2-14-2*b
    assert u>=3 and 60*j*F('.693148')<=1<<14
    H=j+1-b
    m=2*F('.3691')*F('.56')/(L**2*j*(b-1)*(1<<(b-1)))
    r=F('1.15')*913*F('1.037')*F(b,18)**4/(2*(b-1))
    return u,H,m,r
@cache
def coeff(n,a):
    return [comb(n,i)*a**i*2**(n-i) for i in range(n+1)]
def den(n,a,u,H):
    if not n:return 1,1
    z=u*n
    q=sum(x*(z-i*H) for i,x in enumerate(coeff(n,a)[:up(z,H)]))
    return q,z<<n
def candidate(j,b):
    u,H,m,r=params(j,b)
    best=None
    for a in range(5):
        d=[den(n,a,u,H) for n in range(64)]
        z=[q/t for q,t in d]
        for k in (range(1,17) if a else [0]):
            # Only choose a trial. Actual acceptance uses integers.
            t=max(2.**(n*k/16)/z[n] for n in range(64))
            val=(float(m*G(b)[a])*t)**(16/(32-k))*float(r)**((16-k)/(32-k))
            if best is None or val<best[0]:
                best=val,a,k
    val,a,k=best
    K=max(root(up(2**(k*n)*(t*S)**16,q**16),16) for n in range(64)
          for q,t in [den(n,a,u,H)])
    return a,k,K
def bound(j,b,a,k,K):
    u,H,m,r=params(j,b)
    z=F(10*515,1000)*S
    val=(m*G(b)[a]*F(K,S))**16*r**(16-k)*z**(32-k)
    return root(ceil(val),32-k)
def run():
    print('j b z2 k K18 rate18')
    for j in range(226,288):
        for b in range(19,49):
            a,k,K=candidate(j,b)
            print(j,b,a,k,K,bound(j,b,a,k,K))
def verify(f):
    data={}
    assert next(f).split()==['j','b','z2','k','K18','rate18']
    print('first products x1e6',*(ceil(x*10**6) for x in bank()))
    count=0
    for v in f:
        j,b,a,k,K,w=map(int,v.split())
        assert 0<=a<=4 and 0<=k<=16 and K>=S and w>0 and (j,b) not in data
        u,H,m,r=params(j,b)
        for n in range(64):
            h=max(n,1)*u
            t=sum(comb(n,i)*a**i*(1<<(n-i))*max(0,h-i*H) for i in range(n+1))
            assert (K*t)**16>=2**(k*n)*(S*h*2**n)**16
            count+=1
        assert (F(w*1000,S*5150))**(32-k)>=(m*G(b)[a]*K/S)**16*r**(16-k)
        data[j,b]=w
    assert len(data)==62*30
    print('rows',len(data),'inequalities',count,'PASS')
    for J in (226,236,246,256):
        for base in range(18,49,2):
            w=sum(t for (j,b),t in data.items() if j>=J and b>base)
            print(J,base,'rate x1e18',w,'x1e10',up(w,10**8))
if __name__=='__main__':
    if sys.argv[1:]:
        assert sys.argv[1]=='verify'
        with Path(sys.argv[2]).open() as f:verify(f)
    else:run()
