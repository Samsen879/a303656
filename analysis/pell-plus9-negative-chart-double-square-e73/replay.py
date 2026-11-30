from collections import Counter
from math import gcd, isqrt, lcm

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p,l=79,4259

def power(e,n):
    def mul(u,v):
        x,y=u
        a,b=v
        return ((x*a+250*y*b)%n,(x*b+y*a)%n)
    a,b=(1,0),(39480499,2496966)
    while e:
        if e&1:
            a=mul(a,b)
        e//=2
        b=mul(b,b)
    return a

for r in (l,2129):
    assert all(r%d for d in range(2,isqrt(r)+1))
assert pow(p,2129,l)==l-1 and pow(p,2,l)!=1
assert gcd(1980,4258)==2 and lcm(1980,4258)==4215420
n,E=l*l,1209556
assert R%E==40 and M%E==0 and power(E,n)==(1,0)
Y,Z=power(80,n)
A=(1+30*(Z*pow(3,-1,n))**2)%n
assert A==4761859 and A%l==297
assert (18*A*(5*A-4)+55)%n==l*4017
A%=l

sq={x*x%l:x for x in range(1,l)}
for t in (2,-57,-1371,604):
    assert t%l not in sq and t%l!=0
assert (139*139-4*1485)%l==604
# Five values suffice for a polynomial identity of degree <=4.
for q in range(5):
    f=-q**4+10*A*q*q*(q-3)+25*A*A*(2*q-1)
    assert (f+(q+57)*(q+1371)*(q*q-139*q+1485))%l==0

def row(h):
    q=pow(p,h,l)
    a=A*pow(q*q,-1,l)%l
    N=(2*q-1)%l
    C,S=N+5,5*a+1
    K=(C*C-16*N)%l
    D=(N*S*S-C*S+4)%l
    assert N and K and D
    if D not in sq:
        return (q,N,a,D),[],[]
    roots=sorted({(S*C-8+sg*4*sq[D])*pow(K,-1,l)%l
                  for sg in (-1,1)})
    pairs=[]
    for t in roots:
        if t not in sq:
            continue
        W=sq[t]
        V=(S-C*t)*pow(4*W,-1,l)%l
        assert (V*V-N*W*W+1)%l==0
        assert (V*V+4*V*W+5*W*W-5*a)%l==0
        jac=2*V*(4*V+10*W)+2*N*W*(2*V+4*W)
        assert jac%l
        pairs.append((V,W,jac%l))
    return (q,N,a,D),roots,pairs

counts=Counter()
for j in range(2129):
    _,roots,pairs=row(330+1980*j)
    counts[len(pairs) if roots else -1]+=1
assert counts=={-1:1050,0:284,1:505,2:290}
assert row(4290)==((2412,564,2805,4143),[],[])
assert row(99330)==((2104,4207,1371,898),[2350,3641],[])
assert row(8250)==((2018,4035,2822,3099),[814,3716],
                  [(2897,3620,504)])
assert all((25*row(h)[0][2]+1)%l for h in (4290,99330))

# Original protected window, negative chart C=(0,10;-2,4).
q=p**330
f=q*q+(2*q-2)**2
g=q*(-2*q+10)+(2*q-2)*(q+4)
j=(-2*q+10)**2+(q+4)**2
assert pow(p,1980,64)==1
assert power(2*R,128)==power(2*M,128)==(1,0)
assert (f-q*q)%64==0 and 2*g%32==16 and (j-q*q)%8==0
for r,t in [(3,0),(5,0),(7,0),(11,0),(19,2),(23,0),(31,0)]:
    assert pow(p,1980,r)==1
    if r!=5:
        n0=9 if r==3 else r
        assert power(2*R,n0)==power(2*M,n0)==(1,0)
    assert pow(1+t*t,(r-1)//2,r)==1
    assert (f+2*g*t+j*t*t-q*q*(1+t*t))%r==0
    assert 2*(g+(j-q*q)*t)%r

# The old 79 digit slope allows the same k with A/q^2=54 mod 79.
assert power(2*M,p*p)==(1,34*p)
Y,Z=power(2*R,p)
assert (Y,Z*pow(3,-1,p)%p)==(20,34)
assert (1+30*34**2)%p==0 and 20*34*20*34%p==13
x,y=19,3
assert (x*x+y*y)%p==54
assert (4*x*x-16*x*y+116*y*y)%p==p-4
assert 4*(x*(-8*x+116*y)-y*(4*x-8*y))%p

print("PASS:", dict(counts), "e=73 exact, old joint controls")
