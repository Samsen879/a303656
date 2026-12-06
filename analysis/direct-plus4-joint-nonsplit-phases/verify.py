from math import gcd

def mul(a,b,L,m):
    y,z = a
    u,v = b
    return (y*u+L*z*v)%m, (y*v+z*u)%m

def power(a,n,L,m):
    b = (1,0)
    while n:
        if n&1:
            b = mul(b,a,L,m)
        a = mul(a,a,L,m)
        n //= 2
    return b

def gate(a,n,L,m,e):
    z = power(a,n,L,m)[1]
    return (500*z**4+180*z*z+e)%m

good,bad,wild = (384,952),(958,325),(462,232)
V = (2937,27567)
assert mul(bad,(1,31),373,961) == wild
for U,L,m,h in [(good,373,961,30),(bad,373,961,30),
                (wild,373,961,930),(V,15531,179**2,180)]:
    assert (U[0]**2-L*U[1]**2)%m == 1
    assert power(U,h,L,m) == (1,0)
    assert all(power(U,h//q,L,m)!=(1,0)
               for q in (2,3,5,31) if h%q==0)
assert {n for n in range(90) if gate(V,n,15531,179**2,32)%179==0} == {29,61}
assert gate(good,29,373,961,9) == 781
assert all(gate(bad,n,373,961,9)==186 for n in (29,61))
assert [29+90*j for j in range(31)
        if gate(wild,29+90*j,373,961,9)==0] == [1379]
assert gate(V,29,15531,179**2,32) == gate(V,1379,15531,179**2,32) == 29535
print("same-order pass, obstruction, and depth-two repair verified")

from fractions import Fraction as F
from math import isqrt

def add(P,Q,a,b):
    if P is None:
        return Q
    x,y = P
    u,v = Q
    if x==u and y==-v:
        return None
    s = (3*x*x+2*a*x+b)/(2*y) if P==Q else (v-y)/(u-x)
    z = s*s-a-x-u
    return z,s*(x-z)-y

def times(n,P,a,b):
    Q = None
    while n:
        if n&1:
            Q = add(Q,P,a,b)
        P = add(P,P,a,b)
        n //= 2
    return Q

def red(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m


Q=(F(16),F(-144))
T=times(6,Q,140,-1200)
assert red(-T[0]/T[1],961)==13*31
x,y=times(13,(F(25),F(100)),-70,1525)
a,b=isqrt(x.numerator),isqrt(x.denominator)
assert x==F(a*a,b*b)
L=5-(y/(2*x))**2
D=L*(2*a*b)**2
assert D.denominator==1 and D>0 and D.numerator.bit_length()==607
assert isqrt(D.numerator)**2!=D
assert red(L,961)==373 and red(L,179**2)==15531

for r,d,generator,c,allowed in (
    (8,91,(35,10),8,{1:8,2:4}),
    (13,137,(73,1),29,{1:14}),
    (16,55,(45,1),24,{1:9,2:12,3:8,6:4}),
    (22,23,(56,2),21,{1:6,3:7})
):
    assert (generator[0]**2-d*generator[1]**2)%179==1
    assert power(generator,180,d,179)==(1,0)
    assert all(power(generator,180//k,d,179)!=(1,0) for k in (2,3,5))
    assert {n for n in range(90) if not gate(generator,n,d,179,32)}=={c,(-c)%90}
    for B in range(90):
        gg=gcd(B,90)
        exps=[n for n in range(90) if B*n%90 in {c,(-c)%90}]
        if gg not in allowed:
            assert not exps
        else:
            assert exps and (90//gg)%15==0 and c//gg%15==allowed[gg]
            a=(c//gg)*pow(B//gg,-1,15)%15
            assert {n%15 for n in exps}=={a,(-a)%15}
for row in (1,2,3):
    x,y=times(row,Q,140,-1200)
    for j in range(31):
        l=red((20-x)/4,961)-red(y,961)*13*31*j*pow(2,-1,961)
        root=next(w for w in range(1,31) if (w*w-l)%31==0)
        got={}
        for s in range(15):
            e=pow(3,s,31); ei=pow(e,-1,31)
            u,z=(e+ei)*16%31,(e-ei)*pow(2*root,-1,31)%31
            U,Z=power((u,z),31*pow(31,-1,30),l,961)
            assert (U*U-l*Z*Z)%961==1
            g=(500*Z**4+180*Z*Z+9)%961
            if g%31==0:
                assert (U*(2000*Z**3+360*Z))%31
                got[s]=g//31
        want=({4:(25+6*j)%31,11:(25+6*j)%31,7:j,8:j} if row==1 else
              {3:(24+29*j)%31,12:(24+29*j)%31} if row==2 else {7:0,8:0})
        assert got==want,(row,j,got,want)
print("literal chart and both complete local tables checked")
