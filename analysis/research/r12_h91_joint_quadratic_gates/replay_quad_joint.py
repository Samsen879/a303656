from itertools import product
from replay_quad import F,H,power,R,M

def poly(s,a):
    return [3,0,16*a-3000,0,16*a*500+18*250**2,0,
            16*a*250**2-12*250**3,0,3*250**4]
def mul(u,v,p):
    out=[0]*(len(u)+len(v)-1)
    for i,x in enumerate(u):
        for j,y in enumerate(v):
            out[i+j]=(out[i+j]+x*y)%p
    return out
def rem(a,b,p):
    a=[x%p for x in a]
    while a and a[-1]==0:a.pop()
    while len(a)>=len(b):
        k=len(a)-len(b);c=a[-1]*pow(b[-1],-1,p)%p
        for j,x in enumerate(b):a[k+j]=(a[k+j]-c*x)%p
        while a and a[-1]==0:a.pop()
    return a
def quartic_factors(a,p,even,odd,constant):
    f=[constant,odd[0],even,odd[1],1]
    g=[constant,-odd[0],even,-odd[1],1]
    h=mul(f,g,p)
    assert h==[x*pow(poly(0,a)[-1],-1,p)%p for x in poly(0,a)]
    for P in (f,g):
        assert all(rem(P,[x,1],p) for x in range(p))
        assert all(rem(P,[x,y,1],p) for x,y in product(range(p),repeat=2))

quartic_factors(10,7,-3,(2,3),2)
quartic_factors(50,29,-13,(12,13),6)
Z=(1,3,4,6)
A=lambda s:1+1500*s*s+62500*s**4
D=lambda s:1-250*s*s
assert all(5*H(s,50)==A(s)**2+14*D(s)**4 for s in range(20))
assert [s for s in range(7) if A(s)%7==0]==list(Z)
assert all((3000*s+250000*s**3)*D(s)*H(s,10)%7 for s in Z)
sq={1,2,4}
classes=set()
for e in range(2):
    for a,b,c in product(range(7),repeat=3):
        vals={(a*s*s+b*s+c)%7 for s in Z}
        if e==0:
            if vals&({0}|sq) or c not in ({0}|sq): continue
        else:
            if not vals<=sq or c!=0:continue
        classes.add(min((e,a*u%7,b*u%7,c*u%7) for u in sq))
assert classes=={(0,1,0,4),(0,3,0,0),(1,1,0,0)}
assert power(R,529)==power(M,529)==(1,0)
for num,den,s,want in [(176,81,283,414),(308,5,379,391),(4851,-62,118,506)]:
    assert num*pow(den,-1,529)%529==s
    assert F(s,529)==want and want%23==0
print('Three local discriminant classes, exact degree-four factors, and three mod-529 controls PASS.')
