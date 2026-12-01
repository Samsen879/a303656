from itertools import product
from math import gcd, isqrt, lcm, prod
from sys import argv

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
us=sorted(prod(p for p,i in zip(P0,bits) if i)
          for bits in product((0,1),repeat=4))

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
    # A mandatory hit gives a quartic in D, exhausted by these roots.
    assert all(row(Umod(d,p),j,p) for d in ds)

def rho(n):
    return prod(1 if pow(n,(p-1)//2,p)==1 else -1
                for p in (3,29,5501))

assert rho(C1)==rho(C2)==1 and all(rho(u)==1 for u in us)
assert all(pow(d,14,29)==28 for d in rows[2])
assert all(pow(d,2750,5501)==1 for d in rows[3])

def extend(z,m,rs,p):
    inv=pow(m,-1,p)
    return [d+m*((r-d)*inv%p) for d in z for r in rs],m*p

Dres,M=[37,49],96
for i in (1,3,5,6):
    Dres,M=extend(Dres,M,rows[i],F[i])
assert len(Dres)==512 and M==3162150013900945389024
assert [d for d in range(1,128,4)
        if (h*d+R*pow(d,-1,128))%128==54]==[
            5,17,37,49,69,81,101,113]
invD=[pow(d,-1,M) for d in Dres]

V=isqrt(2*b**4+25)
J=isqrt(V*V-h*R)
lo,hi=(V-J+h-1)//h,(V+J)//h
assert (lo%2**32,hi%2**32)==(3880551174,2156302209)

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

def ranges(side,e,s,selected):
    Ci=(C1,C2)[side]
    for u in us:
        if selected:
            g=u*Ci*s
            yield u,(lo*e+g-1)//g,hi*e//g
        else:
            g=e*s
            yield u,(u*C+hi*g-1)//(hi*g),u*C//(lo*g)

def candidates(side,e,s,selected):
    assert e>0 and s>0 and gcd(e*s,Mgen)==1
    bounds=list(ranges(side,e,s,selected))
    if any(r-l>=Mgen for _,l,r in bounds):
        return None
    out=[]
    for u,l,r in bounds:
        if l>r:
            continue
        if selected:
            k=e*pow(u*(C1,C2)[side]*s,-1,M)%M
            residues=(k*D%M for D in Dres)
        else:
            k=u*C*pow(e*s,-1,M)%M
            residues=(k*d%M for d in invD)
        for a in residues:
            assert a%4==1
            v=0 if side==0 else 2*((a-1)//4)%4
            adjust=M*(a*inv185%185)
            for g in shift[v]:
                z=(a+g-adjust)%Mgen
                t=l+(z-l)%Mgen
                if t<=r:
                    out.append((u,t))
    return out

def verify(side,e,s,selected):
    ci,cj=((C1,C2),(C2,C1))[side]
    if min(e,s)<=0 or ci%e or cj%s:
        return "bad input",[]
    ps=candidates(side,e,s,selected)
    if ps is None:
        return "outside coverage",[]
    ans=[]
    for u,t in ps:
        d=s*t
        if cj%d:
            continue
        q=cj//d if selected else d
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

counts=[]
for i in (0,1):
    Ci,Cj=((C1,C2),(C2,C1))[i]
    sel=max(r-l for _,l,r in ranges(i,1,1,True))
    comp=max(r-l for _,l,r in ranges(i,1,1,False))
    seed=(hi-lo)//(Ci*Mgen)+1
    counts.append((sel.bit_length(),comp.bit_length(),seed.bit_length(),
                   (hi//Ci).bit_length()))
    assert verify(i,1,1,True)==verify(i,1,1,False)==("outside coverage",[])
    assert verify(i,1,Cj,True)==("complete",[])
assert counts==[(35860,74751,35781,35860),(35855,74751,35776,35856)]
print("e=1 bounds:",counts)

# Native-height formal control with e=1 and the selected-side chart.
a=114994634546402468287928558101007790393733057869377288906044949
m=138693046735692616127695819793516411284452489600600847729597536
want=C*pow(a**3,-1,m)%m
r=want*pow(97*C1,-1,m)%m
r+=m*((1-r)*pow(m,-1,185)%185)
m*=185
s=(lo+97*C1-1)//(97*C1)
s+=(r-s)%m
D=97*C1*s
assert D%(m//185)==want and lo<=D<=hi and D%96==37
assert chi(s)==chi(97)==0
ps=candidates(0,1,s,True)
assert ps==[(1,97)] and gcd(s,C2)==1
assert all(row(Umod(D,p*p),j,p*p) for j,p in enumerate(F,1))
assert all((Umod(D,p)**2-pow(3,k,p))%p for p in I for k in labels)
assert verify(0,1,s,True)==("bad input",[])
print("selected control:",s.bit_length(),len(ps),gcd(s,C2),D%96)

if "--clock" in argv:
    m=34884
    ds=[d for d in range(1,m) if m%d==0]
    assert len(ds)==47
    for exponents,bits in ((ds,446),(ds+[d+1 for d in ds],1309)):
        K=lcm(*(2*(m+sign*d) for d in exponents for sign in (-1,1)))
        assert K.bit_length()==bits
        gs=[gcd(Q,pow(3,K,Q)-1) for Q in (C1,C2)]
        assert gs==[1,1]
        print("order gcd:",bits,gs)
