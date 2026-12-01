"""Independent exact PSD, mass, variance and onset ledgers for Wave 259."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial, gcd, isqrt, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
G = 10**12


def ceiling(x):
    return -((-x).__floor__())


@lru_cache(maxsize=None)
def logarithm(z):
    """Exact bounds by integrating the positive geometric series."""
    z = F(z)
    if z == 2:
        k, mantissa = 0, F(2)
    else:
        k = z.numerator.bit_length()-z.denominator.bit_length()
        mantissa = z/F(2)**k
        if mantissa < 1:
            k, mantissa = k-1, mantissa*2
    a = (mantissa-1)/(mantissa+1)
    terms = 26
    lo = sum(2*a**(2*i+1)/(2*i+1) for i in range(terms))
    hi = lo+2*a**(2*terms+1)/((2*terms+1)*(1-a*a))
    if k:
        b,c=logarithm(2)
        lo,hi=lo+k*b,hi+k*c
    return lo,hi


def outward(pair, g=G):
    return F((pair[0]*g).__floor__(),g), F(ceiling(pair[1]*g),g)


def floor_root(n, r):
    a,b=0,1 << ((n.bit_length()+r-1)//r+1)
    while b-a>1:
        m=(a+b)//2
        if m**r<=n:
            a=m
        else:
            b=m
    return a


def root_ceiling(x,r=2,g=10**100):
    return F(floor_root((x*g**r).__floor__(),r)+1,g)


def short_mass():
    D=10**6
    buckets=[tuple(map(int,line.split())) for line in (HERE/'core-buckets.txt').read_text().splitlines()]
    assert [k for k,_,_ in buckets]==list(range(30))
    assert sum(n for _,n,_ in buckets)==32296486
    assert sum(v for _,_,v in buckets)==9582433514834
    br=logarithm(8*10**9)[1]

    def envelope(v):
        c=F(1,840) if v>=br else F(3,125)
        return c*(1/v+F(3,2)/v**2)

    def lower(A,Ahi,B):
        if B<=Ahi:
            return 0
        result=logarithm(B/Ahi)[0]/2-envelope(A)-envelope(B)
        return F(max(0,(result*G).__floor__()),G)

    for L,threshold in ((F(254,5),F(31,2)),(F(5113,100),F(38929,2500))):
        one,pairs=F(0),F(0)
        for k,_,ticks in buckets:
            top=L-logarithm(2**k)[1]
            w=F(ticks,G)
            one+=w*(1+lower(*logarithm(D),top))
            for j in range(30):
                A=D*4**j
                B=4*A
                alo,ahi=logarithm(A)
                blo,bhi=logarithm(B)
                if 2*bhi>top:
                    break
                s=lower(alo,ahi,blo)
                cross=lower(blo,bhi,top-bhi)
                same=s*max(0,s-F(1,D))/2
                pairs+=w*(s*cross+same)
        assert one+pairs>threshold
        print('Short mass lower, one-prime and pair pieces:',str(L),
              *[str((v*G).__floor__()) for v in (one+pairs,one,pairs)],'at scale 10^12')


def panel_constants():
    D,B=10**6,2**34
    composite=bytearray(D+1)
    for n in range(2,isqrt(D)+1):
        if not composite[n]:
            composite[n*n::n]=b'\1'*((D-n*n)//n+1)
    # Use a different fixed-point precision and a rational tenth-root bisection.
    h=10**7
    ticks=sum(ceiling((root_ceiling(F(p),10,h)-1)*G/p)
              for p in range(7,D+1,4) if not composite[p])
    assert ticks<F(928,1000)*G
    lo=logarithm(D)[0]
    hi=logarithm(B)[1]
    a,b=lo/10,hi/10
    j=28
    integral=sum((b**n-a**n)/(n*factorial(n)) for n in range(1,j+1))
    integral+=b**(j+1)/(factorial(j+1)*(1-b/(j+2)))
    err=F(3,125)/lo
    exponent=F(ticks,G)+(F(1,2)+err)*integral+6*err/lo
    assert 4**10>D
    assert exponent<F(12,5)
    v=F(12,5)
    eu=sum(v**n/factorial(n) for n in range(29))+v**29/(factorial(29)*(1-v/30))
    assert eu<F(111,10)
    two,three=[root_ceiling(F(p),10,h) for p in (2,3)]
    dyadic=(1+two**2+two**3/2)/F(5,2)
    triadic=sum((three/3)**j for j in range(4))/F(40,27)
    assert dyadic*triadic<F(7,6)
    assert F(761,100)*hi<F(67,5)**2
    assert F(67,5)*F(111,10)*F(7,6)<174 and F(67,5)<14
    packed=1
    for k in range(1,32):
        z=3**k-1
        packed=packed//gcd(packed,z)*z
        if k>=20:
            assert logarithm(packed)[1]<F(9*k*k,25)
    assert 3**20<B
    lam=F(B,B-1)
    assert F(61,100)**2>F(9,25)/F(49,50)
    assert 2*9*lam**2*F(51,50)*F(22,7)*F(61,100)<36
    print('Tilt lower sieve cutoff, outward sum ticks and order coefficient:',D,ticks,'<36')


def joint_control():
    ps=(7,11,19)

    def order(a,p):
        v,k=a%p,1
        while v!=1:
            v=v*a%p
            k+=1
        return k

    n,m=[lcm(*(order(a,p) for p in ps)) for a in (9,5**18)]
    labels=[tuple((pow(9,u,p)+pow(5,8+18*v,p))%p for p in ps)
            for u,v in product(range(n),range(m))]
    factors=[F(p,p-1) for p in ps]
    found=False
    for r in range(7):
        old=[z for z in labels if z[0]!=r]
        low=factors[0]*F(len(old),len(labels))
        for b in range(11):
            middle=[z for z in old if z[1]!=b]
            panel=factors[0]*factors[1]*F(len(middle),len(labels))
            if not panel:
                continue
            hist=Counter(z[2] for z in middle)
            posts=[panel*factors[2]*(1-F(hist[i],len(middle))) for i in range(19)]
            assert sum(posts)/19==panel
            peak=F(9,order(9,19))
            var=sum((v-panel)**2 for v in posts)/19
            assert var<=F(19,18**2)*peak*panel
            if min(posts)<panel<max(posts):
                assert sum(1-v/panel for v in posts)==0
                assert sum(max(0,1-v/panel) for v in posts)>0
                found=True
                break
        if found:
            break
    assert found
    assert 1/logarithm(2)[0]<F(3,2)
    print('Shared-label conditional control:',n,m,r,b,str(low),str(panel),str(var))


def gate(x,w,kind):
    Z=21*x//64
    C=F(693147,10**6)*x
    assert F(693147,10**6)<logarithm(2)[0]
    lo,hi=outward(logarithm(Z))
    assert lo>=F(254,5) and hi<52 and Z>=3**31 and C>=max(140,2*Z)
    # The complete q has the same Chebyshev psi allowance as the frozen proof.
    assert F(104,69)*Z+230<F(x,2)
    assert F(x,32)>10*2**33+320 and 10**30<2**100
    assert 1000*(1+F(1,2**230))<1024
    # Whole window denominator reserve, including the unclipped periodic test.
    assert F(128**2+2,2**230)<F(1,10**18)
    cl,ch=outward(logarithm(C))
    c=F(891,500)
    W=root_ceiling(F(761,100)*hi,2,10**12)
    S=c*(hi+1/(2*lo))
    full=F(50,9)*(F(3,2)*(S-lo)+F(8,5))/C+(F(325,108)*Z+F(775,72)*S)/C**2
    lower=F(389,25) if kind=='old' else F(31,2)
    inert=F(50,9)*(W-lower)/C+(F(325,108)*Z+F(80,27)*W)/C**2
    assert 0<inert<full<F(1,16)
    if kind=='old':
        assert lo>=F(5113,100)
    else:
        # Derivative with respect to u=log C after cancelling e^(-u).
        # This is strict for u>=cl and log Z<=u.
        assert (4*c-2)*cl+F(9,4)>4*c
        assert cl>1
    series=(F(12,floor_root(Z**3,4))+F(168,floor_root(Z**7,8))
            +(6019+10*hi+37/lo)/Z)
    tail=(24*series+F(3936,25*Z))/F(157,50)**2
    if kind=='old':
        raw=F(101,100)*tail+(20000*(1+2*ch)+512)/C
    else:
        whole=2*c*(2*ch+1/(4*cl))
        E=(F(50,9)*(whole-2*lo+F(9,4))/C
           +F(1475,324)*whole/C**2)*4/F(157,50)**2
        assert E>0
        raw=(root_ceiling(tail)+root_ceiling(E))**2+(F(208,3)*(1+2*ch)+512)/C

    if x==2**75 and kind=='overlap':
        prior=F(101,100)*tail+(20000*(1+2*ch)+512)/C
        assert F(89429859,10**23)<prior<F(89429861,10**23)
        assert F(81555283,10**23)<raw<F(81555285,10**23)
        print('Pure s75 raw comparison:',format(float(prior),'.10g'),format(float(raw),'.10g'))
    A=1/(1-F(291803558458345998,10**24))
    beta=F(271012667259755671613,10**24)*A
    k0=F(8,225)
    cstar=root_ceiling(F(301,500)*hi,2,10**6)
    t=k0*w/cstar
    assert w>beta and 1+18/w<128
    peak=F(11,13)*(w-beta)/A
    delta=F(15,2)*peak**11*(w-beta-A*peak)**2/(A*w*w)
    norm=(cstar/k0)**2*((A-1)*F(7,20)+beta*F(31,100))/A**3+delta/t**2
    eps=F(1,2**220)
    f=1+F(1,10**18)
    factor=1
    if kind=='panel':
        factor=128
        tilt=root_ceiling(F(13,36)/C,10,10**30)
        small=F(50,9)*174*tilt/C+F(80,27)*14/C**2
        rem=(cstar/k0)**2*F(31,100)*36/(2**17*outward(logarithm(2**34))[0])
        assert 0<small<inert and 0<rem<norm
        assert rem/norm+small/inert<1
        # The feasible rectangle lies in the monotone side of both gradients.
        signed=2*f*(root_ceiling((norm-rem)*small)+root_ceiling(rem*(inert-small)))
    else:
        signed=2*f*root_ceiling(norm*inert)
    bare=delta+f*((raw+full+3*eps)/t**2+6*factor*eps/t)
    return [(10**18*v) for v in (bare+signed,bare,signed)]


def tick_audit():
    grid=[
      ('old',1334*2**65,F(1721,10000),784744738),
      ('old',1335*2**65,F(1721,10000),784379618),
      ('overlap',2**75,F(1735,10000),862623018),
      ('overlap',149*2**68,F(172,1000),786716743),
      ('overlap',75*2**69,F(172,1000),783532513),
      ('panel',2**75,F(1735,10000),829877690),
      ('panel',140*2**68,F(1727,10000),785387582),
      ('panel',141*2**68,F(863,5000),781957879),
    ]
    head,end,target=224201585006408,2,224202369437801
    room=target-head-end
    assert room==784431391
    for kind,x,w,n in grid:
        total,bare,signed=gate(x,w,kind)
        assert n-1<total<n
        if x==2**75 and kind=='overlap':
            assert ceiling(bare)==775076160<room
        if x==2**75 and kind=='panel':
            assert ceiling(signed)==54801531 and n-room==45446299
        if x==141*2**68:
            assert ceiling(signed)==52145805
        print(kind,x,w,n,'pass' if n<room else 'fails specified allocation')
    assert head+784379618+end==224202369386028
    assert head+783532513+end==224202368538923
    assert head+781957879+end==224202366964289


if __name__=='__main__':
    short_mass()
    panel_constants()
    joint_control()
    tick_audit()
