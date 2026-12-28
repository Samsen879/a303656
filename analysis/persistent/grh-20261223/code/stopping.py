"""Here: python3 -I -B -S code/stopping.py
Prime intervals forced by a stopped divisor. All costs round outward.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from slackstep import S,top,fk
from linegrid import pw
from complement import loghi
L=F('.693147')
def riemann():
    # Certify log p without a large log table.
    # use 128 binary subdivisions in a power, then rational bounds for log 2.
    order=[]
    for p in fk.primes_upto(1<<16):
        k=(p**128).bit_length()-(p==2)
        t=p
        while t<1<<16:
            order.append((t,k-int(p!=2),k));t*=p
    order.sort()
    a=b=0
    D=128*10**6
    n=0;worst=F(0)
    for t,v,w in order+[(1<<16,0,0)]:
        if t>=16:
            for l,r in ((a,b),(a+v,b+w)):
                # Test lower and upper before or after the jump by integers.
                bound=max(t*D-l*693147,r*693148-t*D)
                assert (bound*100)**4<(45*D)**4*t**3
                worst=max(worst,F((bound*100)**4,(45*D)**4*t**3));n+=1
        a+=v;b+=w
    print('RH small psi endpoints',n,'worst fourth-power ratio x1e6',ceil(worst*10**6))
@lru_cache(None)
def box(y,c):
    # Width at most c/8. Return L1, error, and ramp integrals.
    assert y>=4 and c>0
    t=F(c,8)
    z=F('.45')*pw(-y,4)
    m=F(1<<y,(1<<y)-1)
    a=pw(c,8);b=pw(3*c,32)
    # Sum of reciprocals of p-1 and count divided by 2^x.
    raw=m*(loghi(1+t/y)+5*z/(L*y))
    count=(a-1+z*(1+b))/(y*L)
    # integral_0^t U(v) dv, log(1+v/y) <= v/y
    araw=m*(t*t/(2*y)+5*z*t/(L*y))
    acount=((a-1)/L-t+z*(t+4*(b-1)/(3*L)))/(y*L)
    q=F(315,100)+F(27,1000)*t
    return tuple(ceil(v*S) for v in (raw,count*q,araw,acount*q))
@lru_cache(300000)
def envelope(y,i,c,kind):
    # t>=0 normalized l1 and error; kind 0 = one, 1 = divide i, 2 = ramp
    if kind==0:
        a,b,_,_=box(y,c)
    elif kind==1:
        v,w,_,_=box(y,c)
        a=top(v,i);b=top(w,i)
    else:
        _,_,v,w=box(y,c+kind)
        a=top(8*v,i*kind);b=top(8*w,i*kind)
    return a,b
@lru_cache(200000)
def credit(B,i,delta,y,K):
    # delta=ceil(8*(H1-2u)); c=upper number of eighth bits beyond the remaining length.
    c=min(8*(B-y),top(delta-8*(i-1)*y,i))
    if c<=0:return 0,0
    if y<4 or c>112:return 10*S,10*S
    # Free and signed. The latter has 3 not dividing C*d and the new prime >16.
    p=r=10*S
    options=[(c,0),(8*(B-y),1)]
    if i>=2:options.extend([(c,8),(c,12)])
    for z,k in options:
        if z>160:continue
        a,b=envelope(y,i,z,k)
        p=min(p,top(19*a,20)+top(b,K))
        r=min(r,top(19*a,40)+top(b,K))
    return p,r
def constants():
    assert F(602,100)*(F(1,2)+(F(121,10)-7)/224)<F('3.15')
    assert F(602,100)/224<F('.027')
    assert (64*15)**10*20**5<2**121
    assert F(693147*224,10**6)>128
    assert F(13,4)*L>F(9,4)
    print('stopping constants PASS')
def check():
    constants();riemann()
    for B,i,D,K in [(22,3,58,7),(30,2,54,1),(38,2,62,3),(48,3,66,3)]:
        w=[credit(B,i,8*D,y,K) for y in range(B)]
        print('B i delta K discounted free/signed per 1000',B,i,D,K,
              *(str(y)+'='+str(top(p*1000,S))+'/'+str(top(r*1000,S))
          for y,(p,r) in enumerate(w) if 0<p<19*S/20))
if __name__=='__main__':check()
