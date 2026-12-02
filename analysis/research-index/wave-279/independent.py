"""Independent exact packing, whole-window arithmetic and native endpoint checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, factorial, gcd, isqrt, lcm, prod
from functools import cache

UNIT=10**35
BUCKETS=180
THRESHOLD=2**20
R0,A0,B0=F(15,37),F(297,250),F(86,125)
A3,A5,B3,B5=F(167,500),F(49,100),F(3339,10000),F(4891,10000)
RANK,INTERSECTION,EXP=F(391,100),F(12,5),F(7,9)
BASE=224201585006408
TICKS=10**18
ARGS=((66,37*2**59,59000**2,1000**2,F(13,100),F(2880,TICKS),True),
      (67,19*2**61,38000**2,35000**2,F(53,500),F(3,10**15),False))


def cup(a,b):
    return -(-a//b)


def down(x):
    return int(x*UNIT//1)


def up(x):
    return ceil(x*UNIT)


def reduced_log(m):
    z=(m-1)/(m+1)
    assert 0<=z<=F(1,3)
    a,b=down(z),up(z)
    a2,b2=a*a//UNIT,cup(b*b,UNIT)
    lo=hi=0
    for i in range(43):
        lo+=2*a//(2*i+1)
        hi+=cup(2*b,2*i+1)
        a,b=a*a2//UNIT,cup(b*b2,UNIT)
    hi+=cup(2*b*UNIT,87*(UNIT-b2))
    return lo,hi


LOG2=reduced_log(F(2))


@cache
def ln(x):
    x=F(x)
    n=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**n:
        n-=1
    a,b=reduced_log(x/F(2)**n)
    lo,hi=LOG2 if n>=0 else LOG2[::-1]
    return F(a+n*lo,UNIT),F(b+n*hi,UNIT)


def rootint(n,k):
    if k==2:
        return isqrt(n)
    if not n:
        return 0
    hi=1<<cup(n.bit_length(),k)
    # Integer Newton with an explicit floor fence.
    while True:
        y=((k-1)*hi+n//hi**(k-1))//k
        if y>=hi:
            assert hi**k<=n<(hi+1)**k
            return hi
        hi=y


def bounds(x,k=2,grid=UNIT):
    q=F(x)
    z=rootint(q.numerator*grid**k//q.denominator,k)
    return F(z,grid),F(z+1,grid)


def analytic_constants():
    def atan(x):
        lo=sum(((-1)**k*x**(2*k+1)/(2*k+1) for k in range(12)),F(0))
        return lo,lo+x**25/25
    a0,a1=atan(F(1,5))
    b0,b1=atan(F(1,239))
    pi0,pi1=16*a0-4*b1,16*a1-4*b0
    assert F(157,50)<pi0<pi1<F(22,7)
    assert F(216,25)*ln(3)[1]*ln(5)[1]<RANK**2
    for b,a,m in ((3,A3,B3),(5,A5,B5)):
        h=10**6
        err=(ln(h)[1]+F(3,2))/h+F(1,2*h*h)
        assert (3/pi0**2+err)*ln(b)[1]+F(b,(b-1)**2*h)<a
        assert 3*ln(b)[0]/pi1**2-err*ln(b)[1]-F(b,(b-1)**2*h)>m
    # A lower PI fence suffices for the sine comparison via x-x^3/6.
    x=F(157,225)
    assert x-x**3/6>F(16,25)
    assert F(793,1000)**3<F(1,2)<F(4,5)**3
    assert 125**3<4*99**3
    assert F(15625,19602)+F(2000,1249)<F(12,5)
    assert 2*(F(63,40)+F(40000,39999)*F(53,50))<F(53,10)
    assert F(1,420*44)+F(1,2**64)<F(1,10000)
    assert F(10001,10000)+F(51,50)*(F(1,2**32)+F(76,2**42))<F(1001,1000)
    # [9/10 c,3/5 c] length lower bounds and the AP exponent are also checked at onset.
    assert F(3,4)+F(1003,4004)*F(99,100)+F(2,4096)+F(2,16384)<F(8191,8192)


def asym_amplitude(q,H3,H5,shift):
    if shift:
        x=max(F(H3),bounds((q+B3*H3**2)/A3)[0])
        y=max(F(H5),bounds((q+B5*H5**2)/A5)[0])
        big=max(x,y)
        joint=max(big,bounds((q/RANK)**2,3)[0])
    else:
        big=bounds(q/A3)[0]
        joint=bounds((q/RANK)**2,3)[0]
    return INTERSECTION/bounds((big*joint)**2,3)[0]


def phi(q):
    assert 0<q<F(1,35801) and A0*ln(1/q)[0]+B0>2*A0
    return q*(A0*ln(1/q)[1]+B0)


def tail_gate(Z,H3,H5,shifted):
    lo,hi=ln(Z)
    E=F(9999,10000)*Z
    K=F(Z,Z-1)*F(10001,10000)/lo
    if shifted:
        left,right,slices=25,109,288
        main=phi(asym_amplitude(F(0),H3,H5,True))*2**left/E
        # Left rectangles in q, integrated against the actual reciprocal kernel.
        # Its exact log mass is bounded using the convex trapezoid.
        accumulator=0
        SUMGRID=10**64
        for j in range(left,right):
            step=F(2**j,slices)
            p=F(2**j)
            for _ in range(slices):
                m=step*(1/(E+p)+1/(E+p+step))/2
                val=phi(asym_amplitude(p,H3,H5,True))*m
                accumulator+=ceil(SUMGRID*val)
                p+=step
        x=asym_amplitude(F(2**right),H3,H5,False)
        far=x/EXP*(A0*ln(1/x)[1]+B0+A0)
        main=K*R0*(main+F(accumulator,SUMGRID)+far)
        dia=bounds(A5/(H3**2*E))[1]
    else:
        a,b=bounds(A3**3*RANK**4/E**7,9)
        cl,cu=INTERSECTION*a,INTERSECTION*b
        assert cu**3<INTERSECTION**3/max(H3,H5)**4
        main=K*R0*cu*((A0*ln(1/cl)[1]+B0)*F(275,56)+A0/EXP)
        dia=bounds(A3/(min(H3,H5)**2*E))[1]
    assert 0<dia<F(1,H3*H5)
    diagonal=K*R0*dia*((A0*ln(1/dia)[1]+B0)*F(22,7)+2*A0)
    powers=F(53,10)*R0*(A0*ln(H3)[1]+B0)/(H3*isqrt(Z)*lo)
    baseline=F(9,Z)
    # Direct Abel for 3/p pays less than the deliberately coarser 9/Z.
    eps=F(1,10000)
    assert 3*R0*F(Z,Z-1)*((1+eps)*(A0+B0/lo)+2*eps*(A0+B0/lo))<9
    return main,diagonal,powers,baseline


def primes_to(n):
    # Odd-only Eratosthenes, returned in increasing order.
    half=(n+1)//2
    flags=bytearray(b"\1")*half
    flags[0]=0
    for k in range(3,isqrt(n)+1,2):
        if flags[k//2]:
            start=k*k//2
            flags[start::k]=b"\0"*((half-1-start)//k+1)
    return (2,*[2*i+1 for i,p in enumerate(flags) if p])


def shift_row(z,row,j,c):
    j0=max(0,BUCKETS-j)
    a,b=c.numerator,c.denominator
    for i in range(j0):
        z[i+j]+=cup(row[i]*a,b)
    z[-1]+=cup(sum(row[j0:])*a,b)


@cache
def row_data():
    row=[UNIT]+[0]*BUCKETS
    ps=[p for p in primes_to(THRESHOLD) if p>=7 and p%4==3]
    for p in ps:
        shift_row(row,row[:],(((p-1)//2)**2-1).bit_length(),F(1,p))
    assert len(ps)==41071
    print('initial inert-prime count',len(ps),flush=True)
    x=THRESHOLD
    blocks=[(None,tuple(row))]
    for j in range(41,101):
        y=isqrt(2**j)
        lx,ux=ln(x)
        ly,uy=ln(y)
        epsilon=F(1,840) if x>=8*10**9 else F(3,125)
        mass=F(up(ln(uy/lx)[1]/2+epsilon*(F(3,2)/lx**2+F(1,2)/ly**2+1/lx-1/uy)),UNIT)
        assert 0<mass<1 and 9*(j-2)>=BUCKETS
        z=[0]*(BUCKETS+1)
        for k in range(1,9):
            shift_row(z,row,k*(j-2),mass**k/factorial(k))
        z[-1]+=ceil(2*mass**9*sum(row)/factorial(9))
        row=[a+b for a,b in zip(row,z)]
        blocks.append((x,tuple(z)))
        x=y
    return blocks,x


def cap_h(x):
    return max(min(x/4,F(171573,10**6)),1-1/x)


def signed_certificate(c,cs,dtest,wi,thin):
    lower3,lower5=F(9,10)*c,F(3,5)*c
    D=[]
    cumulative=[]
    k0=F(8,225)
    for base,row in row_data()[0]:
        r=F(sum(row),UNIT)
        v3,v5=F(row[-1],UNIT),F(row[-1],UNIT)*F(40,27)
        for j,count in enumerate(row[:-1]):
            x=2*bounds(2**j)[1]
            weight=F(count,UNIT)
            v3+=weight*cap_h(x/(lower3-3))
            v5+=weight*sum(cap_h(x*3**max(e-1,0)/lower5)/3**e for e in range(4))
        axis3=F(100,27)*v3/lower3+F(40,9)*r/lower3**2
        axis5=F(5,2)*v5/lower5
        if thin:
            val=(bounds(F(3,2)*(axis3+axis5))[1]+bounds(F(50,9)*r)[1]/lower3)**2
        else:
            val=(bounds(axis3)[1]+bounds(axis5)[1])**2
        D.append(val)
        cumulative.append(dtest if base is None else min(dtest,F(31,100)*F(217,100)*(cs/k0)**2/
                                            bounds(base*ln(base)[0])[0]))
    full=F(50,9)*wi/c+F(80,27)*wi/c**2
    if thin:
        full=(bounds(F(3,4)*full)[1]+bounds(F(3,2)*wi)[1]/lower3)**2
    D.append(full)
    x=row_data()[1]
    cumulative.extend((min(dtest,F(31,100)*F(217,100)*(cs/k0)**2/bounds(x*ln(x)[0])[0]),F(0)))
    assert len(D)==62 and all(u>=v for u,v in zip(cumulative,cumulative[1:]))
    # Upper concave hull of prefix discrepancy weight and prefix released tail cap.
    hull=[(F(0),F(0),0)]
    q=F(0)
    for i,this in enumerate(D,1):
        q+=this
        point=(q,cumulative[0]-cumulative[i],i)
        while len(hull)>1:
            x0,y0,_=hull[-2]
            x1,y1,_=hull[-1]
            if (y1-y0)*(point[0]-x1)>(point[1]-y1)*(x1-x0):
                break
            hull.pop()
        hull.append(point)
    slopes=[(v[1]-u[1])/(v[0]-u[0]) for u,v in zip(hull,hull[1:])]
    assert all(aa>bb for aa,bb in zip(slopes,slopes[1:])) and slopes[-1]>0
    return 2*sum((bounds((v[0]-u[0])*(v[1]-u[1]))[1] for u,v in zip(hull,hull[1:])),F()),len(slopes)


def window_gate(s,Z,H3,H5,w,tail,thin):
    C=F(693147,10**6)*2**s
    c=F(99,100)*C
    L,U=ln(Z)
    l,u=ln(c)
    logspill=A3*H3**2+A5*H5**2
    slack=C/2-F(1001,1000)*Z-logspill-230*ln(2)[1]
    assert slack> (175*10**15 if s==66 else 5858*10**15)
    assert C<2**s*ln(2)[0] and Z>2**64 and 44<L<U<52
    assert c>Z/2 and c>2*U+140 and c*c>9*Z and U/ln(2)[0]<76
    for p,h in ((3,F(9,10)),(5,F(3,5))):
        assert (c-ln(4)[1])/ln(p)[1]>h*c
    omega=logspill/((Z-1)*L)
    assert 0<omega<F(1,100)
    gs=F(891,500)*(2*u+1/(4*l))
    sm=F(89,50)*(L-1/(2*L))*(1-F(3,isqrt(Z)))
    mhi=5*gs/37-2*sm/15
    mlo=5*F(891,500)*(2*l+1/(4*u))/37-2*F(89,50)*U/15
    assert mlo>F(1,2)>F(891,1850)
    EH=F(50,9)*mhi/c+F(125,444)*gs/c**2
    dinv=F(2500,24649)
    EL=F(50*8*1917,9)*dinv*gs/(Z*c)+F(1915*2950,81)*dinv*gs/c**2
    TL=(360000*U+4500000)*dinv/Z**2
    high=(bounds(tail)[1]+bounds(EH)[1])**2+26*(1+2*u)/c
    low=(bounds(TL)[1]+bounds(EL)[1])**2+F(208*1915,3)*(1+2*u)/(Z*c)
    sq=F(891,500)*(U+1/(2*L))/(1-omega)
    wi=bounds(F(761,100)*U,grid=10**12)[1]/(1-omega)
    phi_raw=F(50,9)*(F(3,2)*(sq-L)+F(8,5))/c+F(325,108)*Z/c**2+F(775,72)*sq/c**2
    assert 0<phi_raw<F(1,16)
    a=1/(1-F(291803558458345998,10**24))
    beta=a*F(271772074279126736580-759407019371064967,10**24)
    k0=F(8,225)
    cs=bounds(F(301,500)*U/(1-2*omega),grid=10**6)[1]
    t=k0*w/cs
    assert w>beta and t>F(1,2**12)
    extra=F(1123,200)*F(4*11**11,13**13)*(w-beta)**13/(a**12*w**2)
    moment=(cs/k0)**2/a**3*(F(7,20)*(a-1)+F(31,100)*beta)+extra/t**2
    v=F(137,20)*(cs/(k0*a))**2
    f=1+F(1,TICKS)
    cross,pools=signed_certificate(c,cs,moment,wi,thin)
    # A loose independent m0 logarithm bound suffices for the AP endpoint error.
    assert ln(35801)[1]<11 and 35801*11+6<2**20
    assert 39*ln(10)[1]+4*(ln(2)[1]+2**20)+24*ln(2)[1]-C/8192<-220*ln(2)[1]
    ap=10*f*F(1,2**220)*(1/t**2+1/t)
    ledger=(extra,f*v*high,2*f*low/t**2,
            f*512*C/(c*c*t*t),f*phi_raw/t**2,f*cross,ap)
    pays=tuple(ceil(a*TICKS) for a in ledger)
    pay=ceil(sum(ledger)*TICKS)
    print(s,"cstar",cs,"t",t,"62 bands and pools",pools)
    print(s,"ledger",pays,"total",pay,"cap",BASE+pay+2,flush=True)
    return pay


def orbit(base,p):
    start=1
    out=[start]
    x=base%p
    while x!=start:
        out.append(x)
        x=x*base%p
    return out


def exact_controls():
    ps=[p for p in primes_to(35801) if p%4==3]
    euler=2*prod(F(p,p-1) for p in ps)
    assert len(ps)==1914 and F(37,5)<euler<F(15,2)
    assert F(297,500)+F(1,2)>F(251,3300)
    assert F(297,500)-F(251,3300)>F(1,2)
    print("complete 1914-prime low Euler exclusion verified exactly")
    for p in (13,19,31,41,73,193):
        A,B=orbit(3,p),orbit(5,p)
        G={a*b%p for a in A for b in B}
        h=len(G)
        ct=Counter((x+y)%p for x,y in product(A,B))
        rho=F(sum(x*x for x in ct.values()),(len(A)*len(B))**2)
        d1,d2=(Counter(pow((x-1)%p,h,p) for x in R if x!=1) for R in (A,B))
        assert rho==F(1,len(A)*len(B))+F(sum(d1[k]*v for k,v in d2.items()),len(A)*len(B)*h)
    # Full small LCM: p=5 remains valid for the base-3 retained-power argument.
    Z,H3,H5=8,4,4
    q=lcm(lcm(*range(1,Z+1)),*[3**j-1 for j in range(1,H3+1)],
          *[5**j-1 for j in range(1,H5+1)])
    assert q%13==0 and q%5==0
    for p in (5,13):
        m=p
        while q%m==0:
            m*=p
        assert len(orbit(3,m))>H3
    for e in (1,2,3):
        q=13**e
        A,B=orbit(3,q),orbit(5,q)
        filt=Counter((x+y)%q for x,y in product(A,B))
        assert F(sum(a*a for a in filt.values()),(len(A)*len(B))**2)==F(1,8*13**(e-1))

    # Modulus with full 2, 3 and 5 powers. Compare direct norm kernel to the primitive decomposition.
    Q=5400
    # An eventual cycle of powers can have a nonunit preperiod.
    def powers(b,d,L=None):
        x=1
        seen={}
        seq=[]
        while x not in seen:
            seen[x]=len(seq);seq.append(x);x=x*b%d
        if L is None:
            return seq[seen[x]:]
        return [pow(b,i,d) for i in range(L)]
    def difference(d):
        out=Counter()
        for L,V,i in ((2,1,1),(None,None,-1)):
            a,b=powers(3,d,L),powers(5,d,V)
            mass=F(i,len(a)*len(b))
            out.update({p:ct*mass for p,ct in Counter((x+y)%d for x,y in product(a,b)).items()})
        return out
    local=[]
    for m in (8,27,25):
        c=Counter((x*x+y*y)%m for x,y in product(range(m),repeat=2))
        local.append((m,c))
    kernel=[F(prod(rep[(p%m)] for m,rep in local),Q) for p in range(Q)]
    q=Q
    D=difference(q)
    direct=sum((sum(v*kernel[(p-u)%q] for u,v in D.items()))**2 for p in range(q))/q
    values={}
    fourier=F(0)
    for d in (d for d in range(1,Q+1) if Q%d==0):
        values[d]=d*sum(v*v for v in difference(d).values())-sum(y for a,y in values.items() if d%a==0)
        fourier+=F(1 if d%2 else 4 if not d%4 else 0,d*d)*values[d]
    assert direct==fourier
    assert direct>0
    for m in (2**512,2**512+1):
        for z in (-1,0,1):
            X=m+F(1,2)+F(z,2**260)
            N=(2*X)//1-X//1
            assert abs(N-X)<=F(1,2) and X/N<1+F(1,TICKS)
            for q in (17,216,5400):
                for r in (0,1,q-1):
                    count=((2*X)//1-r)//q-(X//1-r)//q
                    assert abs(count-F(N,q))<1
    print("coset collision, late powers at retained 5 and 13, all-depth 13 control, full-Q Fourier",direct,"and real floor controls verified")


if __name__=="__main__":
    analytic_constants()
    exact_controls()
    for s,Z,H3,H5,w,tail,thin in ARGS:
        parts=tail_gate(Z,H3,H5,thin)
        assert sum(parts)<tail
        print(s,"independent complete tail upper component ceilings at 1e24",
              [ceil(x*10**24) for x in parts],ceil(sum(parts)*10**24),flush=True)
        assert window_gate(s,Z,H3,H5,w,tail,thin)=={66:755123149,67:697870091}[s]
