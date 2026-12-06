from runpy import run_path

s = run_path("verify_nine.py")
R, M = s["R"], s["M"]
W, V = R+20487*M, 27532*M
p, h = 55171, 1061
N, B = p*p, p+1

def power(z,n):
    def mul(x,y):
        a,b=x
        c,d=y
        return (a*c+10*b*d)%N, (a*d+b*c)%N
    r=(1,0)
    while n:
        if n&1:
            r=mul(r,z)
        z=mul(z,z)
        n//=2
    return r

def D(n,S):
    a,b=0,1
    for bit in bin(n)[2:]:
        c=a*(2*b-S*a)%N
        d=(b*b-a*a)%N
        e=b*(S*b-2*a)%N
        a,b=(d,e) if bit=="1" else (c,d)
    return a

S,T=228567622,2815271263
assert all((z*z+356*z+19284)%N==0 for z in (S,T))
assert (S%p,T%p)==(49340,5475)
assert [D(B,z)//p for z in (S,T)]==[49294,39666]
assert all(D(B,z)%p==0 for z in (S,T))

xi=(114283811,617334640)
assert 2*xi[0]%N==S and (xi[0]**2-10*xi[1]**2)%N==1
rho=power((3,1),40)
m0=W+351*V
assert tuple(z%p for z in power(rho,m0))==tuple(z%p for z in xi)

def quotient(z):
    a,b=power(z,B)
    assert a==1 and b%p==0
    return b//p

assert (quotient(rho),quotient(xi))==(52434,10967)
u=(quotient(xi)-m0*quotient(rho))*pow(V*h*quotient(rho),-1,p)%p
assert u==17834
m=m0+V*h*u
for q,c,d,expected in ((p**3,1,10,p*p*39440),
                       (4259**2,2,73,4259*4017)):
    y,w=s["power"](m,q)
    Z=2*y*w%q
    assert (c*(500*Z**4+180*Z*Z)+d)%q==expected
print("target depths 1,1; weighted digit",u,"e73",4259*4017)
