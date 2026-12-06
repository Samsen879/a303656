from math import gcd

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p = 79
old = (32,3,7,11,19,23,31)

def power(e,n):
    def mul(x,y):
        return ((x[0]*y[0]+250*x[1]*y[1])%n,
                (x[0]*y[1]+x[1]*y[0])%n)
    a,b=(1,0),(39480499,2496966)
    while e:
        if e&1:
            a=mul(a,b)
        e//=2
        b=mul(b,b)
    return a

def gram(mu,s,q):
    u,v=(-8,11) if mu==1 else (-1,2)
    a,b,c,d=-mu*u*u,-mu*u*v-5*s,-mu*u*v+5*s,-mu*v*v
    t=(a-2*c,b-2*d,2*a+c,2*b+d)
    assert all(x%5==0 for x in t) and mu*(u*u+v*v)==185
    a,b,c,d=(x//5 for x in t)
    a,b,c,d=q+a,-2*q+b,2*q+c,q+d
    return a*a+c*c,a*b+c*d,b*b+d*d

def jac(a,n):
    z=1
    a%=n
    while a:
        while not a%2:
            a//=2
            if n%8 in (3,5):
                z=-z
        if a%4==n%4==3:
            z=-z
        a,n=n%a,a
    return z if n==1 else 0

period={n:next(i for i in range(1,n) if pow(p,i,n)==1) for n in old}
assert list(period.values())==[2,1,3,10,18,22,30]
circle={n:[(x,y) for x in range(n) for y in range(n)
           if (x*x+y*y-1)%n==0] for n in old}
for n in old:
    d=128 if n==32 else n*n
    assert power(2*R,d)==power(2*M,d)==(1,0)

def phases(mu,s):
    hs=set(range(990))
    for n,d in period.items():
        keep=set()
        for i in range(d):
            q=pow(p,i,n)
            f,g,j=gram(mu,s,q)
            if any((f*x*x+2*g*x*y+j*y*y-q*q)%n==0
                   for x,y in circle[n]):
                keep.add(i)
        hs={h for h in hs if h%d in keep}
    return hs

H={(mu,s):phases(mu,s) for mu in (1,37) for s in range(1,18)}
assert {s for s in range(1,18) if H[1,s]}=={1,5,9}
I=H[1,1]&H[37,1]
assert sorted(I)==[5,155,209,245,275,335,419,509,599,605,749,815,839,869,905,929]
assert {h%18 for h in I}=={5,11} and not H[1,5]&H[37,5]
J=H[1,9]&H[37,9]
assert sorted(J)==[35,215,485,755,845] and {h%18 for h in J}=={17}
assert pow(p*p,18,37)==1
assert all(jac(pow(p,2*h,37)+1,37)==-1 for h in (5,11))
assert jac(pow(p,34,37)+81,37)==1

# (swapped chart, slope), in place order 2,3,7,11,19,23,31,79.
charts={
 (1,1):[(1,0),(1,0),(1,0),(0,6),(0,15),(0,7),(0,3),(0,21)],
 (37,1):[(0,0),(0,0),(0,6),(0,2),(0,9),(0,5),(1,0),(0,58)],
 (1,9):[(1,0),(0,0),(1,0),(0,6),(0,4),(0,14),(0,30),(0,9)],
 (37,9):[(0,0),(0,0),(0,6),(0,2),(0,17),(0,13),(0,24),(0,37)]}

k1=475615042029447126
k2=k1+p**10
k3=23106950047258279254190003035718154492273814292419710143856674838984288161857785344891886505022016399332784748652190532906271950252154
for h,s,k,want in ((5,1,k1,(-1,-1,1)),
                    (5,1,k2,(1,-1,1)),
                    (35,9,k3,(-1,-1,-1))):
    q=p**h
    n=p*q*q
    Z=power(2*(R+M*k),n)[1]
    assert (1+30*(Z*pow(3,-1,n))**2)%n==54*q*q
    for mu in (1,37):
        for l,(swap,t) in zip((2,3,7,11,19,23,31,79),charts[mu,s]):
            f,g,j=gram(mu,s,0 if l==79 else q)
            if swap:
                f,j=j,f
            A,B=(54,-4) if l==79 else (1,q*q)
            F=A*(f+2*g*t+j*t*t)-B*(1+t*t)
            dF=2*(A*(g+j*t)-B*t)
            if l==2:
                assert t==0 and F%8==0 and dF%4==2
            else:
                assert pow(A*pow(1+t*t,-1,l)%l,(l-1)//2,l)==1
                assert F%l==0 and dF%l!=0
    D=q*q-37*q+s*s
    Z=power(2*(R+M*k),3*D)[1]
    B=(1+150*(Z//3)**2)%D
    assert gcd(B*10*37*p,D)==1
    assert (jac(B,D),jac(q,D),jac(37*q,D))==want

n,E=4259**2,1209556
assert R%E==40 and M%E==0 and power(E,n)==(1,0)
Z=power(80,n)[1]
assert (2*(500*Z**4+180*Z*Z)+73)%n==4259*4017
print("PASS: b=37 finite phases, three same-target controls, e=73")
