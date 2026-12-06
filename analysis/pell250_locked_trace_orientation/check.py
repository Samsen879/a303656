from math import gcd, isqrt, prod

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
I=(1,0)

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=I,(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def shell(ell):
    # Reduce the trace form of Phi_ell modulo X^2+356X+3284.
    u,v=(2,0),(0,1)
    a,b=1,1
    for _ in range(2,(ell+1)//2):
        x,y=v
        z,w=u
        u,v=v,(-3284*y-z,x-356*y-w)
        a+=v[0]
        b+=v[1]
    return a*a-356*a*b+3284*b*b

cert={
    166144301587458992636592427:(101316520609431688819,),
    101316520609431688819:(98749045428295993,),
    98749045428295993:(165211,6178313),
    26452021603769:(4957275413,),
    28560503330886262811:(7713988740067,),
    7713988740067:(42802703,),
}

def prime(p):
    if p not in cert:
        return p>1 and all(p%d for d in range(2,isqrt(p)+1))
    qs=cert[p]
    F=prod(qs)
    return ((p-1)%F==0 and F*F>p and pow(2,p-1,p)==1
            and all(prime(q) and
                    gcd(pow(2,(p-1)//q,p)-1,p)==1 for q in qs))

def gate(ell,p):
    assert M%ell==0 and R%ell and p!=ell and p%4==3 and prime(p)
    assert shell(ell)%p==0
    chi=1 if pow(10,(p-1)//2,p)==1 else -1
    C=p-chi
    if C%ell:
        return "sign",C%ell
    while C%ell==0:
        C//=ell
    if pell(4*C,p)==I or pell(4*C*ell,p)!=I:
        return "order",0
    e=R*pow(C,-1,ell)%ell
    X=2*pell(4*C*e,p)[0]%p
    return "trace",(X*X+356*X+3284)%p

for ell,fs,expected in (
    (13,(233,677,89051,75164790479),
        [("sign",2),("sign",11)]),
    (17,(67,166144301587458992636592427),
        [("sign",15),("trace",149030453925149381196853391)]),
    (29,(17,17,1131463,52806157,26452021603769,28560503330886262811),
        [("trace",557286),("sign",2)]),
):
    assert shell(ell)==prod(fs) and all(prime(p) for p in fs)
    got=[gate(ell,p) for p in fs if p%4==3]
    assert got==expected and all(v for _,v in got)
    print(ell,got)

for ell,p,c,e,v in ((47,283,1,41,108),(53,211,2,85,24)):
    assert gate(ell,p)==("trace",v)
    assert pell(M,p*p)==I
    z=pell(2*R,p*p)[1]
    t=500*z**4+180*z*z
    assert (c*t+e)%p==0 and e%p!=2*c%p
    assert 2000*(t+2)%p==v

q=4259**2
assert pell(M,q)==I
z=pell(2*R,q)[1]
assert (2*(500*z**4+180*z*z)+73)%q==4259*4017
