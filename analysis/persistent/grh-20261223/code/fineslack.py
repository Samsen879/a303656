"""Here: python3 -I -B -S code/fineslack.py
Eighth-bit recursion with a cut on higher powers and an integer alternative.
"""
import sys
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from math import ceil,isqrt
from time import process_time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from edgeweight import fk,top,S,mass
from linegrid import pw
from bycount import money,G
from slackstep import recursion
R=8
U=124
@lru_cache(None)
def p2(k,r=R):
    v,y=divmod(k,r)
    t=ceil(S*pw(y,r))
    return t<<v if v>=0 else top(t,1<<(-v))
def constants():
    L=F('.693147')
    assert F('6.02')*(F(1,2)+F('5.1')/224)<F('3.15')
    assert F('6.02')/224<F('.027')
    assert 3**2>2**3
    c=1+F('.45')*pw(-7,2)+F('1.39')*(pw(-28,6)+pw(-84,10)+F(28,3)*pw(-10,1))
    assert c<F('1.61')*L
    assert F('5.62')*F('1.5')*F('.95')<F('8.01')
    assert F('4.22')>F('1.5')*F('2.81')
    assert F('3.15')+F('.027')*42<F('1.88')*4
    assert F('6.02')*(F(4,3)+F(13,224))<F('8.5')
    print('power constants PASS')
@lru_cache(1)
def raw():
    # 0=first powers, 1=higher. Second channel for 3.
    t=[[0]*(U*R+1) for _ in range(4)]
    for p in fk.primes_upto(1<<18)[1:]:
        log=(p**64).bit_length()
        q=p
        while q<1<<U:
            k=(q**R).bit_length()
            h=int(p==3)+2*int(q>p)
            t[h][k]+=top(log*S,64*(q//p)*(p-1))
            if p>1<<16:break
            q*=p
    # Higher powers of p>2^16, one 1/8-bit bin at a time.
    # Include a superset of all p^v in the bin, and use its upper endpoint.
    for k in range(32*R+1,U*R+1):
        t[2][k]+=top(422*p2(2-k,2*R),100)
    return t
@lru_cache(40)
def coins(B):
    assert 18<=B<=48
    v,w,x,y=[a[:] for a in raw()]
    for k in range(18*R+1,B*R+1):
        v[k]+=ceil(S*k*mass(k,1,k==B*R)/R)
    first=[(i,v[i],w[i]) for i in range(1,R*B+1) if v[i]+w[i]]
    rest=[(i,x[i],y[i]) for i in range(1,R*U+1) if x[i]+y[i]]
    return first,rest
@lru_cache(None)
def err(k):
    # Slack k/R. For k<0 this includes the positive overshoot.
    return top((3150*R+27*max(0,-k))*p2(-k),1000*R)
@lru_cache(None)
def over(E,k):
    # E bounds log2(j)+2h. Sum of errors for the powers above the cutoff.
    m=161 if k+R*E>=30*R else 281
    # 2*m/100 * sqrt(1.88 * (3.15 + .027E)) * 2^((E-k/R)/2).
    a=isqrt(top(4*m*m*188*(3150+27*E)*S*S,10**9))+1
    return top(a*p2(E*R-k,2*R),S)
@lru_cache(200)
def rec(B,H,E):
    assert H>=100 and 1<=E<=42
    a=top(19*S,20);b=top(19*S,40)
    m=B*R
    A,V=coins(B)
    x=[a+err(k) for k in range(-m,0)]
    y=[b+err(k) for k in range(-m,0)]
    for k in range(U*R+1):
        z=err(k);w=min(a+z,x[-1]);f=min(b+z,y[-1])
        if k>=m-12*R:
            d=H*R+k
            o=top(801*p2(-k,2*R),100)
            g=top(over(E,k)*R,d)
            if k>=m:g=min(g,top(25*p2(m-k),2*B))
            t=m+k
            e=q=o*S
            for i,v,u in A:
                c=x[t-i]
                e+=(v+u)*c
                q+=v*y[t-i]+u*c
            if e*R<d*S*w or q*R<d*S*f:
                for i,v,u in V:
                    if i>k:break
                    c=x[t-i]
                    e+=(v+u)*c
                    q+=v*y[t-i]+u*c
                w=min(w,top(e*R,d*S)+g)
                f=min(f,w,top(q*R,d*S)+g)
        assert 0<f<=w<=2*f
        x.append(w);y.append(f)
    return x[m:],y[m:]
def params(j,l,B):
    u,r,_,_=money(j,l,B)
    H=((j-1-u)*G-l-30-r)//G
    p=(j-1).bit_length()
    E=p+top(2*(l+30),G)
    return u,r,H,E
def run():
    constants()
    j=236
    for B in [18,22,26,30,34,38,42,48]:
        l=(6 if B<=26 else 7 if B<=36 else 9)*G
        u,r,H,E=params(j,l,B)
        x,y=rec(B,H,E)
        _,_,z,a=money(j,l,B)
        w,f=recursion(B,z,a)
        t=[B-2,B,B+2,B+8,int((B+u)/2),u]
        print(j,B,'H E',H,E,'signed x1e8',*(str(i)+'='+
              str(top(f[i]*10**8,S))+'/'+str(top(y[i*R]*10**8,S)) for i in t),flush=True)
if __name__=='__main__':run()
