from math import isqrt, prod

Z = 24
A = 500*Z**4+180*Z**2+8
B, D = A+1, 105107165
PA, PB, PD = (2,20748961), (3,17,113,9601), (5,29,101,7177)
C, E = A*D, B*D

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def nu(u,p):
    assert u
    n = 0
    while u%p == 0:
        u //= p
        n += 1
    return n,u

def squareclass(u,p):
    n,v = nu(u,p)
    return (n%2) + 2*(pow(v%p,(p-1)//2,p)==p-1)

def local(d,p):
    return squareclass(d[0],p)+4*squareclass(d[1],p)

def dot(u,v):
    return bin(u&v).count("1")%2

assert (A,B,D) == (8*20748961,9*17*113*9601,prod(PD))
assert all(prime(p) for p in PA+PB+PD)
assert all(p%4==1 for p in PD) and D%24==5
assert all(p%4==1 for p in (20748961,17,113,9601))
assert isqrt(1+250*Z*Z)**2!=1+250*Z*Z and (A-8)%64==0
assert C%3==1 and nu(E,3)[0]==2
assert E%113==0 and C%113!=0 and squareclass(D,113)==0

torsion = ((A*B,-C,-E),(C,-A,-D),(E,D,B))
assert [[local(t,p) for t in torsion] for p in (5,101,7177)] == [
    [6,9,15], [14,3,13], [14,11,5]
]
assert all(nu(t[0],5)[0]%2==nu(t[0],29)[0]%2 for t in torsion)

basis = ([(1,-1,-1)] + [(p,p,1) for p in PA] + [(p,1,p) for p in PB]
         + [g for p in PD for g in ((p,p,1),(p,1,p))])
total = 0
for p,mask,want in ((3,5,8),(113,12,10880),(5,6,24762),
                    (101,12,2566),(7177,7,18356)):
    assert all(dot(mask,local(t,p))==0 for t in torsion)
    row = sum(dot(mask,local(g,p))<<j for j,g in enumerate(basis))
    assert row==want
    total ^= row
target = sum(((nu(g[0],5)[0]+nu(g[0],29)[0])%2)<<j
             for j,g in enumerate(basis))
assert total==target==1920

r,s,h = 131667918,10510714,10510719
assert r*r+s*s==C and h*h-s*s==D
assert all(x%p for p in (5,29) for x in (r,s,h))
assert h-s==5 and h+s==29*101*7177
assert A==7022**2+10802**2 and B==2892**2+12555**2
Q,J = 20129909,56921826
assert Q==4130**2+1753**2 and A*Q-((Q-1)//2)**2==J*J

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p,q = 4259,4259**2
assert prime(p) and p%4==3

def pell(e):
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+250*y*v)%q,(x*v+y*u)%q
    a,b = (1,0),(39480499,2496966)
    while e:
        if e&1:
            a = mul(a,b)
        b = mul(b,b)
        e //= 2
    return a

assert pell(M)==(1,0)
y,w = pell(R)
z = 2*y*w%q
assert (2*(500*z**4+180*z*z)+73)%q==p*4017
print("PASS", total, "full-fiber parity obstruction, true Q control, e=73")
