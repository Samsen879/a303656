from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
k = 14809874775616
p = 10374487
gA, gB = 79, p
DA, DB = 555, 21

def pell(e, q):
    def mul(a, b):
        y,w = a
        z,v = b
        return (y*z+250*w*v)%q,(y*v+w*z)%q
    a,b = (1,0),(39480499,2496966)
    while e:
        if e&1:
            a = mul(a,b)
        b = mul(b,b)
        e //= 2
    return a

def norm_value(C, k, q):
    y,w = pell(R+M*k,3*q)
    Z = 2*y*w%(3*q)
    assert Z%3==0
    return (1+C*(Z//3)**2)%q

def residual(C, g, q):
    n = norm_value(C,k,q*g*g)
    assert n%(g*g)==0
    return n//(g*g)

def split_packet(A, B, H, T, g, blocks):
    assert min(A,B,g)>0 and gcd(A,B)==1 and A*B%(g*g)==0
    assert gcd(A,2*DA)==gcd(B,2*DB)==1
    assert H*H-4*DA*T*T==A and H*H-4*DB*(5*T)**2==B
    u,v = gcd(g,A),gcd(g,B)
    assert u*v==g and A%(u*u)==B%(v*v)==0
    a,b = A//(u*u),B//(v*v)
    Q,z = a*b,1
    rows = [[],[]]
    for n,r in blocks:
        assert n>1 and Q%n==0 and gcd(n,z)==1 and (r*r+1)%n==0
        z *= n
        for i,(D,F,c) in enumerate(((DA,T,a),(DB,5*T,b))):
            d = gcd(n,c)
            if d>1:
                s = r*H*pow(2*F,-1,d)%d
                assert (s*s+D)%d==0
                rows[i].append((d,s))
    assert z==Q
    return (u,rows[0]),(v,rows[1])

assert pell(R,15540)==(1,9324) and pell(M,15540)==(1,0)
assert 9324%(4*3*7*37)==0
for q in (7,gA,gB,4259):
    assert all(q%d for d in range(2,isqrt(q)+1))

assert (pow(gA,-1,1110),pow(gB,-1,42))==(829,37)
assert (residual(30,gA,2220),residual(150,gB,84))==(1261,25)
assert ((gA*gB)**2*1261%2220,(gA*gB)**2*25%84)==(289,25)
assert 6379%1110==829 and 6379%42==37

def field_mul(a, b, q):
    out = [0]*4
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c = (-DA if i&j&1 else 1)*(-DB if i&j&2 else 1)
            out[i^j] = (out[i^j]+c*x*y)%q
    return tuple(out)

for q,A0,B0,x,j,z,l in (
    (7,2,4,4,0,2,0),
    (79,49,33,7,0,31,2),
    (p,9178620,9574514,7235209,1,4552720,2)):
    assert residual(30,gA,q)==A0 and residual(150,gB,q)==B0
    assert (x*x+4*DA*j*j)%q==A0 and (z*z+4*DB*l*l)%q==B0
    assert x%q and z%q
    w = field_mul((x,2*j,0,0),(z,0,2*l,0),q)
    c = (w[0],-w[1],-w[2],w[3])
    assert field_mul(w,c,q)==(A0*B0%q,0,0,0)

for q in (2,3,5,7,37):
    for C,D,g in ((30,DA,gA),(150,DB,gB)):
        mod = 8 if q==2 else q
        assert residual(C,g,mod)==pow(g*g,-1,mod)
        if q!=2 and D%q==0:
            assert pow(g,-1,2*D)%q==pow(g,-1,q)
allowed = {x for x in range(7)
           if any((x*x+2220*j*j-2)%7==0 for j in range(7))}
assert allowed=={0,1,3,4,6} and 37%7==2
assert not ({2,5}&allowed)

assert norm_value(150,47,p*p)%p==0 and norm_value(150,47,p*p)!=0
assert p%4==3
assert pow(DA,(p-1)//2,p)==p-1 and pow(DB,(p-1)//2,p)==1

q = 4259**2
assert pell(M,q)==(1,0)
y,w = pell(R,q)
Z = 2*y*w%q
assert (2*(500*Z**4+180*Z*Z)+73)%q==4259*4017
print("PASS: local product lifts, two chart failures, concealment, e=73")
