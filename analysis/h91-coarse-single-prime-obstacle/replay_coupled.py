from pathlib import Path
f=Path(__file__).resolve().with_name("replay199.py")
exec(compile(f.read_bytes(),str(f),"exec"))
def normroot(x,y,m):
    z=(y*pow(5,-1,m))**2%m
    return (100*z*z+36*z+5)%m,z
def phase(j,n,m):
    a,b=native(j,n,m)
    f,v,w=norm_test(a,b)
    return f%m,v%m,w%m
p, q = 199, 6367
S, J = lcm(L,99), 13*lcm(L,99)
m = 32*p
assert all(q%d for d in range(2,isqrt(q)+1))
assert q%4==3 and q+1==m and gcd(S,p*q)==1
assert A(q)==power(B(q),549,q) and power(B(q),m,q)==(1,0)
assert all(power(B(q),m//r,q)!=(1,0) for r in (2,p))

labels = (671,2513,3855,5697)
assert [h%32 for h in labels]==[31,17,15,1]
assert all(normroot(*power(B(q),h,q),q)[0]==0 for h in labels)
assert all((100*z*z+36*z+5)%q==0 for z in (6353,523))
assert pow(25*523%q,(q-1)//2,q)==q-1
assert power(B(q*q),m,q*q)==(1,1307*q)

aa,bb,ee,ff = 45*(J//99)%p,16*(S//99)%p,549*J%p,S%p
det = (aa*ff-bb*ee)%p
assert det==90
r = (60*ff-53*bb)*pow(det,-1,p)%p
s = (53*aa-60*ee)*pow(det,-1,p)%p
assert (r,s)==(67,70)
j,n = 99+J*r,35110960+S*s
assert (549*j+n)%m==671
assert phase(j,n,p**3)[1]==190*p*p
assert phase(j,n,q*q)[1]==3904*q
assert power(A(p*p),p*q*J,p*p)==power(A(q*q),p*q*J,q*q)==(1,0)
assert power(B(q*q),p*q*S,q*q)==(1,0) and gcd(q*S,m)==32
assert phase(j,n+q*S,p*p)[1]==150*p
assert phase(j,n+q*S,q)[1]==2595

n2 = n+475*p*S
assert phase(j,n2,p**3)[1]==182*p*p
assert phase(j,n2,q**3)[1]==687*q*q
assert phase(99,35101060,p*p)[1]==74*p
assert phase(99,35101060+165*S,p**3)[1]==45*p*p

assert (j,n) == (136817663614266234600099,10995679050515117110960)
assert all(phase(j,n,z)[1] for z in (11,23,47))
assert S%48==0
mods=(128,3125,3,7,11,13,19,31,41,43,59,103,9438893953)
fvals=[phase(j,n,z)[0] for z in mods]
r=fvals[0]
assert r and (r&-r).bit_length()%2==1 and (r//(r&-r))%8==1
assert fvals[1]%5 in (1,4)
assert all(jac(x,z)==1 for x,z in zip(fvals[2:],mods[2:]))
for z in mods:
    g0,g1=power(gamma,p*q*J,5*z)
    if z==31:
        x0,x1=gamma
        v0,v1=mul((g0,g1),gamma,z)
        scale=v0*pow(x0,-1,z)%z
        assert scale and v1==scale*x1%z
    else:
        assert g1%(5*z)==0 and gcd(g0,z)==1
        if z==128: assert pow(g0,4,z)==1
        if z==3125: assert pow(g0,4,5)==1
    assert power(eps,10*q*S,5*z)==(1,0)
print("PASS entire coupled class, retained exact original panel",fvals)
