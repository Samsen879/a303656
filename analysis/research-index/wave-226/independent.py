"""Independently evaluate P6 scalar gates using only text and JSON inputs."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from json import loads
from math import isqrt, prod
from pathlib import Path


def load(path):
    return loads(Path(path).read_text())


def ceiling(x):
    return -(-x.numerator//x.denominator)


def root_bounds(x, bits=280):
    m=2**bits
    lower=isqrt(x.numerator*m*m//x.denominator)
    return F(lower,m), F(lower+1,m)


def log_bounds(x, n=120):
    """Enclose log(x) using 2 atanh((x-1)/(x+1))."""
    t=(x-1)/(x+1)
    square=t*t
    power=t
    acc=F(0)
    for j in range(n):
        acc+=power/(2*j+1)
        power*=square
    return 2*acc, 2*(acc+power/((2*n+1)*(1-square)))


def cyclotomic_gate():
    n=40000
    phi=list(range(n+1))
    mu=[1]*(n+1)
    mu[0]=0
    for p in range(2,n+1):
        if phi[p]==p:
            for i in range(p,n+1,p):
                phi[i]-=phi[i]//p
                mu[i]=-mu[i]
            for i in range(p*p,n+1,p*p):
                mu[i]=0
    for i in range(1,n+1):
        phi[i]+=phi[i-1]
        mu[i]+=mu[i-1]
    scale=10**12
    ln3_hi=ceiling(scale*log_bounds(F(3))[1])
    lower,upper=[],[]
    for j in range(1,21):
        lo,hi=log_bounds(F(3**j,3**j-1),24)
        lower.append(int(lo*scale))
        upper.append(ceiling(hi*scale))
    best=(F(0),0)
    for h in range(100,n+1):
        bound=ln3_hi*phi[h]+ceiling(F(scale*h,2*3**20))
        for j,(lo,hi) in enumerate(zip(lower,upper),1):
            m=mu[h//j]
            bound-=m*(lo if m>=0 else hi)
        ratio=F(bound,h*h*scale)
        assert ratio<F(341,1000)
        best=max(best,(ratio,h))
    assert best[1]==109 and best[0]>F(340,1000)
    print("cyclotomic log gate all 39901 orders; worst h=109",best[0])


def tails_and_split():
    # Coefficients from packing integral with D=(341/980)/z.
    c,a,b=F(51,50),F(6,5),F(2,5)
    rho=F(1000001,1000000)
    square_root=F(59,100)
    assert square_root**2>F(341,980)
    assert log_bounds(F(980,341))[1]<F(53,50)
    lead=rho*c*F(22,7)*square_root*(a/2)
    sub=rho*c*F(22,7)*square_root*((a/2)*F(53,50)+a+b)+F(99,80)
    end=rho*c*a*F(341,980)
    assert (lead<F(227,200) and sub<F(547,100) and end<F(427,1000))
    assert F(63,50)*(F(5,2)+4*F(200,199))<F(33,4)
    assert (36*2+8*3)*F(41,25)==F(3936,25)
    L=F(128)
    base=F(1,2)*(1+1/L)**2*(F(11,14)+F(3,8)/L)*(F(8,9)+1/(4*L))*F(87,32)
    five=base/(1-10/L)*prod(1-F(1,p*p)+F(d,p*p)/L for p,d in [(7,4),(11,5),(19,6),(23,7)])
    assert five==F(19614832074554446025531520525,19254670206553757244610052096)<F(51,50)
    assert base/(1-6/L)*(F(48,49)+4/(49*L))<1
    print("packing coefficients",lead,sub,end)
    print("split five-inert ratio bound at L=128",five)


def head():
    m=3220063
    fixed=Path("sources/1592-slice-totals.json")
    assert sha256(fixed.read_bytes()).hexdigest()=="7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8"
    score=load(fixed)
    winners=load("data/good_counts_independent.json")
    assert winners==load("data/independent_winner_counts.json")
    assert len(score)==len(winners)==216 and sum(winners)==356478558
    assert all(row["addresses"]==m and row["slice"]==i for i,row in enumerate(score))
    assert all(0<=x<=m for x in winners)
    originals=load("data/independent_all_marker_refund.json")
    tensor=load("data/full_marker_tensor.json")
    assert len(originals)==len(tensor)==36
    values={0:[],1:[]}
    for one,two in zip(originals,tensor):
        assert one["phi"]==two["phi"] and one["integer_v2"]==two["integer_score_v2"]
        values[sum(one["phi"])%2].append(one["integer_v2"])
    assert [min(v) for v in values.values()]==[31529377,51873836]
    assert F(31529377,41524211104000)>F(759,10**9)
    assert F(12968459,10090765253125)>F(1285,10**9)
    c,d,e=(F(x,10**24) for x in (271772074279126736580,759407019371064967,291803558458345998))
    u=F(7,4)
    K7=F(5599846886281208898725427468173385767431556053,5417061162504744415522843213079608981933593750)
    A=1/(1-e)
    rlo=(c-d)*F(2268000,m)
    rhi=rlo*F(1575,1095)
    amax=K7*(1+F(926977884,10**12))
    derivative=rlo*u*(u-1)**2/(A*(rhi+u)*(u-1+rhi*(u*amax-1))**2)
    ticks=[int(10**18*derivative*K7*F(x,10**9)) for x in (759,1285)]
    assert ticks==[149656799,253371525]
    adjusted=[F(int(row["score"])*1000-(ticks[0]*g+ticks[1]*(m-g)),m)
              for row,g in zip(score,winners)]
    baseline=[ceiling(sum(adjusted)/216),ceiling(max(adjusted[::2])),ceiling(max(adjusted[1::2]))]
    assert baseline==[224201827084073,225001625411569,226886806759915]
    assert [r for r,x in enumerate(adjusted) if x==max(adjusted)]==[71,179]
    slopes=load("data/weighted_head_independent.json")
    coeffs=[ceiling(v*10**18) for v in
            (F(sum(slopes["totals"]),216*m*10**24),F(max(slopes["totals"][::2]),m*10**24),
             F(max(slopes["totals"][1::2]),m*10**24))]
    assert coeffs==[7041247172467641,10243819122878448,5469663764095373]
    print("from frozen count and score data; refreshed 216 refunds",baseline)
    return baseline, coeffs


def endpoint_control():
    # Numerical endpoint comparisons below use an explicit pi bracket.
    pi_lower,pi_upper=F(314159,100000),F(314160,100000)
    X=F(65537,2)
    q=72
    # Same inner rectangle at these actual endpoints via integer tests.
    p3=[3**c for c in range(11) if 4*3**c<=X]
    p5=[5**d for d in range(9) if 4*5**d<=X]
    labels=[x+y for x,y in product(p3,p5)]
    assert len(labels)==54 and len(set(labels))==53
    norms=[0]*q
    for a,b in product(range(q),repeat=2):
        norms[(a*a+b*b)%q]+=1
    J=[F(sum(norms[(r-s)%q] for s in labels),q*len(labels)) for r in range(q)]
    top=int(2*X)
    r2=[0]*(top+1)
    for a,b in product(range(-isqrt(top),isqrt(top)+1),repeat=2):
        v=a*a+b*b
        if v<=top: r2[v]+=1
    means=[]
    for sign in (False,True):
        Fval=lambda r: (1 if not sign or r%4==0 else -2) if r%3!=1 else 0
        measured=F(sum(Fval(n%q)*r2[n-s] for n in range(int(X)+1,top+1) for s in labels),X*len(labels))
        pred=sum(J[r]*Fval(r) for r in range(q))/q
        size=sum(J[r]*abs(Fval(r)) for r in range(q))/q
        lowroot=root_bounds(X)[0]
        margin=(4*q/lowroot+q*q/X)*size
        assert max(abs(measured/pi_lower-pred),abs(measured/pi_upper-pred))<margin
        means.append((sign,measured,pred))
    prefix=[0]*(top+1)
    s,t=labels[0],labels[-1]
    assert s<t and t<=X/2
    for n in range(1,top+1):
        prefix[n]=prefix[n-1]+(r2[n]*r2[n+t-s] if n+t-s<=top else 0)
    assert prefix[int(2*X-t)]-prefix[int(X-t)]==sum(r2[n-s]*r2[n-t] for n in range(int(X)+1,top+1))
    print("nonintegral two-endpoint lattice and shifted-prefix controls",means)


def finite(baseline,coeff):
    ln2=log_bounds(F(2))[0]
    eps=F(1,2**220)
    assert (F(69,100)<ln2 and log_bounds(F(2))[1]<F(25,36)
            and 1000*(1+F(1,2**230))<1024)
    for s,i,t,split,desired,pay in [
        (174,0,F(29,2**31),F(23,2),224202369437801,542353726),
        (178,0,F(9,2**30),F(23,2),224202168635953,341551878),
        (196,1,F(3,2**29),F(12),225001963952546,338540976),
        (192,2,F(23,2**31),F(47,4),226887155599480,348839564)]:
        x=2**s
        z=21*x//64
        C=F(2*x,3)
        L=max(F(128),F(25*(s-1),36))
        assert split**2>F(51,50)*L and z>=3**99
        q_exp=F(104*z,69)
        assert F(x,2)-q_exp>230 and x-q_exp>70
        assert F(x,32)>100+10*2**33+220
        lo_logz=F(69*(s-2),100)
        B=(F(227,200)+F(547,100)/lo_logz)/isqrt(z)+F(427,1000*z)/lo_logz+F(5*3**40,4*z)
        r=(24*B+F(3936,25*z))/F(157,50)**2+(139*(1+F(25*s,18))+512)/C
        phi=9*F(15,8)*L/C
        assert phi<F(1,16)
        f=F(217) if i else 1+F(1,10**18)
        a=F(coeff[i],10**18)*split
        v=(F(227 if i else 225,10**6)+a*t/3)/(216 if i else 1)
        loss=a*t/3+f*(r+phi+3*eps)/t**2+2*f*(root_bounds(v*phi)[1]+3*eps)/t
        reserve=1 if i else 2
        assert ceiling(loss*10**18)==pay and baseline[i]+pay+reserve==desired
        assert pay<(550215105 if s==174 else 350000000)
        print("candidate exponent, scope, loss ticks, cap ticks",s,i,pay,desired)


cyclotomic_gate()
tails_and_split()
endpoint_control()
finite(*head())
