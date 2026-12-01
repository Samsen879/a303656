from math import isqrt
from pathlib import Path
from runpy import run_path
import sys
root=Path(__file__).resolve().parent
q=run_path(str(root/'verify_axes.py')); z=run_path(str(root/'stock13.py'))
A,S,B=q['A'],q['S'],q['B']; V=isqrt(2*B*B+25); H=A*S
assert H%169==130
case=[(int(a['a_hex'],16),a['q']*3**e*q['cover_plus'](a['J']) if 'cover_plus' in q else 0)
      for a,e in []]
from math import prod
case=[(int(a['a_hex'],16),a['q']*3**e*prod(q['phi_at_3'](j) for j in a['J']))
      for a,e in zip(q['axes'],(19486,21179))]
case.append((z['aa'][0],z['d']))

def div(x,y):
    q,r=divmod(x,y); assert r==0;return q
def checked_root(n):
    if n<0: return None
    r=isqrt(n); return r if r*r==n else None
def inverse(H,N):
    r=checked_root(N); t=checked_root(N+676*H)
    if r is None or t is None or (t+r)%2:return set()
    m,l=(t+r)//2,(t-r)//2
    return {(x//169,y,x-y) for x,y in ((m,l),(l,m)) if x>0 and y>0 and x%169==0}
def rd(a,d,check=True):
    s,t=div(A,a),div(S,d)
    X,Y=169*a*d,s*t
    assert X*Y==169*H
    N=(X-Y)**2
    assert inverse(H,N)=={(a*d,s*t,X-Y)}
    if not check:return N,(X,Y,s,t)
    assert X%2197==0 and X%28561!=0 and Y%13!=0 and (s-8*t)%13==0
    x=div(3*s+2*t-13*(3*a+2*d),26);y=div(-2*s+3*t-13*(-2*a+3*d),26)
    U=B+2*(x*x+y*y)
    return N,U
signs=[]
for a,d in case:
    N,U=rd(a,d)
    X,Y=169*a*d,div(A,a)*div(S,d)
    assert B<U<=V and U%64==27 and U%3==2
    signs.append(1 if X>Y else -1)
    print(U%2**32,signs[-1])
assert signs==[1,-1,1]
for a,d in case:
    x,y=(a//13,d)
    assert a%13==0
    N,(X,Y,s,t)=rd(x,y,False)
    assert X%2197!=0 and Y%13==0 and (s-8*t)%13!=0
    if d%27==0 and A%(27*a)==0:
        N1,U=rd(27*a,d//27)
        assert N1==rd(a,d)[0] and U>V
assert inverse(338,169**2)=={(1,338,-169),(2,169,169)}
print("PASS actual signed and adverse inverse")
