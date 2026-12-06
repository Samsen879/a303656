from pathlib import Path
f=Path(__file__).resolve().with_name("check_new.py")
exec(compile(f.read_bytes(),str(f),"exec"))
def normalized(m): return A(m),B(m)
def value(a,b): return norm_test(a,b)
pair=native
from math import lcm

p = 199
assert all(p%i for i in range(2,isqrt(p)+1))
a,b = normalized(p)
assert a == power(b,45,p) and power(b,99,p) == (1,0)
assert all(power(b,99//r,p) != (1,0) for r in (3,11))
a2,b2 = normalized(p*p)
assert power(a2,99,p*p) == (1,45*p)
assert power(b2,99,p*p) == (1,16*p)
assert 72**2%p == 10
states = [power(b,h,p) for h in (16,41,58,83)]
Z = [(x+72*y)**2%p for x,y in states]
assert Z == [32,122,31,56]
assert all((z**4+356*z**3+49286*z*z+356*z+1)%p == 0 for z in Z)
for x,y in states:
    z = (y*pow(5,-1,p))**2%p
    assert ((200*z+36)*2*x*y)%p != 0

j,n = 99,35101060
S = lcm(L,99)
assert (j-n)%6==5 and (j+n)%12==7 and (38*j+n)%48==22
assert (45*j+n)%99==16 and power(b2,p*S,p*p)==(1,0)
def V(n,m):
    return value(*pair(j,n,m))[1]%m

assert V(n,p*p) == 74*p
assert (V(n+S,p*p)-V(n,p*p))%(p*p) == 49*p
assert (-74*pow(49,-1,p))%p == 165
assert V(n+165*S,p**3) == 45*p*p
mods = (128,3125,3,7,11,13,19,31,41,43,59,103,9438893953)
vals = (100,2646,1,2,9,12,6,4,25,9,15,100,3317988009)
assert tuple(value(*pair(j,n,m))[0]%m for m in mods) == vals
assert all(power(eps,10*S,5*m)==(1,0) for m in mods)
assert vals[0]//4%8==1 and vals[1]%5==1
assert all(pow(v,(m-1)//2,m)==1 for m,v in zip(mods[2:],vals[2:]))
u = Fraction(1,4)+(Fraction(1,12)-Fraction(1,96))*Fraction(47,48)
assert Fraction(2245,6912)+Fraction(4,99)*Fraction(199,200)*(1-u) == Fraction(8030773,22809600)

counter=[0]*5
for j0 in range(1584):
    for h0 in (16,41,58,83):
        for n0 in range((h0-45*j0)%99,1584,99):
            e1=(j0-n0)%6==3
            e2=(j0+n0)%12==6
            e3=(38*j0+n0)%48 in (7,17,31,41)
            counter[0]+=1
            counter[1]+=e1 or e2
            counter[2]+=e3 and not(e1 or e2)
assert Fraction(counter[1],counter[0])+Fraction(counter[2],counter[0])*Fraction(47,48)==u
print("PASS exact four-prime gate, progression, deep controls, and joint base-clock count",counter[:3])
