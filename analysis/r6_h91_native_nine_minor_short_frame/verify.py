from math import gcd,prod
from pathlib import Path
import re
here=Path(__file__).resolve().parent
E,S = map(int,re.findall('"([0-9]+)"',(here/'frozen.inc').read_text()))
g=gcd(E,S);B=S//g
u,v=(8,54*(E%S)),(0,54*S)
sq=lambda a:sum(x*x for x in a)
while True:
    if sq(v)<sq(u):u,v=v,u
    k=(2*sum(x*y for x,y in zip(u,v))+sq(u))//(2*sq(u))
    if k==0:break
    v=tuple(y-k*x for x,y in zip(u,v))
bb=[(x//8,y//54) for x,y in (u,v)]
if bb[0][0]*bb[1][1]-bb[0][1]*bb[1][0]==S: bb[1]=(-bb[1][0],-bb[1][1])
assert bb[0][0]*bb[1][1]-bb[0][1]*bb[1][0]==-S
a,b=bb[0];c,d=bb[1]; bb.append((a+c,b+d))
assert all((x*E-y)%S==0 for x,y in bb)
assert [(abs(x).bit_length(),abs(y).bit_length()) for x,y in bb]==[(402,396),(396,400),(402,400)]

def mul(x,y,n):
    a,b=x;c,d=y
    return ((a*c-49284*b*d)%n,(a*d+b*c-356*b*d)%n)
def sub(x,y,n): return ((x[0]-y[0])%n,(x[1]-y[1])%n)
def D(k,t,n):
    x,y=(2,0),t
    for b in bin(abs(k))[2:]:
        w=sub(mul(x,y,n),t,n)
        if b=='0':x,y=sub(mul(x,x,n),(2,0),n),w
        else:x,y=w,sub(mul(y,y,n),(2,0),n)
    return x
t1=(4*39480499**2-2,0)
def N(v):
    a,b=v
    return a*a-356*a*b+49284*b*b
def U(i,n):
    a,b=bb[i]
    return sub(D(a,(0,1),n),D(b,t1,n),n)
for filename in ('m1.txt','m2.txt'):
    P=prod(int(x.split()[1]) for x in (here/filename).read_text().splitlines()
           if x and x.split()[0].isdigit())
    R=gcd(P,N(U(0,P)))
    assert R==48929 and 113*433==R
    assert N(U(2,R))%R==24946 and gcd(24946,R)==1
    for p in (113,433):
        assert D(g,t1,p)==(2,0)
    print(filename,P.bit_length(),R,N(U(2,R))%R)
for p in (2,5):
    R=p**5; n=N(U(0,R))
    assert n%p**4==0 and n%p**5
    print("valuation",p,4)
assert 2*max(8*abs(a),54*abs(b))+4<2**406
assert 7*abs(a)>54*abs(b)+4 and 14*abs(a)-4>2**405
print("PASS native weighted basis, both original period envelopes and exact 2/5 reads")
