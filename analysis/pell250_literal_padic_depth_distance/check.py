R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 113851744398377576010476825857319432944468631939054
E = 20*(R+M*K)
D = 2*(73*1319)**2*5046634250198207101
s = 10**56
assert E > 110 and 2000*D < 2**110
assert s*(s+1)*(18*s+4) < 19*s**3 < 9*E
assert (s+1)**2 > 10**112

def power(n,q):
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+10*y*v)%q, (x*v+y*u)%q
    a,g = (1,0),(19,6)
    while n:
        if n & 1:
            a = mul(a,g)
        g = mul(g,g)
        n //= 2
    return a

def N(q):
    _,w = power(E//2,5*q)
    assert w % 5 == 0
    z = w//5
    return (500*z**4+180*z*z+2) % q


def mul(x,y,q):
    return ((x[0]*y[0]+10*x[1]*y[1])%q,(x[0]*y[1]+x[1]*y[0])%q)
def add(x,y,q):return ((x[0]+y[0])%q,(x[1]+y[1])%q)
def scalar(c,x,q):return (c*x[0]%q,c*x[1]%q)
def inv(x,q):
    t=pow((x[0]**2-10*x[1]**2)%q,-1,q)
    return (x[0]*t%q,-x[1]*t%q)
def pol(x,coeff,q):
    a=(0,0)
    for c in coeff:a=add(mul(a,x,q),(c,0),q)
    return a
def ipow(x,n,q):
    a=(1,0)
    while n:
        if n&1:a=mul(a,x,q)
        x=mul(x,x,q); n//=2
    return a
for p,d,fac,v_raw,exp in (
 (73,74,(2,37),2,(64,53,59,59)),
 (1319,659,(659,),2,(382,245,11,11)),
 (4909,4910,(2,5,491),1,(3396,2348,3389,4680)),
):
    q=p**3
    assert power(d,p)==(1,0) and all(power(d//h,p)!=(1,0) for h in fac)
    x=power(E,q); y=(x[0]%p,x[1]%p)
    for prec in (p*p,p**3):
        w=pol(y,(1,356,3286,356,1),prec)
        dp=pol(y,(4,1068,6572,356),prec)
        y=add(y,scalar(-1,mul(w,inv(dp,prec),prec),prec),prec)
        assert pol(y,(1,356,3286,356,1),prec)==(0,0)
    assert mul(y,(y[0],-y[1]),q)==(1,0)
    a,b=power(d,p*p),ipow(y,d,p*p)
    assert a[0]==b[0]==1 and not (a[1]%p or b[1]%p)
    assert (*[a[1]//p,b[1]//p], (b[1]//p)*pow(a[1]//p,-1,p)%p, E%p)==exp
    assert N(q)%p**v_raw==0 and N(q)%p**(v_raw+1)!=0
    assert all((u-v)%p**v_raw==0 for u,v in zip(x,y))
    assert any((u-v)%p**(v_raw+1)!=0 for u,v in zip(x,y))
    print(p,d,exp,v_raw)
q=4259**2
assert (2*N(q)+69)%q==4017*4259
print("p-adic quartic lifts and exact literal e=73")
