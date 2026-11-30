from ast import Assign, Name, literal_eval, parse
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path

nodes=parse(Path("sources/pr-1436/verify.py").read_text()).body
params={node.targets[0].id:literal_eval(node.value)
        for node in nodes if isinstance(node,Assign) and isinstance(node.targets[0],Name)
        and node.targets[0].id in {"R","M"}}
R,M=params["R"],params["M"]
assert 2*R>10**110
beta0,beta1=39480499,2496966
assert beta0*beta0-250*beta1*beta1==1
assert (80_000_000-beta0)**2>250*beta1**2

def exp_lower(x,degree=55):
    return sum((F(x)**j/factorial(j) for j in range(degree+1)),F(0))

assert exp_lower(19)>80_000_000
assert exp_lower(1,4)>F(8,3) and 5<F(7,3)**2
assert exp_lower(6)>max(185,366) and exp_lower(7)>732
assert exp_lower(F(7,3))>10 and exp_lower(4)>40
assert F(7,5)*30**6*3**4*F(7,4)*4**2*(1+2)<10**16
assert F(7,4)**2>3
assert 16*10**18*7*62<7*10**21
assert 16*10**18*(1+10**80)*263*10**8<10**110
assert 7+2*10**80<10**110 and 6+2*10**80<10**110-1
print("MATVEEV numerical field factor p=3 D=4; log ceilings and comparison endpoints certified")

def mul(x,y,q):
    a,b=x
    c,d=y
    return (a*c+250*b*d)%q,(a*d+b*c)%q

def pell_power(exponent,q):
    acc=(1,0)
    for digit in bin(exponent)[2:]:
        acc=mul(acc,acc,q)
        if digit=="1":
            acc=mul(acc,(beta0,beta1),q)
    return acc

r=185
D=10*r*r
L=275*r**4+90*r*r-4
assert (D,L)==(342250,322124502121)
print("NATIVE",D,L)
for p,want in ((7,2),(19,5),(31,20),(4259,3210)):
    assert all(p%j for j in range(2,isqrt(p)+1))
    q=p*p
    assert pell_power(M,q)==(1,0)
    z=pell_power(2*R,q)[1]
    scalar=(500*r*r*z*z+L)%p
    assert scalar==want
    roots=[a for a in range(p) if (a*a-scalar)%p==0]
    assert len(roots)==2 and roots[0]>0
    print("UNIT_SQUARE",p,scalar,*roots)
    if p==4259:
        assert (2*(500*z**4+180*z*z)+73)%q==p*4017
        print("E73",q,p*4017)
