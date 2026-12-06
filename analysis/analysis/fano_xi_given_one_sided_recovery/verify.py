from itertools import product
from math import gcd, prod, isqrt

P0=(353,1093,3557,2956614893)
F=(73,1181,29,5501,53,956353,5301533)
I=(7,11,19,23,31,101399)
labels=(20748,45220,13260,184756,15708,20020,12540)
rows=((23,35,38,50),(198,491,690,983),(2,14,15,27),
      (156,2286,3215,5345),(18,26,27,35),
      (56834,97603,858750,899519),
      (1469838,1904494,3397039,3831695))

b,c,T=3**46189,3**11305,3**34884
A,B=(b*b-c*c)//2,(b*b+c*c)//2
h,R=185**2,(B//153)**2+(A//104)**2
N1,r1=divmod(185*(T*T+1)+306*T,26**2*17)
N2,r2=divmod(185*(T*T+1)-306*T,8**2*17)
P=prod(P0)
C1,s1=divmod(N1,P0[-1])
C2,s2=divmod(N2,prod(P0[:-1]))
C=C1*C2
assert r1==r2==s1==s2==0 and gcd(C1,C2)==gcd(C,P)==1
assert R==3**45216*P*C and gcd(185*96,C*P)==1
us=sorted(prod(p for p,i in zip(P0,ix) if i)
          for ix in product((0,1),repeat=4))

def Umod(D,m):
    return (h*D+R*pow(D,-1,m))*pow(2,-1,m)%m

def row(U,j,m):
    p=F[j-1]
    return all((z%p==0)==bool((i&j).bit_count()%2) and (m==p or z)
               for i,e in enumerate(labels,1)
               for z in [(U*U-pow(3,e,m))%m])

for j,(p,ds) in enumerate(zip(F,rows),1):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert gcd(2*h*R*C*P,p)==1 and len(set(ds))==4
    # One mandatory hit gives a quartic in D, exhausted by these roots.
    assert all(row(Umod(d,p),j,p) for d in ds)

def extend(z,m,rs,p):
    inv=pow(m,-1,p)
    return [d+m*((r-d)*inv%p) for d in z for r in rs],m*p

Dres,M=[37,49],96
for i in (1,3,5,6):
    Dres,M=extend(Dres,M,rows[i],F[i])
assert len(Dres)==512 and M==3162150013900945389024
assert [d for d in range(1,128,4) if (h*d+R*pow(d,-1,128))%128==54]==[
    5,17,37,49,69,81,101,113]
invD=[pow(d,-1,M) for d in Dres]
V=isqrt(2*b**4+25)
J=isqrt(V*V-h*R)
lo,hi=(V-J+h-1)//h,(V+J)//h
assert h*R>b**4

def chi(n):
    i=next(i for i in range(4) if pow(3,i,5)==n%5)
    j=next(j for j in range(4) if pow(6,j,37)==pow(n,9,37))
    return (i+j)%4

genus=[[r for r in range(185) if gcd(r,185)==1 and chi(r)==v]
       for v in range(4)]
assert list(map(len,genus))==[36]*4
assert (C1%8,chi(C1),chi(C2))==(5,2,0)
Mgen=185*M
inv185=pow(M,-1,185)
shift=[[M*(r*inv185%185) for r in rs] for rs in genus]

def candidates(side,e):
    # side=0 supplies C1; side=1 supplies C2.
    # This routine gives the projection; verdict checks true divisibility.
    if e<=0 or gcd(e,Mgen)!=1 or e%4!=1:
        raise ValueError("inadmissible side")
    if chi(e)!=(2*((e-1)//4)%4 if side==0 else 0):
        raise ValueError("bad genus")
    ranges=[(u,(u*C+hi*e-1)//(hi*e),u*C//(lo*e)) for u in us]
    wide=[u for u,l,r in ranges if r-l>=Mgen]
    if wide:
        return wide,[]
    out=[]
    mult=C*pow(e,-1,M)%M
    for u,l,r in ranges:
        if l>r:
            continue
        for invd in invD:
            a=u*mult*invd%M
            v=0 if side==0 else 2*((a-1)//4)%4
            adjust=M*(a*inv185%185)
            for t in shift[v]:
                s=(a+t-adjust)%Mgen
                q=l+(s-l)%Mgen
                if q<=r:
                    out.append((u,q))
    return [],out

def verdict(side,e):
    if e<=0 or (C1,C2)[side]%e:
        return "not a true input",[]
    wide,ps=candidates(side,e)
    if wide:
        return "outside coverage",wide
    other=(C2,C1)[side]
    ans=[]
    for u,q in ps:
        if other%q:
            continue
        E=e*q
        D=u*(C//E)
        U=(h*D+R//D)//2
        assert R%D==0 and 2*U==h*D+R//D
        if not (b**4<U*U<=2*b**4+25 and U%64==27 and U%3==2):
            continue
        if not all(row(U,j,p*p) for j,p in enumerate(F,1)):
            continue
        if any((U*U-pow(3,k,p))%p==0 for p in I for k in labels):
            continue
        ans.append((u,q,E,D,U))
    return "complete",ans

assert verdict(0,C1)==verdict(1,C2)==("complete",[])
assert verdict(0,1)[0]==verdict(1,1)[0]=="outside coverage"

# Formal cube control. Keep the native physical reads and force 97 | E.
a=114994634546402468287928558101007790393733057869377288906044949
m=138693046735692616127695819793516411284452489600600847729597536
assert gcd(m,97*185)==1 and chi(97)==0
for residue,p in ((0,97),(genus[2][0],185)):
    a+=m*((residue-a)*pow(m,-1,p)%p)
    m*=p
L=(C+hi-1)//hi
x=1<<((L.bit_length()+2)//3)
while True:
    y=(2*x+(L-1)//(x*x))//3
    if y>=x:
        break
    x=y
assert x**3<=L-1<(x+1)**3
x+=1
E=(x+(a-x)%m)**3
assert E%97==0 and L<=E<=C//lo and C%E
assert C*pow(E,-1,96)%96==37
e=E//97
wide,ps=candidates(0,e)
assert not wide and len(ps)==57 and (1,97) in ps
assert C1%e and verdict(0,e)==("not a true input",[])

def projected(e,u,q):
    n,E=u*C,e*q
    for j,p in enumerate(F,1):
        m=p*p
        if gcd(E,m)!=1 or not row(Umod(n*pow(E,-1,m)%m,m),j,m):
            return False
    for p in I:
        if gcd(E,p)!=1:
            return False
        U=Umod(n*pow(E,-1,p)%p,p)
        if any((U*U-pow(3,k,p))%p==0 for k in labels):
            return False
    return True

passed=[(u,q) for u,q in ps if projected(e,u,q)]
assert len(passed)==8 and all(q==97*u for u,q in passed)
assert [(u,q) for u,q in passed if gcd(q,P)==1]==[(1,97)]
assert gcd(C2,97)==1
e_cut=P*C*(hi-lo)//(Mgen*lo*hi)+1
g=isqrt(M//2)
unique_cut=(P*C+lo*g-1)//(lo*g)
print("CRT:",len(Dres),Mgen,36*len(Dres)*len(us))
print("control:",len(ps),len(passed),gcd(C2,97))
print("bounds:",e_cut.bit_length(),g,unique_cut.bit_length())
