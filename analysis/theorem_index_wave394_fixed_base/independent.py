from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import gcd, prod

PHASE=(73,181)
BASES=tuple(b for b in range(1,109) if 108%b==0)
FIXTURES=(
    (1,11,544320,18,890706),
    (3,17,-544320,22,-704414),
    (1,-1215,16,1974,-26),
    (3,1215,8,2126,14),
    (1,1,-2240,0,6),
    (3,1,2240,0,2),
    (1,11,210,16,306),
)

def bottom(row,j):
    _,s,t,c,z=row
    return c+j*s,z+j*t
def norms(row,j):
    g,s,t,_,_=row
    c,z=bottom(row,j)
    m,r=(g*s-z)**2+(g*t+c)**2,(g*s+z)**2+(g*t-c)**2
    assert r-m==24
    return m,r
def scan(row):
    return {phase:[j for j in range(108) if norms(row,j)[0]%216==phase]
            for phase in PHASE}
def trim(x):
    while x and not x[-1]: x.pop()
    return x
def divpoly(p,q):
    p=trim(p[:])
    ans=[0]*max(0,len(p)-len(q)+1)
    while len(p)>=len(q):
        i=len(p)-len(q)
        r=p[-1]
        ans[i]=r
        for j,v in enumerate(q):p[i+j]-=r*v
        trim(p)
    return ans,p
@cache
def cyclo(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            p,r=divpoly(p,cyclo(d))
            assert not r
    return p
def amplitude(seq,mod):
    hist=Counter(j%mod for j in seq)
    return divpoly([hist[i] for i in range(mod)],cyclo(mod))[1]
def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)

# Complete local table at the 27-coordinate, independently of fixture choice.
classes=Counter()
for g in (1,3):
    n=6//g
    for s in range(27):
        for t in range(27):
            if s%3==t%3==0:continue
            A=s*s+t*t
            c=(A*(73+12-g*g*A)-n*n)%27
            roots={r for r in range(27) if (r*r-c)%27==0}
            if A%3==2:
                assert len(roots)==2 and all(r%3 for r in roots)
            else:
                assert all(r%3==0 for r in roots)
                assert {(r+36*A)%27 for r in roots}==roots
            classes[g,A%3,len(roots)] += 1
assert classes=={(g,status,size):num for g in (1,3) for status,size,num in ((1,0,252),(1,3,36),(1,6,36),(2,2,324))}
assert 544320%2**6==544320%3**5==0 and 544320%2**7 and 544320%3**6
print("full primitive top table mod 27:", sorted(classes.items()))

for row in FIXTURES:
    g,s,t,c,z=row
    n,A=6//g,s*s+t*t
    assert s*z-t*c==n and gcd(s,t)==1 and s%2==1 and (t|c|z)%2==0
    gates=scan(row)
    assert all(gates.values())
    for phase,js in gates.items():
        actual={(v,w) for v in range(0,216,2) for w in range(0,216,2)
          if (s*w-t*v-n)%216==0 and (g*g*A+v*v+w*w-12)%216==phase}
        lifted={(v%216,w%216) for j in js for v,w in (bottom(row,j),bottom(row,j+108))}
        assert actual==lifted and len(actual)==2*len(js)
        assert all(j%2==0 for j in js) and len({j%4 for j in js})==1
        if A%3==1:
            assert all(sum(a*b for a,b in zip((s,t),bottom(row,j)))%3==0 for j in js)
        else:
            assert len(js)==2
    assert (gates[73][0]-gates[181][0])%4==2
    assert {j%27 for j in gates[73]}=={j%27 for j in gates[181]}
    pivot_s=abs(s)>abs(t)
    sp,u=(s,t) if pivot_s else (t,s)
    sig,q=(1 if sp>0 else -1),abs(sp)
    compare_base_loss=False
    for D in (1,65):
        roots=[j for j in range(D) if prod(norms(row,j))%D==0]
        r17=sum(prod(norms(row,j))%17==0 for j in range(17))
        a=gcd(D,q)
        for b in BASES:
            bp=prod(b0 for b0,p in ((gcd(b,4),2),(gcd(b,27),3)) if q%p==0)
            bo=b//bp
            Q,M=bp*a*q,bo*(D//a)
            assert gcd(Q,M)==1 and Q*M==b*D*q
            for k in (-7,1,7):
                assert gcd(k,b*D)==1
                for phase,js in gates.items():
                    tb=[k*pow(D,-1,b)*j for j in js]
                    amp=amplitude(tb,b)
                    if b%27==0: assert bool(amp)==(A%3==2)
                    if b==4:
                        assert amp==[len(js)*(-1)**(js[0]//2)]
                    reconstructed=Counter()
                    for j0 in js:
                        for r in roots:
                            j=crt(j0,108,r,D)
                            v,w=bottom(row,j)
                            assert (v|w)%2==0
                            z0=v if pivot_s else w
                            companion=w if pivot_s else v
                            J=(s*(companion%(bp*a))-n if pivot_s else n+t*(companion%(bp*a)))
                            N=k*sig*pow(M,-1,Q)*J
                            assert gcd(N,Q)==gcd(k*J,bp*q)<=bp*gcd(k*n,q)
                            assert (z0-J*pow(u,-1,Q))%Q==0
                            x=F(s*v+t*w,A)
                            gamma=F(k*n*u*(1 if pivot_s else -1),b*D*sp*A)
                            target=F(N*pow(u,-1,Q),Q)+F(k*sig*pow(Q,-1,M)*z0,M)
                            assert (x*F(k,b*D)-gamma-target).denominator==1
                            assert ((x+216*D)*F(k,b*D)-gamma-target).denominator==1
                            reconstructed[k*j%(b*D)] += 1
                            if D>1 and b==108 and phase==73:
                                mate=crt(gates[181][0],108,r,D)
                                z1=bottom(row,mate)[0 if pivot_s else 1]
                                assert (z1-z0)%(a*q)==0
                                if bp%4==0:
                                    assert (z1-z0)%Q !=0
                                    compare_base_loss=True
                    for f in (1,17):
                        d=D*f
                        assert (216*d*k)%(b*D)==0 and (108*d*k)%(b*D)==0
                        h=(108//b)*k*f
                        assert F(h,108*d)==F(k,b*D)
                        seen=Counter()
                        for j0 in js:
                            for i in range(d):
                                j=j0+108*i
                                if prod(norms(row,j))%d==0:
                                    assert norms(row,j+108*d)[0]%216==phase
                                    assert prod(norms(row,j+108*d))%d==0
                                    assert k*j%(b*D)==k*(j+108*d)%(b*D)
                                    seen[k*j%(b*D)] += 1
                        factor=1 if f==1 else r17
                        assert seen==Counter({v:factor*w for v,w in reconstructed.items()})
                        if b%27==0 and A%3==1:
                            step=(36*d*k)%(b*D)
                            assert step and Counter({(x+step)%(b*D):z for x,z in seen.items()})==seen
    if not pivot_s: assert compare_base_loss
    print("native top",s,t,"g",g,"A mod 3",A%3,"gate counts",
          tuple(map(len,gates.values())),"all b | 108 and D=1,65 PASS")
    if row==FIXTURES[4]:
        assert gates=={73:[68,88],181:[14,34]}
        assert [[7*pow(65,-1,108)*j%108 for j in gates[ph]] for ph in PHASE]==[[4,56],[58,2]]

A_exponents=(F(7,12)+F(1,30)+F(1,24),F(7,12)+F(2,30),
             F(1,6)+F(1,30),F(1,3)+F(2,30))
B_exponents=(F(7,12)+F(3,40),F(1,6)+F(1,20),F(1,3)+F(1,20))
assert max(A_exponents)==max(B_exponents)==F(79,120)
assert F(2,3)-max(A_exponents)==F(1,120)
print("both cutoff exponents 79/120 below 2/3 by 1/120")

def ceil_cbrt(m):
    lo,hi=0,1 << ((m.bit_length()+2)//3)
    while hi-lo>1:
        r=(hi+lo)//2
        if r**3>=m:hi=r
        else:lo=r
    return hi
def scales(value):
    r=ceil_cbrt(F(value).__ceil__())
    X,H=r**3,r*r
    assert X>=max(17**100,65**20,7**30)
    assert F(X,3)<=value-H-F(1,3)<=value<=X
    return X,H

q=2240+216*65**3*7*2**7*10**60
row=(1,1,-q,0,6)
A=1+q*q
a0=A+F(36,A)-12
x=F(-6*q,A)
X,H=scales(a0)
rad2=lambda Y:max(F(0),(Y-a0)/A)
assert (rad2(a0-H),rad2(a0),rad2(a0+F(1,3)),rad2(a0+H))==(0,0,F(1,3*A),F(H,A))
for phase,js in scan(row).items():
    j=next(crt(j0,108,r,65) for j0 in js for r in range(65)
           if prod(norms(row,crt(j0,108,r,65)))%65==0)
    m,mp=norms(row,j)
    X,H=scales(m)
    assert a0+A*(x+j)**2==m and m%216==phase and m*mp%65==0
    inside=lambda Z:int(m<=Z+H)-int(m<=Z)
    assert [inside(z) for z in (m-H,m,m-F(1,3),m-H-F(1,3))]==[1,0,1,0]
    print("eligible real ends b=108 D=65 k=7, phase",phase,"turns and atoms PASS")

