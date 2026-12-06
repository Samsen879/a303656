from fractions import Fraction
from math import gcd, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = 39480499,2496966
# prime, factors of d, first carry coefficient, offset,
# rows (r, value/p, slope/p, matching digit)
gates = (
    (79,(),1343,9,((0,34,6,47),)),
    (83,(41,),0,9,((3,51,0,None),(31,14,0,None))),
    (10374487,(76283,),77240120237913,9,((47,4951186,2628955,7403077),)),
    (9887,(103,),74597415,9,((28,6969,9556,1873),(91,3338,331,4799))),
    (352951,(181,),19840434563,9,((84,145327,259166,280650),)),
    (77171,(59,109),2430577816,8,((297,8004,31405,44769),(2558,66058,45766,22098))),
    (128551,(857,),14323666624,8,((104,32081,121513,121012),)),
)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def mul(a,b,q):
    y,w = a
    z,v = b
    return (y*z+250*w*v)%q,(y*v+w*z)%q

def power(e,q,b=beta):
    a = (1,0)
    while e:
        if e&1:
            a = mul(a,b,q)
        b = mul(b,b,q)
        e //= 2
    return a

def t(k,q):
    y,w = power(R+M*k,q)
    z = 2*y*w%q
    return (500*z**4+180*z*z)%q

def sq(a,p):
    a %= p
    x = pow(a,(p+1)//4,p)
    return {x,-x%p} if x*x%p==a else set()

def phases(p,d,o):
    G,T = power(M,p),power(R,p)
    n = isqrt(d-1)+1
    baby = {power(j,p,G):j for j in range(n)}
    giant = power(-n%d,p,G)
    U = ([(-9+x)*pow(50,-1,p)%p for x in sq(41,p)] if o==8
         else [-3*pow(c,-1,p)%p for c in (10,50)])
    roots = set()
    for v in U:
        for z in sq(v,p):
            for H in sq(1+250*v,p):
                for y in sq((H+1)*pow(2,-1,p),p)-{0}:
                    w = z*pow(2*y,-1,p)%p
                    P = mul((y,w),(T[0],-T[1]),p)
                    for j in range(n):
                        if P in baby:
                            roots.add((j*n+baby[P])%d)
                            break
                        P = mul(P,giant,p)
    return sorted(roots)

def uniform(a,L):
    for p,ds,b,o,rows in gates:
        d = prod(ds)
        g = gcd(L,d)
        q,e = p,L
        while e%p==0:
            e //= p
            q *= p
        for r,_,_,_ in rows:
            if (r-a)%g:
                continue
            if not b:
                return False
            s = d//g
            j = ((r-a)//g)*pow(L//g,-1,s)%s if s>1 else 0
            z = (t(a+L*j,q)+o)%q
            if not z:
                return False
            v = 0
            while z%p==0:
                z //= p
                v += 1
            if v%2:
                return False
    return True

assert beta[0]**2-250*beta[1]**2==1
supports = [p*prod(ds) for p,ds,*_ in gates]
assert all(gcd(a,b)==1 for i,a in enumerate(supports)
           for b in supports[i+1:])
density = Fraction(1)
K,P = 0,1
for p,ds,b,o,rows in gates:
    d = prod(ds)
    assert p%4==3 and prime(p) and all(prime(q) for q in ds)
    assert power(M*d,p)==(1,0)
    assert all(power(M*(d//q),p)!=(1,0) for q in ds)
    assert power(M*d,p*p)==(1,b) and b%p==0
    assert phases(p,d,17-o)==[]
    assert phases(p,d,o)==[row[0] for row in rows]
    for r,c,s,j in rows:
        assert (t(r,p*p)+o)%(p*p)==p*c
        assert (t(r+d,p*p)+o)%(p*p)==p*((c+s)%p)
        if b:
            assert s and (c+s*j)%p==0
            assert (t(r+d*p,p**3)-t(r,p**3))%p**3==s*p*p
        else:
            assert c and not s and j is None
    if b:
        density *= 1-Fraction(len(rows)*p,d*(p+1))
        r,_,_,j = rows[0]
        a,q = r+d*j,d*p*p
        if (t(a,p**3)+o)%p**3==0:
            a += d*p
        assert (t(a,p*p)+o)%(p*p)==0
        assert (t(a,p**3)+o)%p**3!=0
    else:
        density *= 1-Fraction(len(rows),d)
        a,q = 0,d
    K += P*((a-K)*pow(P,-1,q)%q)
    P *= q

L = 79**2*41*76283*103*181*59*857
assert L==18399856533168990907 and uniform(205,L)
assert (t(205,79**3)+9)%79**3==40*79**2
assert (t(47,10374487**2)+9)%10374487**2==4951186*10374487
assert (t(126,83**2)+9)%83**2==51*83

assert uniform(K,P)
for p,_,b,o,_ in gates:
    if b:
        assert (t(K,p*p)+o)%(p*p)==0
        assert (t(K,p**3)+o)%p**3!=0
for p,c in ((79,10),(9887,10),(352951,10),(10374487,50)):
    y,w = power(R+M*K,p)
    assert (3+c*(2*y*w)**2)%p==0

assert power(R,15540)==(1,9324) and power(M,15540)==(1,0)
gA,gB = 79*9887*352951,10374487
assert (gA,pow(gA,-1,1110),pow(gA*gA,-1,2220))==(275680496423,17,289)
assert (pow(gB,-1,42),pow(gB*gB,-1,84))==(37,25)
q = 4259**2
assert prime(4259) and 4259%4==3 and power(M,q)==(1,0)
assert (2*t(0,q)+73)%q==4259*4017
print("least index and step:",205,L)
print("joint gate density:",density)
print("all-active index and step:",K,P)
print("PASS: corrected row shifts and frozen e=73")
