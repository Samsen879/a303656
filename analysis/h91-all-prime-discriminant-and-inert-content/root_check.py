"""Independent finite character counts and frozen inert progression controls."""
from fractions import Fraction as F
from runpy import run_path
c=run_path('h91_all_prime_discriminant.py')
d=run_path('h91_first_joint_odd_veto.py')
for p in (3,7,13,17):
    q=p**4
    sq={a*a%p for a in range(1,p)}
    epsilon=1 if 11%p in sq else -1
    for depth in range(4):
        for w in (1,next(j for j in range(2,p) if j not in sq)):
            accepted=boundary=0
            for x in range(q):
                a=(x*x-p**depth*w)%q
                if not a:
                    boundary+=1
                    continue
                e=0
                while a%p==0:
                    a//=p
                    e+=1
                accepted+=int(e%2==0 and (1 if a%p in sq else -1)==epsilon)
            assert accepted<=q*c['mass'](p,depth,w)<=accepted+boundary
p,T=10079,50788081
assert T==5039*p and d['pell'](d['S']*T,p*p)==(1,0)
for u in range(8):
    z=d['pell'](d['E']+d['S']*(3043+T*u),p*p)[1]
    assert d['W'](z)%(p*p)==p*4026
z=d['pell'](d['E']+d['S']*6982058,p**4)[1]
w=d['W'](z)//(p*p)%p
assert w==9756
squares={11*y*y%p for y in range(p)}
assert sum((x*x-100*w)%p in squares for x in range(p))==5041
assert F(127,150)*F(11,24)==F(1397,3600)
print('PASS: 32 signed character cases, eight odd-veto progression points and exact normalized digit count')
