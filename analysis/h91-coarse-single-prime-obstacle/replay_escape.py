from pathlib import Path
f=Path(__file__).resolve().with_name("replay_coupled.py")
exec(compile(f.read_bytes(),str(f),"exec"))
residue=phase
vals=tuple(fvals)
T, D = p*q*S, p*p*q*q*S
ne = n2
def V(n1,m):
    return residue(j,n1,m)[1]

assert (V(n+p*S,p**3)-V(n,p**3))%p**3 == 49*p*p
assert -190*pow(49,-1,p)%p == 187
assert (V(ne+T,q**3)-V(ne,q**3))%q**3 == 4509*q*q
assert -687*pow(4509,-1,q)%q == 2101
assert power(B(p**3),D,p**3)==power(B(q**3),D,q**3)==(1,0)
assert [V(ne,r) for r in (3,7,11,23,31,4799)] == [2,5,4,2,9,665]

r = 619
assert all(r%i for i in range(2,isqrt(r)+1))
assert power(B(r),124,r)==(1,0)
assert all(power(B(r),124//h,r)!=(1,0) for h in (2,31))
assert power(B(r*r),124,r*r)==(1,325*r)
assert 124//gcd(124,2*p*S)==31
assert [h for h in range(31) if V(ne+p*S*h,r)==0]==[0]
assert V(ne,r*r)==323*r and V(ne+D,r)==536
assert (V(ne+31*D,r*r)-V(ne,r*r))%(r*r)==558*r
assert -323*pow(558,-1,r)%r==604
n3 = ne+604*31*D
assert [V(n3,h**3) for h in (p,q,r)]==[182*p*p,687*q*q,565*r*r]
assert tuple(residue(j,n3,m)[0] for m in mods)==vals
assert Fraction(1,31)*Fraction(r,r+1)==Fraction(619,19220)

assert n3==4721701193362306456054040509085710960
assert 356**2-4*49284==-70400
assert [v*v+356*v+49284 for v in (2,-2)]==[50000,48576]
assert 2+49286==49288 and 2-49286==-222**2
print("PASS coarse clock, two exceptional-lift digits and actual triple-even native address")
