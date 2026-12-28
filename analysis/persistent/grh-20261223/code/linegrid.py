"""From here: bash code/linegrid.sh 288 40 6 4 13 3 2"""
import sys,math
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linesieve import top,hat,fk,masks,sqrt_hi,P
from capacity import pow2_hi
def hi(x):
    assert x>=0
    v=float(x)
    if F(v)<x:v=math.nextafter(v,math.inf)
    assert F(v)>=x and math.isfinite(v)
    return v.hex()
def emit(*x):print(*(hi(v) for v in x))
@lru_cache(None)
def pw(a,b):
    k,r=divmod(a,b)
    return (1<<k)*pow2_hi(r,b) if k>=0 else pow2_hi(r,b)/(1<<(-k))
def put(g,m0,k,r):
    # Every pair of inputs represents a positive step 1+a*x/(1-b*x).
    t=pw(k,g*(m0-1))
    out=[]
    for w,(a,b) in zip((t,t*t,t),r):
        assert b*w<1
        out.extend((a*w,b*w,1/(1-b*w)))
    emit(*out)
def small(g,m0,bits):
    A=Counter();lo={}
    q=1<<bits
    for p in fk.primes_upto(2**18)[1:]:
        k=(p**g).bit_length()
        if p<=31:
            R=F(p-1,p-3) if p>=19 and p<=q else 1
            x=pw(2*k,g*(m0-1))/p
            emit(p,k,F(4,3),R,F(1,p-1),x,1/(1-x))
        elif p<256:
            R=F(p-1,p-3) if p<=q else 1
            print(k)
            put(g,m0,k,[(F(2,p)*v,F(1,p)) for v in (R,R,1)])
        else:
            A[k]+=top(1<<110,p-1);lo.setdefault(k,p)
    for k in sorted(A):
        a=F(A[k],1<<110);p=lo[k]
        R=F(p-1,p-3) if p<=q else 1
        print(k)
        put(g,m0,k,[(2*a*v,F(1,p)+a*v) for v in (R,R,1)])
    print(0)
def settings(J,m0,y,g,bits,which,unit,variant=0,setup=small,match=False):
    assert 200<=J<=384 and 28<=m0<=80 and 4<=y<=10 and g in (4,8)
    if variant in (1,2):
        from pairguard import guarded
        T,rows=guarded(y,bits,which,unit,match)
    else:
        assert not variant and 5<=bits<=16 and 0<=which<=4 and unit in (1,2)
        T=44*unit
        rows=masks(y,bits,which,unit)
    print(J,m0,y,g,bits,which,unit,T)
    for a,v in rows:
        rho=sqrt_hi(v[26*unit]) if a else F(0)
        emit(rho,*[z/rho if rho else 0 for z in v])
    setup(g,m0,17 if variant else bits)
    if variant==2:
        from autohat import row as price
    else:
        price=hat
    mx=P*(1<<(2*bits))
    def loss(p,e):
        n=0
        while n<T and (1<<(n+1))*e**unit<=p**unit:n+=1
        return n
    for k in range(18*g,80*g+2):
        p,e=price(g,k,1,mx)
        x=2*p/k;d=pw(1-k,g)
        print(k,loss(p,e))
        put(g,m0,k+1,[(x,x/2)]*3)
        put(g,m0,k+1,[(x*d,sqrt_hi(d)+x*d/2)]*3)
        if k<=80*g:
            p,e=price(g,k,2,mx)
            print(loss(p,e))
            put(g,m0,k+1,[(d,d)]*3)
            emit(p*pw(-k,g)/k)
            for b in range(g*y,g*14+1,g//4):
                z=g*(J-1)-b-k-1
                assert z>0
                emit((1+pw(b,g))**2/4*pw(-2*z,g*(m0-1)))
if __name__=='__main__':settings(*map(int,sys.argv[1:]))
