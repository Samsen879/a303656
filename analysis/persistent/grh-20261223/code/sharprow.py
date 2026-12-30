"""Here: python3 -I -B -S code/sharprow.py | cmp - code/receipts/sharprow.txt"""
from fractions import Fraction as F
from math import ceil,prod
from itertools import accumulate
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,expbounds
from complement import loghi,loglo

R=10**60
D=16
theta=fk.primes_upto(181)[1:41]
assert len(theta)==40 and theta[9]==31
def up(x,d):return (x+d-1)//d
def val(x):return up(x.numerator*R,x.denominator)
def frac(x):return F(x,R)
c=F(394,1000);a0=F(88,100);sc=F(1017,1000)
def nu(n):return prod(F(4,9) if n%(l*l)==0 else F(2,3) for l in theta[:10] if n%l==0)
def mass0(n):return F(nu(n))*prod(F(l,l-1) for l in theta[:10] if n%l==0)
def I(n):return prod(F(4,3) if l<=31 else F(2) for l in fk.factorize(n))
def prefix():
    delta=[1-F(2*l,3*(l-1)) for l in theta[:10]]
    delta2=[F(2*l,9*(l-1)) for l in theta[:10]]
    slope=prod(1-d/l-e/(l*l) for d,e,l in zip(delta,delta2,theta))/2
    err=prod(1+d+e for d,e in zip(delta,delta2))/2
    assert slope<c and (c-slope)*40000>err-a0
    t=F();em=F()
    for n in range(1,40000,2):
        t+=mass0(n)
        em=max(em,t-c*n)
    assert em<a0
    assert expbounds(F(17,1024))[1]<sc
    print("prefix ceil x1e9",*(ceil(x*10**9) for x in [slope,err,em]))
    assert expbounds(F(8),85)[1]<3000
    w=F();mx=F()
    for n in range(1,3001,2):
        w+=I(n)
        mx=max(mx,w/n)
    assert mx<F(1223,1000)
    print("trivial small",ceil(mx*10**6))

def parameters():
    p=F(1);h=F(1);r=F(1)
    yield 0,F(1),F(1),F(1),34
    for l in theta:
        p*=1-F(1,l)
        h*=1-F(1,3*l)-F(2,9*l*l) if l<=31 else 1
        r*=F(23,9) if l<=31 else 2
        yield l,h,r,p,max(34,ceil(D*loghi(l)))

@lru_cache(None)
def kernel():
    n=512*D
    e1=val(expbounds(-F(1,D),48)[1])
    E=[R]
    for i in range(n):E.append(up(E[-1]*e1,R))
    out=[min(up(R+E[i],2),up(4*D*R,D+i)) for i in range(n+1)]
    picks=[(-1,0) if up(R+E[i],2)<=up(4*D*R,D+i) else (-2,0) for i in range(n+1)]
    for j,(l,h,r,p,i0) in enumerate(parameters()):
        if l:
            c0=val(h*p/2)
            u=r+F(l,4)+F(1,2)
            for w in range(n+1):
                v=c0+up(u.numerator*E[w],u.denominator)
                if v<out[w]:out[w]=v;picks[w]=(j,0)
        if l>31:continue
        assert F(i0,D)>loghi(7)
        assert (l==0 or F(i0,D)>loghi(l))
        T=[val(h*2*D/(2*i+D)) for i in range(n//2+1)]
        X=[up(r.numerator*x,r.denominator) for x in E]
        # Each tried i is sufficient. No assumption of global optimality.
        i=i0
        for w in range(2*i0,n+1):
            def bound(t):
                return T[t]+X[w-2*t]+E[w-t]
            while 2*i+2<=w and bound(i+1)<bound(i):i+=1
            if bound(i)<out[w]:out[w]=bound(i);picks[w]=(j,i)
    for j in range(1,n+1):
        if out[j-1]<out[j]:out[j]=out[j-1];picks[j]=picks[j-1]
    if sys.argv[1:]==['--index']:
        for j,(r,i) in enumerate(picks):print(j,r,i,up(out[j]*10**16,R))
    return tuple(out)

def far():
    v=256
    l,h,r,p,_=list(parameters())[10]
    gamma=F(23,50)
    z=gamma*(1+v)-F(1,2)
    assert z>loghi(l) and 1-2*gamma>F(1,v+1)
    # All v>=256.
    e=h/gamma+(1+v)*(r*expbounds(2*z-v,100)[1]+expbounds(z-v,300)[1])
    assert e<F(144,100)
    out=F(144,100)*2*sc*((c+a0)/257+c*loghi(2))
    print('far kernel x1e9, row x1e9',ceil(e*10**9),ceil(out*10**9))
    return out

@lru_cache(None)
def rows():
    k=kernel();cs=[0]+list(accumulate(k))
    Z=49
    assert loghi(Z)<4
    # Keep the s=1 terms up to n=Z separate.
    M=[(ceil(D*loghi(n)) if n>1 else 0,val(mass0(n)/n)) for n in range(1,Z+1,2)]
    m=val((c*Z+a0-sum(mass0(n) for n in range(1,Z+1,2)))/Z)
    assert m>=0
    M.append((ceil(D*loghi(Z)),m))
    trunc=int(D*loglo(Z))
    result=[F(0)]*(8*D)
    for i in range(8*D,512*D):
        small=F(sum(k[i-shift]*w for shift,w in M),R**2)
        tail=c*frac(cs[i+1-trunc]-cs[i//2])/D
        sgt=(sc-1)*((c+a0)*frac(k[i//2])+c*frac(cs[i+1]-cs[i//2])/D)
        result.append(2*(small+tail+sgt))
    return tuple(result)
def run():
    prefix()
    f=far()
    table=rows()
    for lo,hi in zip((8,18,24,30,36,44,50,60,70,80,96,112,128,144,160,192,224,256,320,400),
                     (18,24,30,36,44,50,60,70,80,96,112,128,144,160,192,224,256,320,400,512)):
        y=max(table[lo*D:hi*D])
        print(lo,hi,ceil(10**6*y))
    print("global >=8",ceil(10**9*max(table[8*D:])),ceil(10**9*f))
steps=((0,1223),(8,1211),(44,1208),(50,1190),(60,1133),(70,1084),(80,1045),
       (96,997),(112,962),(128,934),(144,912),(160,894),(192,867),(224,848),(256,833),(320,815))

def integral():
    table=rows()
    for i,(u,k) in enumerate(steps[1:],1):
        stop=steps[i+1][0] if i+1<len(steps) else 512
        assert max(table[u*D:stop*D])<F(k,1000)
    assert far()<F(815,1000) and 255*loglo(2)>176
    for L in [28,80,128,176,255,512]:
        def A(t):return F(L,L+t)*(1+F(1,L+t))
        v=A(0)*steps[0][1]/1000
        for (_,h),(t,g) in zip(steps,steps[1:]):
            v-=(h-g)*A(t)/1000
        print("row log min",L,"ceil x1e12",ceil(v*10**12))
        if L==176:assert v<F(973,1000)
if __name__=='__main__':
    if not sys.argv[1:]:run();integral()
    else:
        assert sys.argv[1:]==['--index']
        kernel()
