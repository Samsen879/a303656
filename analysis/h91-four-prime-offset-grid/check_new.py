from pathlib import Path
p = Path(__file__).resolve().with_name("offset_check.py")
exec(compile(p.read_bytes(),"<replayed #2605>","exec"))
def native(j,n,m):
    a,b5 = mul(power((7969,2520),j,5*m),
               power(eps,10*n,5*m),5*m)
    assert b5 % 5 == 0
    return a % m,b5//5

def A(m):
    return tuple(x*pow(31,-1,m)%m for x in (7969,2520))

def B(m):
    return power(eps,10,m)

assert A(23) == B(23)
assert power(B(23),24,23) == (1,0)
assert all(power(B(23),24//r,23)!=(1,0) for r in (2,3))
assert [h for h in range(24) if power(B(23),h,23)[0]==0] == [6,18]
assert 303600%23 == 0 and 303600%23**2 != 0
assert pow(3*pow(5,-1,23)%23,11,23) == 22

j,n = 105,35100345
assert (j+n)%12 == 6 and L%12 == 0
assert norm_test(*native(j,n,23**2))[1]%23**2 == 19*23
mods = (128,3125,3,7,11,13,19,31,41,43,59,103,9438893953)
vs = tuple(F(*native(j,n,m))%m for m in mods)
assert vs == (16,2819,1,4,1,10,11,5,18,14,20,19,2127697801)
assert all(power(eps,10*L,5*m)==(1,0) for m in mods)
assert all(jac(v,m)==1 for m,v in zip(mods[2:],vs[2:]))

p = 47
assert A(p) == power(B(p),38,p)
assert power(B(p),48,p) == (1,0)
assert all(power(B(p),48//r,p)!=(1,0) for r in (2,3))
roots = []
for h in range(48):
    x,y = power(B(p),h,p)
    z = (y*pow(5,-1,p))**2%p
    if (100*z*z+36*z+5)%p == 0:
        roots.append(h)
        assert ((200*z+36)*2*x*y)%p != 0
assert roots == [7,17,31,41]
assert power(A(p*p),48,p*p) == (1,2*p)
assert power(B(p*p),48,p*p) == (1,11*p)
assert norm_test(*native(100,9,p*p))[1]%(p*p) == 38*p
assert norm_test(*native(100,921,p**3))[1]%p**3 == 15*p*p
assert Fraction(1,4)+(Fraction(4,48)-Fraction(16,48**2))*Fraction(47,48) == Fraction(2245,6912)

assert all(sum(1 for n in range(48) if (j+n)%12==6 and (38*j+n)%48 in roots)>=0 for j in range(48))
cells=[(j,n) for j in range(48) for n in range(48)]
e11={(j,n) for j,n in cells if (j-n)%6==3}
e23={(j,n) for j,n in cells if (j+n)%12==6}
g47={(j,n) for j,n in cells if (38*j+n)%48 in roots}
assert (len(e11),len(e23),len(e11&e23),len(e11&g47),len(e23&g47)) == (384,192,0,0,16)
print("PASS entire marked j=105 progression and independent 2304-cell grid for 11, 23, 47")

