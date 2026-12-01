"""Independent exact H91 and D=13 mathematical controls."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import combinations,product
from math import gcd,isqrt,prod
from pathlib import Path
import json,re

root=Path(__file__).resolve().parent
W1=145136801226917022041956472894336429954

def h91_phase():
    data=(root/"sources/2411/frozen.inc").read_text()
    E,S=map(int,re.findall(r'"(\d+)"',data))
    old=(root/"sources/protected_h91.py").read_bytes()
    assert sha256(old).hexdigest()=="5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
    assert (E,S)==tuple(map(int,re.findall(rb"^[ES] = (\d+)$",old,flags=re.M)))
    def pell(n,m):
        # Matrix of multiplication by the native unit in basis 1,sqrt(250).
        def mm(x,y):
            return tuple(sum(x[2*i+k]*y[2*k+j] for k in (0,1))%m
                         for i,j in product(range(2),repeat=2))
        unit=(39480499,624241500,2496966,39480499)
        out=(1,0,0,1)
        for s in bin(n)[2:]:
            out=mm(out,out)
            if s=="1":
                out=mm(out,unit)
        return out[0],out[2]
    assert (E%10,S%10)==(2,0)
    assert pell(S,10)==(1,0) and pell(E,10)==(1,8)
    assert pell(S,11)==(1,0) and pell(E,11)==(1,0)
    for p,res,point in ((73,(11,23,5,43),20),(4259,(149,2754,2757,2986),2014)):
        assert all(p%d for d in range(2,isqrt(p)+1))
        assert pell(S,p)==(1,0)
        x,y=pell(E,p)
        r=(x*y+W1)%p
        value=(11*r*r+(200*y*y+36)*r-16)%p
        assert (x,y,r,value)==res and value not in {j*j%p for j in range(p)}
        assert W1%41!=4
        A,_,_,_,H=coeff(W1)
        assert (H if p==73 else A)%p==point*point%p and 2*point%p
    print("literal gamma^S periods, two nonsquare phase vetoes and auxiliary Hensel points")

def coeff(e):
    return 11*e*e+36*e-16,22*e+36,8011-17800*e-5500*e*e,-5500*e-8800,687500*e*e+2200000*e-1000000

def value(e,x,z=1):
    return sum(a*x**(4-i)*z**i for i,a in enumerate(coeff(e)))

def disc27(e):
    A,B,C,D,H=coeff(e)
    I=C*C-3*B*D+12*A*H
    J=-2*C**3+9*B*C*D-27*A*D*D-27*B*B*H+72*A*C*H
    return 4*I**3-J**2

def h91_local():
    # The potential e^12 through e^9 coefficients vanish. Interpolate the
    # full <=12 degree expression modulo 29, including its infinity value.
    p=29
    xs=tuple(range(13))
    a=[disc27(t)%p for t in xs]
    diffs=[]
    for i in xs:
        diffs.append(a[0])
        a=[(v-u)%p for u,v in zip(a,a[1:])]
    binpoly=[1]
    out=[0]*13
    for k,c in enumerate(diffs):
        for j,w in enumerate(binpoly):
            out[j]=(out[j]+c*w)%p
        temp=[0]*(len(binpoly)+1)
        for j,w in enumerate(binpoly):
            inv=pow(k+1,-1,p)
            temp[j]=(temp[j]-k*w*inv)%p
            temp[j+1]=(temp[j+1]+w*inv)%p
        binpoly=temp
    assert out==[7,7,4,24,17,14,28,18,15,0,0,0,0]
    # For integer inputs nonvanishing at every residue alone suffices.
    # The degree <=8 over Q is inherited from the exact Q2 symbolic proof.
    assert all(disc27(t)%p!=0 for t in range(p))
    for e in range(32):
        x,z=((1,2),(3,1),(1,0),(5,1),(1,6),(7,1),(1,4),(1,1))[e%8]
        assert gcd(x,z)==1 and value(e,x,z)%32==4
    for p in (3,5):
        squares={t*t%p for t in range(1,p)}
        assert all(value(e,1,0)%p in squares or value(e,1,1)%p in squares for e in range(p))
    for k in range(41):
        e=4+41*k
        assert value(e,13)%1681==41*(39-5*k)%1681
        assert value(e,34)%1681==41*(38-5*k)%1681
    for e,h in ((4,2),(660,3),(988,3)):
        x=abs(disc27(e)); s=0
        while x%41==0:
            x//=41;s+=1
        assert s==h
    assert value(660,13)//1681%41==32 and value(988,198)//1681%41==37
    assert value(660,13)%1681==value(988,198)%1681==0
    assert 11*4+36*2-16==100
    for A in range(170):
        assert sum(h%41 not in (18,27) for h in range(A+1))==A+1-(A+23)//41-(A+14)//41
    print("mod29 smoothness for every integer offset; all small residues; two 41 node branches and count")

@cache
def phi(n):
    if n==1:
        return 2
    small={k for k in range(1,isqrt(n)+1) if n%k==0}
    fac=small|{n//k for k in small}
    v,r=divmod(3**n-1,prod(phi(k) for k in sorted(fac-{n})))
    assert not r
    return v

def div(a,b):
    v,r=divmod(a,b)
    assert not r
    return v

def val(n,p):
    i=0
    while n%p==0:
        n//=p;i+=1
    return i

def stock_and_axes():
    B,C=3**92378,3**22610
    A,S=(B-C)//2,(B+C)//2
    assert gcd(A,S)==C and val(A*S,13)==1
    V=isqrt(2*B*B+25);W=26*V
    assert W**2<9*169*B*B
    axes=json.loads((root/"sources/2412/axes.json").read_bytes())
    assert (root/"sources/2412/axes.json").read_bytes()==(root/"sources/2416/axes.json").read_bytes()
    ps=(73,1181,29,5501,53,956353,5301533)
    exps=(20748,45220,13260,184756,15708,20020,12540)
    inerts=(7,11,19,23,31,101399)
    orig=[]
    for row,e,tag in zip(axes,(19486,21179),(1694572635,337744603)):
        a=int(row["a_hex"],16)
        d=row["q"]*3**e*prod(phi(j) for j in row["J"])
        s,t=div(A,a),div(S,d)
        orig.append((a,d))
        def orient(a,d,s,t):
            L,R=s-13*a,t-13*d
            x,y=div(3*L+2*R,26),div(3*R-2*L,26)
            U=B+2*(x*x+y*y)
            assert 26*U==169*(a*a+d*d)+s*s+t*t
            return x,y,U
        x,y,U=orient(a,d,s,t)
        assert B<U<=V and U%2**32==tag and (U%64,U%3)==(27,2)
        z=(x,y)
        p1=(x+3*a,y-2*a);p2=(x+2*d,y+3*d);p3=(p1[0]+2*d,p1[1]+3*d)
        for D,u,v in ((B,z,p3),(C,p1,p2)):
            r,h=u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]
            assert D*D+4*(r*r+h*h)==U*U
        for i,k in enumerate(exps,1):
            for j,p in enumerate(ps,1):
                v=(pow(U,2,p*p)-pow(3,k,p*p))%(p*p)
                assert (not v%p)==bool((i&j).bit_count()%2) and v
            assert all(pow(U,2,p)!=pow(3,k,p) for p in inerts)
        v=a*d
        g=gcd(v,S);m,T=v//g,S//g
        E=div(A,m)
        j=div(a,m)
        assert g%j==E%j==0
        L,R=169*m*m+T*T,169*g*g+E*E
        M=L*R
        assert M==(169*v-s*t)**2+169*B*B>169*B*B
        DD=isqrt(W*W-4*M)
        lo,hi=(W-DD+1)//2,(W+DD)//2
        assert lo<=L*j*j<=hi and (L*j*j)//9<lo<=hi<9*L*j*j
        if tag==337744603:
            assert [i for i in range(39) if ((s*3**i)-8*div(t,3**i))%169==39]==[0]
            assert [i for i in range(39) if ((s*3**i)-8*div(t,3**i))%169==130]==[36]
            for k,r in ((36,130),(39,39)):
                p=3**k
                _,_,bad=orient(div(a,p),d*p,s*p,div(t,p))
                assert (s*p-8*div(t,p))%169==r and bad>V
            T0=3*d
            t0=div(S,T0)
            nm=169*a*a+s*s+169*T0*T0+t0*t0
            assert T0%13==1 and d%13==9
            assert tuple(nm*pow(26,-1,p)%p for p in (73,*ps[-2:]))==(43,712155,2323942)
    print("both oriented norms and literal 49+42, unique inverse, signed width 39 and d'=3d failures")

    raw=(root/"sources/cunningham_pmain1126a.txt").read_bytes()
    assert sha256(raw).hexdigest()=="5a917968983744c9eaba595a553b4867952e06ee1ad78eb5dc30c8cb3d278670"
    txt=raw.decode()
    txt=re.sub(r"\\\s*\n\s*","",txt[txt.index("Table 3-"):txt.index("Table 5-")])
    d0=div(3**13*23676985187207678801*
        prod(phi(j) for j in (272,304,816,2448,2736,8208,139536)),
        1155979998277555969873265235621575441*5641553)
    ss=div(S,C)
    seeds={gcd(ss,int(x)) for x in re.findall(r"\d{10,}",txt)}
    seeds|={gcd(ss,phi(16*j)) for j in range(1,8722) if 8721%j==0}
    seeds|={gcd(ss,x) for d in (d0,*[j for i,j in orig]) for x in (d,div(S,d))}
    seeds.update((17,193,97,577,769,6529,40801,1155169,5641553))
    seeds.discard(1)
    while match:=next(((x,y,g) for x,y in combinations(sorted(seeds),2) if (g:=gcd(x,y))>1),None):
        x,y,g=match
        seeds=(seeds-{x,y})|({g,x//g,y//g}-{1})
    stock=[(x,2 if x==17 else 1) for x in sorted(seeds)]
    assert len(stock)==37 and prod(x**e for x,e in stock)==ss
    assert all(gcd(x,y)==1 for (x,_),(y,_) in combinations(stock,2))
    assert prod(e+1 for _,e in stock)==3*2**36
    data=[(format(x,"x"),k) for x,k in stock]
    assert data==literal_eval((root/"sources/2416/compact_stock.txt").read_text())
    print("stock digest",sha256(repr(data).encode()).hexdigest())

    # Derive the formal first-order exchange residue and confirm all rows;
    # block divisibility follows separately from the actual two allocations.
    W0=3**1292
    for a,d in orig:
        b,t=div(A,a),div(S,d)
        U=div(169*(a*a+d*d)+b*b+t*t,26)
        for j,x,y in ((8,a,b),(16,d,t)):
            blocks=[prod(phi(j*3**k*r) for r in (1,17,19,323)) for k in (1,2,3)]
            assert all(x%D and y%D for D in blocks) and all(gcd(x,y)==1 for x,y in combinations(blocks,2))
        for idx,p,l in ((6,956353,193127),(7,5301533,425607)):
            assert div(W0%(p*p)-1,p)==l
            shifts=[]
            for e,f in product(range(-13,14),repeat=2):
                dh=-l*pow(13,-1,p)*((169*a*a-b*b)*e+2*(169*d*d-t*t)*f)%p
                x=U+p*dh
                for j,k in enumerate(exps,1):
                    v=(pow(x,2,p*p)-pow(3,k,p*p))%(p*p)
                    assert (v%p==0)==bool((j&idx).bit_count()%2) and v
                shifts.append(dh)
            assert shifts.count(0)==1 and shifts[364]==0
    print("729 formal pairs per prime and witness; only zero preserves full residue; no whole blocks supplied")

if __name__=="__main__":
    h91_phase()
    h91_local()
    stock_and_axes()
