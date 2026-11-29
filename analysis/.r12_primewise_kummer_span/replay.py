from math import isqrt, prod

# Local bit order is valuation 0, unit character 0,
# valuation 1, unit character 1.
rows = ((3,5),(113,12),(5,6),(101,12),(7177,7))
PA, PB, PD = (2,20748961),(3,17,113,9601),(5,29,101,7177)
Z = 24
A = 500*Z**4+180*Z**2+8
B,D = A+1,105107165
C,E = A*D,B*D

def prime(p):
    return p==2 or p>2 and p%2 and all(
        p%d for d in range(3,isqrt(p)+1,2))

def nu(a,p):
    assert a
    k=0
    while a%p==0:
        a//=p
        k+=1
    return k,a

def chi(a,p):
    assert a%p
    return int(pow(a%p,(p-1)//2,p)==p-1)

def sig(a,p):
    v,u=nu(a,p)
    return v%2+2*chi(u,p)

def dot(a,b):
    return bin(a&b).count("1")%2

def column(d):
    out=sum(dot(mask,sig(d[0],p)+4*sig(d[1],p))<<i
            for i,(p,mask) in enumerate(rows))
    target=sum(nu(d[0],p)[0] for p in (5,29))%2
    return out+32*target

def span(v):
    ss={0}
    for x in v:
        ss |= {x^y for y in ss}
    return ss

assert (A,B,D)==(8*20748961,9*17*113*9601,prod(PD))
assert all(prime(p) for p in PA+PB+PD)
assert C%3==1 and nu(E,3)[0]==2
assert E%113==0 and C%113!=0 and chi(D,113)==0
for d in ((A*B,-C,-E),(C,-A,-D),(E,D,B)):
    assert column(d)==0

gens = ([(1,-1,-1)] + [(p,p,1) for p in PA] + [(p,1,p) for p in PB]
        + [g for p in PD for g in ((p,p,1),(p,1,p))])
K = [column(g) for g in gens]
assert all(dot(x,63)==0 for x in K)
assert 32 not in span(K)
assert column((5,1,5))==48

L = prod((8,9,5,7,29,101,113,7177))
q,r,s = 41902442827561,269,5073689306789
assert L==5986063261080 and q%L==(r*s)%L==1
witnesses = ((q,16648423666222,21799831916188),
             (r,121,97),(s,282266918388,1673435472896))
for p,y,w in witnesses:
    assert prime(p) and p%4==1
    z=2*y*w%p
    assert (y*y-250*w*w)%p==1 and (50*z*z+3)%p==0
    assert chi(-6,p)==chi(-14,p)==0
for p in (3,5,29,101,113,7177):
    assert chi(q,p)==chi(r*s,p)==0
    assert chi(r,p)==chi(s,p)
assert column((q,1,q))==0
assert column((r,1,r))==column((s,1,s))==16
assert 32 not in span(K+[column((q,1,q))])
assert 32 in span(K+[column((r,1,r)),column((s,1,s))])
assert 48^16==32

rr,ss,hh=131667918,10510714,10510719
assert rr*rr+ss*ss==C and hh*hh-ss*ss==D
assert (hh-ss,hh+ss)==(5,29*101*7177)
assert isqrt(1+250*Z*Z)**2!=1+250*Z*Z
Q,J=20129909,56921826
assert A==7022**2+10802**2 and B==2892**2+12555**2
assert A*Q-((Q-1)//2)**2==J*J

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p,mod=4259,4259**2
assert prime(p) and p%4==3

def pell(e):
    def mul(u,v):
        x,y=u
        a,b=v
        return (x*a+250*y*b)%mod,(x*b+y*a)%mod
    a,b=(1,0),(39480499,2496966)
    while e:
        if e&1:
            a=mul(a,b)
        b=mul(b,b)
        e//=2
    return a

assert pell(M)==(1,0)
y,w=pell(R)
z=2*y*w%mod
assert (2*(500*z**4+180*z*z)+73)%mod==p*4017
print("PASS: equal cofactor residues, different spans; true Q control; e=73")
