"""Here: python3 -I -B -S code/slackstep.py
Two columns of upper bounds indexed by bits left for extra prime powers.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from edgeweight import S,fk,top,mass
from charged import G
from powerwalk import constants,lg
from intervalmass import table
# Values in units of 1/S unless stated otherwise.
@lru_cache(1)
def coins():
    v=[0]*65;w=v[:];x=v[:];y=v[:]
    for p in fk.primes_upto(1<<18)[1:]:
        t,r=(w,y) if p==3 else (v,x)
        k=p
        a=(p**64).bit_length()
        while k<1<<64:
            z=top(S*a,64*(k//p)*(p-1))
            t[k.bit_length()]+=z
            if k==p:r[k.bit_length()]+=z
            if p>1<<16:break
            k*=p
    return v,w,x,y
@lru_cache(None)
def factors(B):
    assert 18<=B<=64
    v,w,x,y=(t[:B+1] for t in coins())
    for k in range(145,8*B+1):
        z=ceil(k*mass(k,1,k==8*B)*S/8)
        v[(k+7)//8]+=z;x[(k+7)//8]+=z
    return [(v[i],w[i],x[i],y[i],i) for i in range(2,B+1)]
@lru_cache(None)
def rootpow(k):
    return isqrt(((23*S)**2<<max(0,k))>>max(0,-k))+1
@lru_cache(4096)
def recursion(B,H,E):
    assert H>=100 and 0<E<=400
    A=factors(B)
    extra=constants()[0][B]+top(41*27*S,10**6)
    x=[];y=[]
    a0=top(19*S,20);a1=top(19*S,40)
    for n in range(257):
        a=top(315*S,100*(1<<n))
        b=a0+a
        c=a1+a
        if n:
            b=min(b,x[-1]);c=min(c,y[-1])
        if n>=B:
            # All small prime powers. Only the overflow sees the integrated error.
            t=0;u=0
            for r,s,_,_,i in A:
                t+=(r+s)*x[n-i]
                u+=r*y[n-i]+s*x[n-i]
            z=top(25*S,2*B*(1<<(n-B)))
            b=min(b,top(t+extra*S,(H+n)*S)+z)
            c=min(c,b,top(u+extra*S,(H+n)*S)+z)
        if n<=B+12:
            # One step for first powers, integer count cap for the rest.
            z=rootpow(E-n)+top(15*S*(1<<B),2<<n)+top(106*S,100)
            if z<(H+n)*b:
                t=u=0
                for _,_,r,s,i in A:
                    f=min(x[n-i],a0) if i<=n else a0
                    g=min(y[n-i],a1) if i<=n else a1
                    t+=(r+s)*f
                    u+=r*g+s*f
                b=min(b,top(t+z*S,(H+n)*S))
                c=min(c,b,top(u+z*S,(H+n)*S))
        assert 0<c<=b<=2*c
        x.append(b);y.append(c)
    return x,y
def indices(j,H0,u,K):
    h=j*G-H0
    u0=u+(K.bit_length()-1)
    H=(H0//G-1-u0)//8*8
    E=top(2*h,G)+(j-1).bit_length()
    return H,E,u0
@lru_cache(140000)
def short(B,H,E,u0,t):
    assert 0<t<u0<=256
    A,D,L,R,_=table()[8*B]
    x,y=recursion(B,H,E)
    # Tail summation by parts over the common two-sided length distribution.
    m0=A[0]-L[t];m3=D[0]-R[t]
    a=(m0+m3)*x[u0];b=m0*y[u0]+m3*x[u0]
    for i in range(1,t+1):
        m0=A[i-1]-L[t];m3=D[i-1]-R[t]
        assert m0>=0 and m3>=0
        dx=x[u0-i]-x[u0-i+1]
        dy=y[u0-i]-y[u0-i+1]
        a+=(m0+m3)*dx
        b+=m0*dy+m3*dx
    return top(a,S),top(b,S)
def tests():
    a=F(602,100)*F(1623,1000)
    assert a*(1+F(3,2*111))*(1+F(64+10,224)-F(3*121,16*224))<F(25,2)
    assert F(41*27,10**6)==F('4.1')*F('.00027')
    assert (1+F('.45')/22)/F('.693147')<F('1.48')
    assert F('6.02')*(F(1,2)+F(77,224))<F('5.08')
    assert F('6.02')*(F(4,3)+F(13,224))<F('8.5')
    assert F('.693148')/F('.3691')<F('1.88')
    assert F('1.39')*F('1.4')/F('.693147')<F('2.81')
    assert (2*F('2.81'))**2*F('1.88')*F('8.5')<23**2
    small=[]
    for p in fk.primes_upto(512)[1:]:
        k=p*p
        while k<1<<18:
            small.append((k,lg(p)));k*=p
    t=0
    for k,v in sorted(small):
        t+=v
        assert t*t<k*F('2.81')**2
    c=F('.45')*F(1,22)
    assert (1+c)/F('.693147')*F('5.08')<F('7.5')
    print('constants and small powers',len(small),'PASS')
    for b in (18,22,26,30,34,38,42,46,48,64):
        A=factors(b)
        z=sum(v+w for v,w,_,_,_ in A)
        assert z<(b+3)*S
        x,y=recursion(b,136,23)
        print('B x1e9 step sum, free, signed n=88 64 32 B-3',b,top(z*10**9,S),
              *[top(V[n]*10**9,S) for n in (88,64,32,b-3) for V in (x,y)],flush=True)
if __name__=='__main__':tests()
