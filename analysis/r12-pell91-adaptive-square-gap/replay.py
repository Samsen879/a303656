R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p=79

def pell(n,m):
    def mul(a,b):
        y,z=a
        w,v=b
        return (y*w+250*z*v)%m,(y*v+z*w)%m
    a,b=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,b)
        b=mul(b,b)
        n//=2
    return a

def A(k,m):
    _,z=pell(2*(R+M*k),m)
    u=z*pow(3,-1,m)%m
    return (1+30*u*u)%m

assert pell(2*M,p*p)==(1,34*p)
assert A(0,p*p)==21*p and 20*34*20*34%p==13
assert pell(R,121)==pell(M,121)==(1,0)

def phase(h,c):
    q=p**h
    d=(2-c)*pow(q,-1,88)%88
    a=-(1+d*d)*pow(5,-1,p)%p
    assert a
    k=0
    for j in range(1,2*h+1):
        b=p**j
        ak=A(k,b*p)
        assert ak%b==0
        wanted=a if j==2*h else 0
        k+=(b//p)*((wanted-ak//b)*pow(13,-1,p)%p)
        assert A(k,b*p)==wanted*b
    assert (5*a*(q*d-1)-d*d)%p==1
    e=c-1+q*d
    assert e%88==1 and (5*e-(e+1)**2)%88==1
    _,z=pell(2*(R+M*k),4259**2)
    assert (2*(500*z**4+180*z*z)+73)%4259**2==4259*4017
    return k,d,a

assert [phase(h,c) for h in (1,2) for c in (1,4)] == [
    (837,39,59),(2180,10,43),(1751319,25,17),(11119060,38,27)]
assert 12877**2==5*6793*6241-(6793+1)**2
assert 41475**2+5688**2==9*6241*(5*6241-4)
print("frozen exponent classes, exact e=73, ambient integer control: PASS")

