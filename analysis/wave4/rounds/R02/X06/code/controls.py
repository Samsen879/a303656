"""Direct finite controls for R02, using fixed targets and exact arithmetic."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
import sys


def orbit(base,p):
    result=[1]
    while (x:=result[-1]*base%p)!=1:
        result.append(x)
    return result


def fibre(p,c,z):
    a,b=orbit(9,p),orbit(25,p)
    right={5**c[1]*v%p:i for i,v in enumerate(b)}
    return [(i,right[y]) for i,v in enumerate(a) if (y:=(z-3**c[0]*v)%p) in right]


def value(p,c,a,b):
    return (3**c[0]*pow(9,a,p)+5**c[1]*pow(25,b,p))%p


def trace(p,c,z,ell):
    h,k=len(orbit(9,p)),len(orbit(25,p))
    r,t=h,k
    while r%ell==0:
        r//=ell
    while t%ell==0:
        t//=ell
    hits=Counter((a%r,b%t) for a,b in fibre(p,c,z))
    return lambda a,b:F(hits[a%r,b%t],(h//r)*(k//t))


def kernel(weights, factor, targets, c, delta):
    before=isqrt(len(weights))
    assert before**2==len(weights)
    after=before*factor
    parents=defaultdict(list)
    for a,b in product(range(after),repeat=2):
        parents[a%before,b%before].append(((a,b),any(value(p,c,a,b)==z for p,z in targets)))
    output={}
    for parent,children in parents.items():
        bad=sum(hit for _,hit in children)
        count=len(children)
        alpha=F(bad,count)
        for location,hit in children:
            if hit:
                multiplier=max(F(0),(alpha-delta)/(alpha*(1-delta)))
            else:
                multiplier=min(1/(1-alpha),1/(1-delta))
            output[location]=weights[parent]*multiplier/count
    assert sum(output.values())==1
    return output


def moments(weights,f,g):
    return (
        sum(w*f(*x) for x,w in weights.items()),
        sum(w*g(*x) for x,w in weights.items()),
        sum(w*f(*x)*g(*x) for x,w in weights.items()),
    )


def uniform(modulus):
    return {pair:F(1,modulus**2) for pair in product(range(modulus),repeat=2)}


def s1_pair():
    for c,old,pair,expect in [
        ((0,1),2,((43,0),(71,36)),(F(1,3675),F(1,3150),F(17,66150))),
        ((0,0),14,((43,7),(211,6)),(F(208,900*49**2),F(223,900*49**2),F(208,900*49**2))),
    ]:
        w=kernel(uniform(3),5,[(31,old)],c,F(1,4))
        f,g=(trace(p,c,z,7) for p,z in pair)
        a,b,joint=moments(w,f,g)
        haar=moments(uniform(15),f,g)[2]
        if old==2:
            compare=a*b
        else:
            compare=0
            for i in range(3):
                sub={x:v*3 for x,v in w.items() if x[0]%3==i}
                hsub={x:v*3 for x,v in uniform(15).items() if x[0]%3==i}
                left,right,_=moments(sub,f,g)
                assert (left,right)==moments(hsub,f,g)[:2]
                compare+=left*right/3
        assert (haar,joint,compare)==expect
        print("Haar, actual, comparison and ratio",haar,joint,compare,joint/compare)


def s1_shared():
    p,q=5167,19927
    c=(0,0)
    assert fibre(p,c,1929)==fibre(q,c,11767)==[(9,4)]
    assert set(fibre(7,c,3))=={(1,0),(0,2)}
    assert set(fibre(7,c,5))=={(0,1),(2,0)}
    good=kernel(uniform(1),3,[(7,3)],c,F(2,9))
    bad=kernel(uniform(1),3,[(7,5)],c,F(1,5))
    assert good[0,1]*9==F(9,7) and bad[0,1]*9==F(1,8)
    assert 81*(good[0,1]*9)==F(729,7) and 81/(bad[0,1]*9)==648
    print("Singleton common digit (9,4); absolute factor 729/7; singular ratio 648")


def s2_prefix():
    hits=[]
    fail=Counter()
    candidates=0
    max_number=0
    for k in range(1,31):
        h=3**k
        for m in range(1,isqrt(isqrt(isqrt(h)))+1,2):
            n=1+2*m*h
            if n<=10**7:
                continue
            candidates+=1
            max_number=max(n,max_number)
            powers=tuple(pow(a,h//3,n) for a in (9,25))
            pair=tuple(pow(u,3,n)==1 for u in powers)
            if not all(pair):
                fail[pair]+=1
                continue
            if powers==(1,1):
                continue
            assert (h+1)**2>n and any(gcd(u-1,n)==1 for u in powers)
            orders=tuple(next(i for i in range(k+1) if pow(a,3**i,n)==1) for a in (9,25))
            hits.append((k,m,n,orders))
    assert candidates==217 and max_number==25118718115547179
    assert fail=={(False,False):211,(True,False):2,(False,True):1}
    assert [(k,m,o) for k,m,n,o in hits]==[(16,1,(16,16)),(17,1,(15,17)),(30,1,(30,30))]
    assert hits[0][2]==86093443
    low=sum(F(1,3**k) for k,_,_,_ in hits)
    window=(F(3,2)+F(71)/(1-F(7,18)))/(2*3**31)
    unit=sum(F(1,3**k) for k in range(31,43) if k%4!=3 and k%6!=1)/(1-F(1,3**12))
    assert low==F(6377293,205891132094649)
    assert window==F(863,9059209812164556)
    assert low+window==F(280601755,9059209812164556)
    assert low+unit==F(282429056503,9118231936698355380)
    print("217 trials, exact order certificates",hits,"endpoints",low,low+window,low+unit)


def s2_inclusion():
    checked=0
    for r in range(31,289):
        if r%4==3 or r%6==1:
            continue
        n=2*3**r+1
        k=(8*r-1)//9
        assert all(pow(a,3**k,n)!=1 for a in (9,25))
        checked+=1
    assert checked==172
    print("172 exponents; both modular nonidentity checks per exponent")


def s3_common():
    c=(0,0)
    f,g=(trace(p,c,z,7) for p,z in ((631,2),(1051,1)))
    domain={(a,b) for a,b in product(range(45),range(225)) if a%15==b%5==0}
    kept={x for x in domain if value(19,c,*x)!=2}
    assert (len(domain),len(kept))==(135,130)
    haar=moments({x:F(1,len(domain)) for x in domain},f,g)
    actual=moments({x:F(1,len(kept)) for x in kept},f,g)
    assert haar==(F(1,147),F(1,735),F(1,108045))
    assert actual==(F(4,637),F(9,6370),F(3,312130))
    assert actual[2]/(actual[0]*actual[1])==F(13,12)
    c=(1,0)
    f,g=(trace(p,c,z,7) for p,z in ((211,12),(1471,0)))
    first=kernel(uniform(1),3,[(7,0)],c,F(1,4))
    second=kernel(first,5,[(11,2),(31,22)],c,F(1,4))
    assert moments(uniform(15),f,g)[2]==F(2,540225)
    assert moments(second,f,g)[2]==F(32,4862025)
    print("S3 conditional 13/12 and two-block 16/9; 135/130 states")


def s3_assembly():
    base=(285532340217875,514854705132053,607061034478787,423079690960657)
    savings=(0,0,150955159967,79151116200)
    tail=F(198763676678341549930562,10**25)
    values=[F(b-s,10**15)+tail for b,s in zip(base,savings)]
    ceilings=[-(-(x.numerator*10**6)//x.denominator) for x in values]
    assert ceilings==[305409,534732,626787,442877]
    assert all(x<=F(y,10**6) for x,y in zip(values,[305457,534760,626804,442877]))
    print("S3 exact reported inputs assemble to",ceilings)


def s4_order():
    assert gcd(9**3-1,25**9-1)==gcd(9**9-1,25**3-1)==56
    assert [len(orbit(q,p)) for p in (7,19) for q in (9,25)]==[3,3,9,9]
    print("S4 order restriction: gcd 56 both ways; 7 orders (3,3), 19 orders (9,9)")


def s4_phase():
    p=43
    z=3
    points=fibre(p,(0,0),z)
    gamma=pow(3,(p-1)//3,p)
    assert gamma!=1
    def label(x):
        return (1,gamma,gamma**2%p).index(pow(x,(p-1)//3,p))
    scale=pow(z,-1,p)
    raw=Counter((label(pow(9,a,p)),label(pow(25,b,p))) for a,b in points)
    normalized=Counter((label(scale*pow(9,a,p)),label(scale*pow(25,b,p))) for a,b in points)
    assert (raw[0,0],normalized[0,0])==(2,3)
    assert {(i+2)%3 for i in range(3)}=={0,1,2}
    assert normalized==Counter({((i-1)%3,(j-1)%3):n for (i,j),n in raw.items()})
    print("S4 p=43 fixed z=3 labelled 00 cell changes 2 to 3")


def s5_layers():
    pts=set(fibre(19,(0,0),2))
    counts=(len(pts),len({(a%3,b%3) for a,b in pts}),
            sum(a in (0,7,8) and b in (0,4,2) for a,b in pts),
            sum(a%3==b%3==2 for a,b in pts))
    assert counts==(5,4,3,2)
    assert sum(a%3==2 for a,_ in pts)==3
    for p,c,z,modulus,residue,expected in [
        (127,(0,0),1,(7,7),(6,2),2),
        (127,(0,0),3,(7,7),(3,4),2),
        (127,(0,1),0,(7,7),(0,3),3),
        (4051,(0,0),6,(81,81),(29,26),2),
        (4051,(0,0),6,(81,81),(7,68),2),
    ]:
        assert sum((a%modulus[0],b%modulus[1])==residue for a,b in fibre(p,c,z))==expected
    assert (len(orbit(9,4051)),len(orbit(25,4051)))==(405,2025)
    print("S5 p=19 5/4/3/2, p=127 2/2/3, p=4051 fixed z=6 both 2/125")


def s5_projection(c1,c2):
    p=1459
    x,y=orbit(9,p),orbit(25,p)
    occupancy=[0]*p
    reverse=[0]*p
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            z=(3**c1*a+5**c2*b)%p
            occupancy[z]|=1<<((i%3)*9+j%9)
            reverse[z]|=1<<((i%9)*3+j%3)
    assert all(x.bit_count()==27 for x in occupancy[1:])
    assert all(reverse[z].bit_count()==(26 if c1==0 and pow(z,729,p)==1458 else 27)
               for z in range(1,p))
    print("S5 p=1459 parity",c1,c2,"1458 fixed nonzero targets; all 27 cells")


def s5_pins():
    for p in (271,379):
        h,k=len(orbit(9,p)),len(orbit(25,p))
        a,b=h,k
        while a%3==0:
            a//=3
        while b%3==0:
            b//=3
        assert sorted((h//a,k//b))==[3,27]
        triples=0
        for c in product(range(2),repeat=2):
            for z in range(1,p):
                cells=defaultdict(list)
                for i,j in fibre(p,c,z):
                    cells[i%a,j%b].append((i if h//a==27 else j)%27)
                for vals in cells.values():
                    if len(vals)==3:
                        assert all(len({v//(3**digit)%3 for v in vals})>1 for digit in range(3))
                        triples+=1
        assert triples>0
        print("S5 canonical single trit checks",p,triples)


if __name__=="__main__":
    globals()[sys.argv[1]](*map(int,sys.argv[2:]))
