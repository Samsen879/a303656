from math import gcd, isqrt
from fractions import Fraction as Q

D = (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)
E = tuple(range(-31,90,4))
forms = [(1,d) for d in D] + [(2,e) for e in E]

# (c,d,p,r,N): m=r mod N, beta^N=1 mod p^2,
# and v_p(c*t+d)=1.
ROWS = [
 (1,32,2467,144,3041811), (1,34,563,2,158203),
 (1,36,443,106,97903), (1,37,2143,160,4594592),
 (1,40,463,16,214832), (1,41,283,2,13301),
 (2,1,487,216,237656), (2,5,307,72,46971),
 (2,9,163,18,13203), (2,13,331,96,109892),
 (2,17,479,102,114481), (2,25,151,6,2265),
 (2,29,643,12,206403), (2,37,227,23,25651),
 (2,41,467,74,108811), (2,45,787,33,309291),
 (2,49,1051,276,1105652), (2,53,751,6,56325),
 (2,61,431,8,18533), (2,65,359,36,64261),
 (2,73,4259,40,1209556), (2,81,347,20,60031),
 (2,85,211,28,44732), (2,89,587,35,171991)
]

def mul(x,y,q):
    return ((x[0]*y[0]+250*x[1]*y[1])%q,
            (x[0]*y[1]+x[1]*y[0])%q)

def raise_unit(b,n,q):
    a = (1,0)
    while n:
        if n&1:
            a = mul(a,b,q)
        b = mul(b,b,q)
        n //= 2
    return a

def power(n,q):
    return raise_unit((39480499%q,2496966%q),n,q)

def val(n,p):
    assert n
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e

R,M = 0,25034856
for c,d,p,r,N in ROWS:
    assert p%4 == 3
    assert all(p%j for j in range(2,isqrt(p)+1))
    assert power(N,p*p) == (1,0)
    y,w = power(r,p*p)
    z = 2*y*w
    f = 500*z**4+180*z*z
    assert (c*f+d)%p == 0 and (c*f+d)%(p*p) != 0
    g = gcd(M,N)
    assert (r-R)%g == 0
    R += M*((r-R)//g*pow(M//g,-1,N//g)%(N//g))
    M *= N//g
    R %= M

assert 0 < R < M and R%2 == M%2 == 0
for p in (3,7,11,19,23,31):
    assert power(R,p*p) == power(M,p*p) == (1,0)

covered = {(c,d) for c,d,_,_,_ in ROWS}
for c,d in forms:
    if (c,d) in covered:
        continue
    e = val(d,2)
    if d//2**e%4 == 3 and e+2 <= 6:
        covered.add((c,d))
        continue
    assert any(val(d,p)%2 == 1 and val(d,p) < 4
               for p in (3,7,11,19,23,31))
    covered.add((c,d))
assert covered == set(forms)

def coordinates(y,w):
    z = 2*y*w
    U = -60*w*w+(9+16*y)*Q(1,25)
    V = 80*w*w+(-12+12*y)*Q(1,25)
    C,D = 200*w*w+2,-100*w*w+3
    return {
      0:(20*z*z-6*z,10*z*z+12*z),
      5:(20*z*z-4*z+2,10*z*z+8*z+1),
      17:(20*z*z+4,10*z*z+1),
      18:(20*z*z+3,10*z*z+3),
      26:(20*z*z+5,10*z*z-1),
      29:(20*z*z+2,10*z*z+5),
      1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
      16:(1400*w**3*y-40*w*w-4,
          200*w**3*y+20*w*y+280*w*w),
      13:(U*C-V*D,U*D+V*C)
    }

# w=2s/h, y=(1+250s^2)/h, h=1-250s^2.
# Coordinates have denominator dividing 25*h^4
# and numerator degree <=8. Norm differences have
# numerator degree <=16, so 17 exact points suffice.
for s in range(17):
    h = 1-250*s*s
    w,y = Q(2*s,h),Q(1+250*s*s,h)
    z = 2*y*w
    t = 500*z**4+180*z*z
    assert all(u*u+v*v == t+a
               for a,(u,v) in coordinates(y,w).items())

assert 39480499**2-250*2496966**2 == 1
assert 2496966%2 == 0 and 39480499%25 == 24
assert (9+16)%25 == (-12+12)%25 == 0
# m even => y=1 mod25, hence all coordinates integral.
# w even => 4|z => 64|t; protected 3,7 => 28224|t.
print("PASS: 9 integer identities +47 coprime negative blocks")
print("R =",R)
print("M =",M)
print("Actual 16/43 remains UNKNOWN")

p=79
assert 10**116<R<10**117
assert 39480499+16*2496966<10**8
assert 5*45**2>100**2 and 10*32**2>100**2
assert 2*44*p<10**4 and 31*31<10**3<p*p
for Dcap,L,Elog in ((10**14,25,10**23),(10**10,18,10**17)):
    assert 2*isqrt(Dcap)+1<2**L
    assert (2*(isqrt(Dcap)+1)*Dcap+3)*L<Elog
assert 2*30**6*3**5*4**2*3<10**14
assert 10**14*10*10**24*10**24==10**63 and 400*10**63<10**67
assert 5*(2*10**67+1)<2*10**68
assert 6*(2*10**68)+24<2*10**69
assert 2*(10**17+2*10**69)+4*(5*10**68)<10**70
assert 10**14*10**3*10**18*10**70==10**105
assert 2*400*10**105<10**109

# Sharper period count: (2l+3)log(2sqrt(E)+1) < unit_log.
for cap,sqrt_cap,L,unit_log in ((10**38,10**19,59,10**24),
                               (10**34,10**17,53,10**22)):
    assert sqrt_cap**2==cap
    assert (16*sqrt_cap*L+3)*L<unit_log
assert 10**14*10*10**25*10**25==10**65 and 400*10**65<10**68
assert 5*(2*10**68+1)<2*10**69
assert 6*(2*10**69)+24<2*10**70
assert 2*(10**22+2*10**70)+4*(5*10**69)<10**71
assert 10**14*10**3*10**23*10**71==10**111
assert 2*400*10**111<10**115

# Moving D: q > m/(10^23 log(m)^5).
assert 88<100 and 79**5>10**9
assert 4*10**14*10**3*500**2==10**23
assert 10**23*351**5*79**42<10**116
assert 4*10**14*10**3*40*100<2*10**21

def fundamental_mod(E,m):
    # Period length and unit (a,b) modulo m for a+b sqrt(E).
    a0=isqrt(E)
    assert a0*a0<E
    P,Q0,a=0,1,a0
    length=0
    while True:
        P=Q0*a-P
        Q0=(E-P*P)//Q0
        a=(a0+P)//Q0
        length+=1
        if (P,Q0)==(a0,1):
            break
    P,Q0,a=0,1,a0
    x0,x1,y0,y1=0,1,1,0
    for _ in range(length*(1+length%2)):
        x0,x1=x1,(a*x1+x0)%m
        y0,y1=y1,(a*y1+y0)%m
        P=Q0*a-P
        Q0=(E-P*P)//Q0
        a=(a0+P)//Q0
    assert (x1*x1-E*y1*y1)%m==1
    return length,x1,y1

assert fundamental_mod(158*6154112509,p**3)==(117168,276183,60126)
assert fundamental_mod(6154112509,p**3)==(42222,70549,309469)

assert len(forms)==47 and power(R,81)==(1,27) and power(M,81)==(1,0)
assert power(2*M,p*p)==(1,34*p)
yy,zz=power(2*R,p)
assert (yy,zz*pow(3,-1,p)%p)==(20,34)
slope=20*34*20*34%p
assert slope==13

def A(k,m):
    _,z=power(2*(R+M*k),3*m)
    assert z%3==0
    return (1+30*(z//3)**2)%m

def digits(r,last):
    k=0
    modulus=3*p**(r+1)
    value,step=power(2*R,modulus),power(2*M,modulus)
    for b in range(1,r+1):
        t=p**b
        assert value[1]%3==0
        curr=(1+30*(value[1]//3)**2)%(p*t)
        assert curr%t==0
        target=last if b==r else 0
        digit=(target-curr//t)*pow(slope,-1,p)%p
        k+=(t//p)*digit
        value=mul(value,raise_unit(step,digit,modulus),modulus)
        step=raise_unit(step,p,modulus)
        assert value[1]%3==0
        assert (1+30*(value[1]//3)**2)%(p*t)==t*target
    return k

necessary=digits(85,0)
assert 0<=necessary<p**85 and A(necessary,p**86)==0
print("h >= 43: necessary k modulo",p**85,"=",necessary)
for expected_h, expected_e in ((127,479),(294,1113)):
    m0=R+M*necessary
    bound=10**23*(3*len(str(m0)))**5
    h=0
    while bound*p**h<m0:
        h+=1
    nxt=digits(2*h-1,0)
    assert nxt>necessary
    necessary=nxt
    e=len(str(nxt))-1
    assert (h,e)==(expected_h,expected_e)
    print(f"bootstrap: h >= {h} and k >= 10^{e}")

mu,s=1,17
C=(-2*s-mu,-s+2*mu,s,-2*s)
a,b,c,d=C
assert (a+2*c,b+2*d,-2*a+c,-2*b+d)==(-1,-83,87,-4)
assert a*d-b*c==5*s*s and sum(v*v for v in C)==5+10*s*s

def control(h,factors,roots):
    q=p**h
    f=q*(2*a+4*c)+a*a+c*c
    g=q*(b+2*d-2*a+c)+a*b+c*d
    j=q*(-4*b+2*d)+b*b+d*d
    D=1
    for l in factors:
        assert all(l%v for v in range(2,isqrt(l)+1))
        D*=l
    assert D==2*q-s*s and g*g-f*j==D*(5*s)**2
    assert pow(D%p,39,p)==p-1
    H=2*p**(h%2)
    assert (H*p**(h//2))**2-H*D==H*s*s
    target=(2**2+45**2)%p
    k=digits(2*h,target)
    assert 0<=k<q*q and val(A(k,p*q*q),p)==2*h

    def amod(m):
        aa,r=divmod(A(k,q*q*m),q*q)
        assert not r
        return aa

    def Qform(x,y):
        return f*x*x+2*g*x*y+j*y*y

    x,y=1,8
    assert (x*x+y*y-amod(32))%32==0 and (Qform(x,y)+4)%32==0
    assert 4*(x*(g*x+j*y)-y*(f*x+g*y))%32==28
    for l,x,y,want in roots:
        u,v,w,t=2*x,2*y,2*(f*x+g*y),2*(g*x+j*y)
        jac=(u*t-v*w)%l
        assert jac==want
        for level in range(1,4):
            z=l**level
            a0,b0=x*x+y*y-amod(l*z),Qform(x,y)+4
            assert a0%z==b0%z==0
            a0,b0=-a0//z,-b0//z
            x+=z*((t*a0-v*b0)*pow(jac,-1,l)%l)
            y+=z*((u*b0-w*a0)*pow(jac,-1,l)%l)
        assert (x*x+y*y-amod(l**4))%l**4==0 and (Qform(x,y)+4)%l**4==0
    _,z=power(2*(R+M*k),4259**2)
    assert (2*(500*z**4+180*z*z)+73)%4259**2==4259*4017
    print("literal k, h, squarefree D:", k,h,D)

control(5,(1523,4040783),((3,0,1,1),(5,1,0,2),(31,15,20,9),(79,2,45,29)))
control(7,(11,19,53,4013,864029),((3,0,1,1),(5,1,0,2),(31,10,21,5),(79,2,45,29)))
print("fundamental units, both local controls, all original gates: PASS")
