"""Separate bounded arithmetic and native-state controls for R04."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm
import sys


def cycle(g,p):
    out=[1]
    while (r:=out[-1]*g%p)!=1:
        out.append(r)
    return out


def val(p,a,b):
    return (pow(9,a,p)+pow(25,b,p))%p


def s1_witness():
    p=4051
    assert all(p%d for d in range(2,isqrt(p)+1))
    a,b=[cycle(g,p) for g in (9,25)]
    assert tuple(map(len,(a,b)))==(405,2025)
    bins=Counter((i%81,j%81) for i,x in enumerate(a) for j,y in enumerate(b)
                 if (x+y)%p==6)
    doubles={pt for pt,number in bins.items() if number==2}
    assert doubles=={(29,26),(7,68),(74,57)}
    assert max(bins.values())==2 and sum(n==1 for n in bins.values())==198
    same={(i,j) for i,j in doubles if pow(a[i],25,p)==pow(b[j],25,p)}
    assert same=={(29,26)}
    assert F(2,(len(a)//81)*(len(b)//81))==F(2,125)
    print("4051 fixed z=6, histogram 6360/198/3; equal/unequal wide cosets both attain 2/125")


def s1_gcd():
    shapes=[(3,9),(3,27),(9,27)]
    rows=[(gcd(9**a-1,25**b-1),gcd(9**b-1,25**a-1)) for a,b in shapes]
    assert rows==[(56,56),(56,56),(1064,1064)]
    print("Six low-three-power GCDs",rows)


def depth(x):
    n=0
    while x%3==0:
        x//=3
        n+=1
    return n


def step(a,b,sign):
    return a-2*sign*b,b+sign*a


def s2_depths():
    data=[
        (86093443,16,16,9,24212572,(15,16,56412582,1),45991),
        (258280327,15,17,25,104564853,(17,17,1,216758952),132861),
        (411782264189299,30,30,9,84686327651192,(30,28,352317975155975,1),87538746639),
    ]
    found=[]
    for p,i,j,g,d,expected,entry in data:
        k=max(i,j)
        h=3**k
        assert p==2*h+1 and (h+1)**2>p
        assert gcd(pow(g,h//3,p)-1,p)==1 and pow(g,h,p)==1
        assert all(pow(b,3**e,p)==1 and pow(b,3**(e-1),p)!=1
                   for b,e in ((9,i),(25,j)))
        assert pow(g,d,p)==34-g
        dep=0
        if i==j:
            flags=[]
            a,b=1,0
            for s in range(1,k+1):
                a,b=step(a,b,1)
                flags.append(any((a+sign*d*b)%3**s==0 for sign in (1,-1)))
            dep=max((s for s,ok in enumerate(flags,1) if ok),default=0)
            assert dep==min(k,depth(d*d+2))
        root=2
        modulus=3
        while modulus<h:
            root=next(root+t*modulus for t in range(3)
                      if ((root+t*modulus)**2+2)%(3*modulus)==0)
            modulus*=3
        a,b=(1,d) if g==9 else (d,1)
        u,v=[k-depth(val) for val in (a*root+b,a*root-b)]
        x,y=1,0
        for sign,e in ((1,u-1),(-1,v-1)):
            for _ in range(e):
                x,y=step(x,y,sign)
        assert (u,v,pow(9,x,p)*pow(25,y,p)%p,pow(9,-2*y,p)*pow(25,x,p)%p)==expected
        q=h.bit_length()-1
        price=(q+1)*(1+q.bit_length())**2
        assert entry==h//price+1
        found.append(dep)
        print(p,"orders",i,j,"depth",dep,"entry price",entry,"cell",expected)
    assert found==[1,0,2]


def s2_bridge():
    def price(k):
        j=(3**k).bit_length()-1
        return (j+1)*(1+j.bit_length())**2
    assert 3**32//price(32)==741504677411
    assert 3**31//(21*price(31))==12005313824
    assert 3**31<84**8 and (2*3**31+1)%5==0
    for log2 in (F(630,1000),F(631,1000)):
        for k in range(1,19):
            allowed=[r for r in range(k)
                     if 49*3**(k+r)>25*k*k*3**18
                     and 3**r*(price(k)*log2)**2>(k*3**9)**2]
            assert allowed==list(range(12,k))
    # At 18, b=3^9; at 19, log(1+x)<=x bounds the five factors.
    assert F(19,18)**10<3
    assert F(867+378+4786+190,1000*3**9)<F(1,3150)
    assert F(628+4786+190,1000*3**9)<F(1,3500)
    assert F(478492366119934455461,10**20)<F(4786,1000)
    print("Frozen endpoints 741504677411 and 12005313824; k<=18 bridge cells r>=12; k=18 equality, k=19 strict; reported budget sum arithmetic passes")


def mixed(x,y):
    return abs(pow(9,max(x,0))*pow(25,max(y,0))-pow(9,max(-x,0))*pow(25,max(-y,0)))


def s2_g6(sign):
    x,y=1,0
    for _ in range(12):
        x,y=step(x,y,1)
    a,b=729*x,sign*729*y
    scalar=gcd(9**729-1,25**729-1)
    assert scalar==13431978358904
    pair=mixed(a,b),mixed(-2*b,a)
    assert all(x%scalar==0 for x in pair)
    # Strip the known common divisor before applying Euclid.
    assert gcd(*(x//scalar for x in pair))==1
    print("Exact mixed G6 branch",sign,scalar)


def logarithm(x,n=36):
    t=(x-1)/(x+1)
    total=2*sum(t**(2*j+1)/(2*j+1) for j in range(n))
    return total,total+2*t**(2*n+1)/((2*n+1)*(1-t*t))


def s3_rounding():
    k=11
    H=3**k
    j=H.bit_length()-1
    L=1+j.bit_length()
    log2=logarithm(F(2))
    adjust=logarithm(F(11,8))
    s=[1+3*a+b for a,b in zip(log2,adjust)]
    low=s[0]*(1+logarithm(s[0])[0])**2
    high=s[1]*(1+logarithm(s[1])[1])**2
    rx=(F(H,2048)/high,F(H,2048)/low)
    uy=F(2**j,32*L*L)
    assert 1<rx[0]<rx[1]<8 and 4**3<=uy<5**3
    assert rx[0]/uy>F(1,64)
    assert rx[0]/uy>=F(L*L,64)/high
    assert F(1,64)>=F(L*L,512)/low
    print("k=11 lambda=1: floor radii (1,4), cube ratio 1/64; real ratio is strictly larger; rounded /512 bound passes on this control")


def s4_stride():
    rows=[
        (211,(35,35),(68,113),((121,79),(113,87)),200),
        (271,(5,27),(61,502),((187,238),(10,144)),154),
        (1171,(39,45),(92,197),((549,625),(978,196)),3),
        (1171,(39,45),(122,203),((202,350),(547,5)),552),
    ]
    conditions=[]
    for p,orders,ts,pairs,z in rows:
        assert tuple(len(cycle(g,p)) for g in (729,25))==orders
        h=lcm(*orders)
        assert all(gcd(t,h)==1 for t in ts)
        values=tuple((pow(729,t,p),pow(25,t,p)) for t in ts)
        assert values==pairs and values[0]!=values[1] and z!=0
        assert all(sum(pair)%p==z for pair in values)
        conditions.append((h,ts[1]-ts[0]))
        print("Stride collision",p,h,ts,values,z)
    assert min(d for d in range(1,316) if all(dt%gcd(d,h) for h,dt in conditions))==315


def s4_head():
    primes=(7,11,19,31,43,71,127,211,379,631,883)
    targets=(5,9,5,9,21,60,89,97,105,369,729)
    units=[t for t in range(315) if gcd(t,315)==1]
    assert len(units)==144
    assert all(pow(729,315,p)==pow(25,315,p)==1 for p in primes)
    results=[]
    for slope in (1,2):
        counts=Counter(sum(val(p,3*t,slope*t)==z for p,z in zip(primes,targets)) for t in units)
        results.append(counts)
    assert results[0]=={0:54,1:90} and results[1]=={1:79,2:56,3:9}
    print("Fixed 11-head table, 54/0 survivors; slope-2 hit multiplicities 79/56/9")


def s5_fresh():
    native=[[(a,b) for a,b in product(range(len(cycle(9,p))),range(len(cycle(25,p))))
             if val(p,a,b)==z] for p,z in ((7,2),(31,5),(271,1))]
    assert native==[[(0,0)],[(9,0)],[(9,18)]]
    for labels in ((2,5,1),(1,1,21)):
        table=[]
        for a,b in product(range(3),range(27)):
            bad=val(7,a,b)==labels[0]
            p={i for i in range(5) if val(31,a+3*i,b)==labels[1]}
            q={i for i in range(5) if val(271,a+3*i,b)==labels[2]}
            table.append((bad,F(len(p),5),F(len(q),5),F(len(p&q),5)))
        assert len(table)==81 and sum(r[0] for r in table)==9
        for delta,n in [(F(1,18),2),(F(1,10),10),(F(999,9000),1000),(F(1,9),None),(F(1,2),None)]:
            mass=max(F(0),(F(1,9)-delta)/(1-delta))
            mu_p=mu_q=joint=shared=F(0)
            for bad,p,q,both in table:
                weight=mass/9 if bad else (1-mass)/72
                mu_p+=weight*p
                mu_q+=weight*q
                joint+=weight*p*q
                shared+=weight*both
            if n:
                assert mu_p==F(1,5*(8*n+1)) and mu_q==F(1,45*(8*n+1))
                assert joint==F(1,225*(8*n+1)) and joint/(mu_p*mu_q)==8*n+1
                assert shared==(5*joint if labels[0]==2 else 0)
            else:
                assert mu_p==mu_q==joint==shared==0
            print(labels,delta,mu_p,mu_q,joint,shared)


if __name__=="__main__":
    globals()[sys.argv[1]](*map(int,sys.argv[2:]))
