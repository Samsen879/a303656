from fractions import Fraction as F
w=145136801226917022041956472894336429954
a0,b0,c0=11000*w*w+35600*w-15989,40000*w*w-492800,-640000
u,v=F(3*b0-a0*a0,3),F(2*a0**3-9*a0*b0+27*c0,27)
J,T=-27*v,F(11*(391600*w+782401),3)
D,Delta=J*T,-4*u**3-27*v*v

def mod(x,p):
    a,b=F(x).as_integer_ratio()
    return a*pow(b,-1,p)%p
def chi(x,p):
    return {0:0,1:1,p-1:-1}[pow(mod(x,p),(p-1)//2,p)]
def f(x):
    return x**3+u*x+v

assert all(mod(f(x),19) for x in range(19))
assert chi(Delta,7)==-1
assert mod(D,29**2)==24*29 and mod(v,29)==0 and v
assert chi(-u/3,29)==-1

for p,want in ((17,(-5,5)),(59,(4,-4))):
    assert mod(D*Delta,p)
    assert tuple(-sum(chi(s*f(x),p) for x in range(p))
                 for s in (J,T))==want

p=29
U=mod(u,p)
assert U==22
cube={a**3%p:a for a in range(p)}
assert len(cube)==p
roots=[m for m in range(p) if not mod(f(m),p)]
assert roots==[0,6,23] and all((3*m*m+U)%p for m in roots)
rows=0
for m in range(p):
    a=cube[mod(f(m),p)]
    assert (3*(a*a-m*m)-U)%p
    if a:
        b=((m*m+U*pow(3,-1,p))*pow(a,-1,p)-a)%p
        c=b*b*pow(3*a,-1,p)%p
        ell=(m-a-b-c)%p
        assert (c*(c+b)-ell*ell)%p
        rows+=1
assert rows==26
print("PASS")
