"""Independent exact controls for the Gaussian extraction, cap, and CRT graph."""
from ast import Assign, Constant, Name, parse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SRC=ROOT/"sources"


def gauss(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c


def dotnorm(z):
    return sum(t*t for t in z)


def extraction(z,a,s,d,t):
    a,s,d,t=map(F,(a,s,d,t))
    n=dotnorm(z)
    w=tuple(x/(2*n) for x in gauss(z,(s-n*a,t-n*d)))
    zp=gauss(z,(a,0))
    zq=gauss(z,(0,d))
    w1=tuple(x+y for x,y in zip(w,zp))
    w2=tuple(x+y for x,y in zip(w,zq))
    w3=tuple(x+y for x,y in zip(w1,zq))
    lo=tuple(2*x for x in gauss(w,w3))
    hi=tuple(2*x for x in gauss(w1,w2))
    tr=((n*a)**2+s**2+(n*d)**2+t**2)/(2*n)
    assert dotnorm(lo)==tr**2-(a*s+d*t)**2
    assert dotnorm(hi)==tr**2-(a*s-d*t)**2
    u,v=z
    assert tuple(y-x for x,y in zip(lo,hi))==(-4*u*v*a*d,2*(u*u-v*v)*a*d)
    return tr,(w,w1,w2,w3),lo,hi


def integral(values):
    return all(F(v).denominator==1 for v in values)


def gaussian_controls():
    samples=(
        ((8,1), (2,164,1,77), (2,1), (46,78), (-18,330)),
        ((8,1), (F(2,5),60,5,337), (2,1), (-82,166), (-146,418)),
        ((8,1), (F(2,17),34,17,F(18469,17)), (F(30,17),F(-16,17)), (204,504), (140,756)),
        ((3,0), (F(2,3),6,1,15), (0,1), (-8,4), (-8,16)),
        ((8,1), (2,139,1,72), (F(1,2),F(1,2)), (5,26), (-59,278)),
    )
    for z,args,want,low,high in samples:
        _,ws,lo,hi=extraction(z,*args)
        assert (ws[0],lo,hi)==(want,low,high)
    for z,a,s,d,t in (((7,24),2,1326,1,543),((8,1),1,115,1,75)):
        _,ws,lo,hi=extraction(z,a,s,d,t)
        assert integral(ws[0]+lo+hi) and ws[0] in ((2,1),(3,1))
        assert gcd(dotnorm(z),d)==1 and gcd(*z)==1 and d%2==t%2
    assert dotnorm((7,24))==625 and gcd(65,1*75)==5
    _,ws,lo,hi=extraction((1,1),1,2,3,2)
    assert (ws[0],lo,hi)==((1,-1),(4,8),(-8,8))
    _,ws,lo,hi=extraction((1,1),1,2,2,2)
    assert (ws[0],lo,hi)==((F(1,2),F(-1,2)),(2,3),(-6,3))
    print("2310: five exact controls, primitive nonsquarefree norm 625, odd A with nonunit dt, two even-norm parity controls")


def crt(rows):
    x,period=0,1
    for modulus,y in rows:
        common=gcd(period,modulus)
        if (y-x)%common:
            return None
        second=modulus//common
        digit=((y-x)//common)*pow(period//common,-1,second)%second
        x,period=x+period*digit,period*second
    return x,period


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def read_stock():
    p=SRC/"2297/stock13.py"
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()=="55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae"
    source,separator,_=raw.decode().partition("\nmods = (32,13,73,53)\n")
    assert separator
    data={}
    exec(compile(source,str(p),"exec"),data)
    return data


def cap():
    k=read_stock()
    A,S,B,C,d,e,P,Q=(k[n] for n in ("A","S","B","C","d","e","P","Q"))
    E,FANO,INERT,R,V,L,H=(k[n] for n in ("E","F","I","R","V","L","H"))
    m=69768
    fixed=2*3*13*73*P*Q
    assert 2*A==3**22610*(3**m-1)
    assert all(map(prime,(*FANO,*INERT,68477)))
    f,g=919,123343105382171675857
    packets=[pair for pair in k["packets"] if pair!=(f*g,1)]
    assert len(packets)+1==len(k["packets"])

    def select(i,block):
        x=1
        for p,mult in block:
            i,j=divmod(i,mult+1)
            x*=p**j
        assert not i
        return x

    a=k["G"]//Q*P*73*f*select(2729,packets[:16])*sorted(
        prod(v**j for (v,_),j in zip(packets[16:],powers))
        for powers in product(*(range(mult+1) for _,mult in packets[16:]))
    )[56484]
    b,rem=divmod(A,a)
    assert not rem and k["G"]%Q==0
    assert sha256(format(a,"x").encode()).hexdigest()=="1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"
    assert R==169*d*d+e*e and d*e==S and V==isqrt(2*B*B+25)
    v0=26*V-R
    disc=v0*v0-676*A*A
    dd=isqrt(disc)
    assert L==isqrt((v0-dd-1)//338)+1 and H==isqrt((v0+dd)//338)

    def available(n):
        v=k["phi"](n)
        while (q:=gcd(v,fixed*n))>1:
            v//=q
        assert gcd(v,m//n)==1
        return gcd(v,b)

    K=available(612)
    assert K==40539299204929700829716413739437605208781223872263004253247958499013899438750485160700494721
    avail=available(1292)
    assert avail>K
    assert b%68477==0 and pow(3,1292,68477)==1
    assert all(pow(3,1292//q,68477)!=1 for q in (2,17,19))

    def marks(U,p,j):
        need=tuple((i&j).bit_count()%2 for i in range(1,8))
        have=[]
        for h in E:
            z=(U*U-pow(3,h,p*p))%(p*p)
            have.append(2 if not z else 1 if z%p==0 else 0)
        return tuple(have),tuple(have)==need

    menus=[]
    for p in (P,Q):
        wanted={(-26-R)%p,(26-R)%p}
        roots={h for h in range(1,p) if h*h%p in wanted}
        assert len(roots)==4
        j=FANO.index(p)+1
        assert all((pow(3,h,p)==1)==bool((i&j).bit_count()%2) for i,h in enumerate(E,1))
        assert A%p==0 and A%(p*p)!=0
        assert (a%p==0) != (b%p==0)
        menu={h*pow(b,-1,p)%p if a%p==0 else 13*a*pow(h,-1,p)%p for h in roots}
        assert len(menu)==4
        menus.append(sorted(menu))
    heads=[z for z in range(1,32,2)
           if (169*(a*pow(z,-1,128))**2+(b*z)**2+R)%128==26*27%128]
    ori=8*e*pow(b,-1,13)%13
    assert heads==[1,15,17,31] and ori==8 and (a%16,b%4)==(8,2)
    assert (169*a*a+b*b+R)%3==26*2%3
    words=[crt(((13,ori),(32,h),(P,p),(Q,q))) for h,p,q in product(heads,*menus)]
    M=13*32*P*Q
    assert M==2109176987485984 and len(set(words))==64
    assert a*K//L==12223254288402483 and a*K*(H-L)<4*L*H*M

    samples=(
        (17591952183003149931266752443874032075057400430379993903025475229606436654461640285512252457,
         2029761836802313,998199323,24421,(P,),(328989257413,15877760961959),98),
        (845435010245733771493024261866979298219504289305545700998396615559588647727489686779800543,
         159823905295313,4009021531,17329,(Q,),(506990119068,17319933360410),4),
    )
    for u,v,tag,tr,want,rem,expected in samples:
        assert 0<u<K and u%68477==0 and gcd(u*v,fixed)==1
        assert b%u==a%v==0 and gcd(u,v)==1
        assert gcd(u,3**(m//19)-1)==1
        aa,bb=a*u//v,b*v//u
        assert aa*bb==A and L<=aa<=H and bb%13==8*e%13
        U,ws,low,high=extraction((3,-2),aa,bb,d,e)
        assert integral((U,)+tuple(t for w in ws for t in w)+low+high)
        assert tuple(2*dotnorm(w) for w in ws)==(U-B,U-C,U+C,U+B)
        assert dotnorm(low)+3**184756+25==dotnorm(high)+3**45220+25==U**2+25
        assert 25+B*B<25+U**2<=2*(25+B*B)
        assert (U%2**32,U%13**4,U%64,U%3)==(tag,tr,27,2)
        U=int(U)
        assert tuple(p for j,p in enumerate(FANO,1) if marks(U,p,j)[1])==want
        assert all((U*U-pow(3,h,p))%p for p,h in product(INERT,E))
        assert (U%(P*P),U%(Q*Q))==rem
        print("2313: native",tag,"passes",want,"P/Q valuations",marks(U,P,6)[0],marks(U,Q,7)[0])

        bottom,top=(a*u+H-1)//H,a*u//L
        counts=[0,0,0]
        for w,M0 in words:
            assert M0==M
            r=w*u%M
            start=bottom+(r-bottom)%M
            vs=range(start,top+1,M)
            assert len(vs)<=4
            for v1 in vs:
                counts[0]+=1
                passed=True
                for j,p in ((6,P),(7,Q)):
                    p2=p*p
                    tau=v1*pow(u,-1,p2)%p2
                    ym=(169*a*a*pow(tau,-2,p2)+b*b*tau*tau+R)*pow(26,-1,p2)%p2
                    passed &= marks(ym,p,j)[1]
                counts[1]+=passed
                counts[2]+=passed and a%v1==0
        assert counts==[expected,expected,0]
        print("2313: literal numerator size",u.bit_length(),"K size",K.bit_length(),
              "available order-1292 size",avail.bit_length(),"joint",counts)


def h91():
    data={}
    for n in parse((SRC/"2311/verify.py").read_text()).body:
        if (isinstance(n,Assign) and isinstance(n.targets[0],Name)
                and isinstance(n.value,Constant)):
            data[n.targets[0].id]=n.value.value
    E,S=data["E"],data["S"]
    # Left-to-right powering via a separate multiplication matrix.
    def step(A,B,p):
        a,b,c,d=A
        e,f,g,h=B
        return (a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p

    def pell(n,p):
        x=(1,0,0,1)
        g=(39480499,250*2496966,2496966,39480499)
        for bit in bin(n)[2:]:
            x=step(x,x,p)
            if bit=="1":
                x=step(x,g,p)
        return x[0],x[2]

    def value(t,p):
        _,z=pell(E+S*t,p)
        return ((100*z*z+36)*z*z+5)%p

    r,p,q=5039,10079,161263
    L=811*1621
    assert all(map(prime,(229,811,1621,r,p,q)))
    ms=(229*r,r*p,p)
    A=(3043,9014)
    assert pell(S*ms[0],r*r)==(1,0)
    assert all(pell(S*(ms[0]//l),r*r)!=(1,0) for l in (229,r))
    x,z=pell(E+S*A[0],r*r)
    assert pell(E+S*A[1],r*r)==(x,-z%(r*r)) and value(A[0],r)!=0

    # Find the two base phases in each full prime-field revolution.
    phases={}
    for modulus,length in ((p,r),(q,p)):
        u,v=pell(S,modulus)
        x,z=pell(E,modulus)
        zero=[]
        for t in range(length):
            if ((100*z*z+36)*z*z+5)%modulus==0:
                zero.append(t)
            x,z=(u*x+250*v*z)%modulus,(v*x+u*z)%modulus
        assert (x,z)==pell(E,modulus) and pell(S,modulus)!=(1,0)
        phases[modulus]=zero
    assert phases=={p:[3043,3975],q:[3013,5656]}

    def digit(base,stride,prime,power,desired):
        m=prime**(power+1)
        a=value(base,m)
        assert (desired-a)%prime**power==0
        slope=(value(base+stride,m)-a)%m
        assert slope%prime**power==0 and gcd(slope//prime**power,prime)==1
        return ((desired-a)//prime**power)*pow(slope//prime**power,-1,prime)%prime

    B=[]
    for lead in (2760,9473):
        pair=tuple(t+r*digit(t,r,p,1,lead*p) for t in phases[p])
        assert all(value(t,p*p)==lead*p for t in pair)
        B.append(pair)
    assert B==[(305383,33850938),(24457310,9699011)]
    C=tuple(phases[q])

    def prefix(assign,rows,columns=(0,1,2)):
        return crt(((L,43494),)+tuple((ms[i],rows[i][assign[i]]) for i in columns))
    vs=list(product(range(2),repeat=3))
    assert [a for a in vs if prefix(a,(A,B[0],C))]==[(0,0,0),(1,1,1)]
    assert [a for a in vs if prefix(a,(A,B[1],C))]==[(0,0,1),(1,1,0)]
    assert not any(prefix((0,b,1),(A,B[0],C)) for b in range(2))
    assert all(any(prefix((0,b,1),(A,B[0],C),ij) for b in range(2))
               for ij in ((0,1),(0,2),(1,2)))
    period=397622200587208609104453811
    for assign,version,lead,witness in (
        ((0,0,0),0,73016,176683916979441981423023745),
        ((1,1,1),0,77696,27764278416237162637963998),
        ((0,0,1),1,77696,181414477044092081903259303),
    ):
        t0=C[assign[2]]
        t1=t0+p*digit(t0,p,q,1,0)
        t2=t1+p*q*digit(t1,p*q,q,2,lead*q*q)
        x,period0=prefix(assign,(A,B[version],C))
        assert crt(((period0,x),(q*q,t2)))==(witness,period)
        assert value(witness,q**3)==lead*q*q and value(witness,p*p)==(2760,9473)[version]*p
    assert all(pell(S*period,m)==(1,0) for m in (r*r,p*p,q**3))
    rows=((9*25,(1,-1)),(9*49,(1,-1)),(25*49,(1126,-1126)))
    assert not any(crt((modulus,rr[j]) for (modulus,rr),j in zip(rows,a)) for a in vs)
    assert all(any(crt(((rows[i][0],x),(rows[j][0],y))) for x,y in product(rows[i][1],rows[j][1]))
               for i,j in ((0,1),(0,2),(1,2)))
    print("2311: exact full reads, both 2-SAT truth tables, three lifted CRT residues and period",period)
    print("2311: A unit",value(A[0],r),"B inert valuation 1, C inert valuation 2 on witnessed progressions")


if __name__=="__main__":
    gaussian_controls()
    cap()
    h91()
