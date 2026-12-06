from itertools import product
from quotient_dual import p,q,F,carry
ts=range(1,5)
xs=[carry(((t-6-3*t*t)%p,t*t%p,0,0)) for t in ts]
assert [(g,h) for _,g,h in xs]==[(p**9*t,p**9) for t in ts]
for ws,D,v in [((10,7,10,3),2,8),((1,10,4),1,4)]:
    assert all(sum(a*t**j*g for a,t,(_,g,h) in zip(ws,ts,xs))%q==0
               for j in range(D+1))
    assert sum(a*h for a,(_,g,h) in zip(ws,xs))%q==v*p**9
assert sum(a*t*t*g for a,t,(_,g,h) in zip((1,10,4),ts,xs))%q==2*p**9
n=0
for t,u2,u3 in product(ts,range(p),range(p)):
    u1=t*t%p
    u0=(t-6-3*u1-7*u2-3*u3)%p
    x,g,h=carry((u0,u1,u2,u3))
    assert (g,h)==(p**9*t,p**9) and not any(F(x,p**9))
    assert (g*(3+10*t+5*u1+5*t*u1)-h)%q==0
    n+=1
assert n==484
assert not any(all((a*t+b-t*t)%p==0 for t in ts) for a,b in product(range(p),repeat=2))
assert not any(all((t*(a*t*t+b*t+c)-1)%p==0 for t in ts)
               for a,b,c in product(range(p),repeat=3))
print('Full 484-point native restriction, exact degree/support controls, and failed lifted three-point witness PASS.')
