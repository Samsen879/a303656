"""Independently directed upper integration for the marked-clock tail."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, lcm, prod

Z, H3, H5 = 18*2**57, 35000**2, 1000**2
FOUR = ((5,4),(13,3),(17,16),(29,28))
TEN = FOUR+((37,18),(41,8),(61,10),(73,12),(97,48),(113,112))
GRID = 10**26
SUM = 10**57

def ceil(x):
    return -(-x.numerator//x.denominator)

def cube_floor(n):
    if not n:
        return 0
    x = 1 << ((n.bit_length()+2)//3)
    while True:
        y = (2*x+n//(x*x))//3
        if y>=x:
            assert x**3<=n<(x+1)**3
            return x
        x = y

def sqrt_down(x):
    return F(isqrt(x.numerator*GRID**2//x.denominator),GRID)

def cube_down(x):
    return F(cube_floor(x.numerator*GRID**3//x.denominator),GRID)

def log_unit_bounds(x):
    # log x = 2*(u+u^3/3+...), 1<=x<=2. Fixed-point up/down.
    u = (x-1)/(x+1)
    U, L = ceil(u*GRID), int(u*GRID)
    up,down = U,L
    hi,lo = 0,0
    for n in range(1,58,2):
        hi += (up+n-1)//n
        lo += down//n
        up = -((-up*U*U)//GRID**2)
        down = down*L*L//GRID**2
    hi += ceil(F(up,59)/(1-F(U,GRID)**2))
    return F(2*lo,GRID),F(2*hi,GRID)

log2 = log_unit_bounds(F(2))

@cache
def ln(x):
    e = x.numerator.bit_length()-x.denominator.bit_length()
    scale = F(2)**e
    if x<scale:
        e -= 1
        scale /= 2
    l,h = log_unit_bounds(x/scale)
    return l+e*log2[e<0],h+e*log2[e>=0]

LZ = ln(F(Z))[0]
assert LZ>40 and Z>8*10**9
ALPHA = F(891,3700)
OFFSET = ALPHA/10+F(3,185)
A3,A5,B3,B5 = F(167,500),F(49,100),F(3339,10000),F(4891,10000)
RANK,ASYM = F(391,100),F(12,5)
LENGTH_FACTOR = F(Z,Z-1)/LZ

def order(a,p):
    u,k = a%p,1
    while u!=1:
        u = (u*a)%p
        k += 1
    return k

def law(q):
    def cycle(a):
        seen = {}
        v = 1 % q
        while v not in seen:
            seen[v] = len(seen)
            v = a*v % q
        return list(seen)[seen[v]:]
    c,d = cycle(3),cycle(5)
    return Counter((s+t)%q for s in c for t in d),len(c)*len(d)

def rho(q):
    table,n=law(q)
    return F(sum(v*v for v in table.values()),n*n)

def local_controls():
    assert rho(13*25) == F(1,160) and rho(13)==F(1,8)
    assert min(rho(13),F(1,order(3,25)))==F(1,20)
    checks = 0
    for p in (7,13,17,19,29):
        for m in (1,5,25,49,121):
            if gcd(p,m)!=1:
                continue
            k=order(3,m) if m!=1 else 1
            for v in ((1,2) if m<=25 and p<=19 else (1,)):
                a=order(3,p)
                assert rho(p**v*m)<=rho(p)*F(gcd(a,k),k)
                checks+=1
    assert all(all(p%d for d in range(2,isqrt(p)+1)) and p%4==1 and
               order(3,p)==d for p,d in TEN)
    assert lcm(*(d for p,d in FOUR)) == 336 and lcm(*(d for p,d in TEN))==5040
    p0 = 2*prod(p for p in range(3,35802,4)
               if all(p%d for d in range(2,isqrt(p)+1)))
    extra = p0*prod(p for p,d in TEN)
    assert extra.bit_length()*log2[1]<400000
    assert ln(F(3))[1]<F(1099,1000) and H3>401000000
    assert ln(F(35000**2))[0]>F(251,12) and F(251,100)/ln(F(35000**2))[0]<F(3,25)
    assert ln(F(11,10))[1]<F(1,10)
    assert F(1,420)/LZ+F(1,Z)<F(1,10000)
    assert F(1,1152)>F(1,840)/LZ
    print("stationary controls",checks,"rho(325)",rho(325),
          "moduli",336,5040,"adjoined bits",extra.bit_length(),flush=True)

def grouped_layers(marks,mod,N):
    # Enumerate weights by exact residue and extract positive superlevel sets.
    reps = [r for r in range(mod) if gcd(r,mod)==1]
    phi = len(reps)
    guaranteed = [[order//gcd(order,r-1) for p,order in marks] for r in reps]
    classes = Counter(tuple(row) for row in guaranteed)
    assert sum(classes.values())==phi
    assert all(mod%d==0 for _,d in marks)
    totals = defaultdict(lambda:(F(0),F(0)))
    totients = list(range(N+1))
    for p in range(2,N+1):
        if totients[p]==p:
            for j in range(p,N+1,p):
                totients[j] -= totients[j]//p
    cphi = 0
    for n in range(1,N+1):
        cphi += totients[n]
        weights = Counter()
        for clocks,num in classes.items():
            weight = prod((F(p-1,p) for (p,_),d in zip(marks,clocks) if n<d), start=F(1))
            weights[weight] += num
        running = 0
        breaks = sorted(weights,reverse=True)+[F(0)]
        for upper,lower in zip(breaks,breaks[1:]):
            running += weights[upper]
            mass = (upper-lower)/(n*(n+1))
            a,b = totals[running]
            totals[running] = a+ALPHA*mass,b+(ALPHA*ln(F(cphi))[1]+OFFSET)*mass
        assert running==phi
        if n in (1,3,27,111) and marks:
            mean = sum(weight*num for weight,num in weights.items())
            assert mean == sum(prod((F(p-1,p) for (p,_),d in zip(marks,clocks) if n<d),start=F(1))
                               for clocks in guaranteed)
    assert all(d<=N for _,d in marks)
    a,b = totals[phi]
    totals[phi] = (a+ALPHA/(N+1),
                   b+(2*ALPHA*(ln(F(N+1))[1]+1)+OFFSET)/(N+1))
    rows=[]
    for count,(a,b) in sorted(totals.items()):
        if count==phi:
            upper,lower = F(10001,10000),F(9999,10000)
        else:
            eps=1/(840*LZ)
            upper,lower = count*(F(1,phi)+eps),count*(F(1,phi)-eps)
        assert 0<lower<upper
        rows.append((lower*Z,ceil(upper*a*SUM),ceil(upper*b*SUM)))
    return rows

def for_point(Z0,H30,H50,sub=72):
    global Z,H3,H5,LZ
    Z,H3,H5=Z0,H30,H50
    LZ=ln(F(Z))[0]
    assert LZ>40 and ln(F(H3))[0]>F(251,12)
    assert F(15,37)*F(Z,Z-1)*(F(297,250)+F(86,125)/LZ)*F(10003,10000)<F(1,2)
    assert F(16)*F(31,100)**2*F(19,100)<F(8,27)
    rows=grouped_layers(TEN,5040,512)
    assert len(rows)==116
    eps=1/(840*LZ)
    # On every row the lower and upper slopes identify the same positive class-set layer.
    layers=[]
    for E,A,B in rows:
        slope=E/Z
        upper=F(10001,10000) if slope==F(9999,10000) else (
            slope*(F(1,1152)+eps)/(F(1,1152)-eps)
        )
        layers.append((E,A,B,upper))

    D=F(21,10)
    unit=F(1,GRID)
    sqrt_upper=lambda x: sqrt_down(x)+unit
    sqrt57=sqrt_upper(F(57))
    def kernel(t, far=False):
        u = sqrt_down((t+(0 if far else B3*H3**2))/A3)
        v = sqrt_down((t+(0 if far else B5*H5**2))/A5)
        if not far:
            u,v=max(u,F(H3)),max(v,F(H5))
        n=cube_down((t/D)**2)
        if not far:
            n=max(n,u,v)
        n4=sqrt_down(sqrt_down(n))
        return (1/(u*v),6/sqrt_down(u*v*n),sqrt57/(sqrt_down(u)*n4),
                sqrt57/(sqrt_down(v)*n4)),(ln(F(u))[1],ln(F(n))[1])
    def cell(t,width):
        qa,qb,pa,pb=0,0,0,0
        for E,A,B,upper in layers:
            x=E+t
            r=F(width,2*x+width)
            # log(1+width/x)=2*atanh(r), bounded above by its first
            # term plus a geometric upper bound for the positive tail.
            mass=2*r+2*r**3/(3*(1-r*r))
            p0=sqrt_down(max(Z,x/upper))
            qa+=ceil(mass*A)
            qb+=ceil(mass*B)
            pa+=ceil(mass*A/p0)
            pb+=ceil(mass*B/p0)
        q,(lx,lnn)=kernel(t)
        return [ceil(v*(a*l+b)) for v,(l,a,b) in zip(q,(
            (lx,qa,qb),(lx,qa,qb),(lx,pa,pb),(lnn,pa,pb)
        ))]
    subtotal=cell(F(0),F(2**24))
    for k in range(24,108):
        step=F(2**k,sub)
        for i in range(sub):
            bound=cell(2**k+i*step,step)
            for j,x in enumerate(bound):
                subtotal[j]+=x
    end=F(2**108)
    q,(lx,lnn)=kernel(end,True)
    rates=((F(1),F(1,2),lx),(F(5,6),F(1,2),lx),
           (F(11,12),F(1,2),lx),(F(11,12),F(2,3),lnn))
    for i,(r,d,l) in enumerate(rates):
        far=sum(q[i]*(sqrt_upper(upper/end) if i>=2 else 1)*(A*(l+d/r)+B)/r
                for E,A,B,upper in layers)
        subtotal[i]+=ceil(far)
    K=F(Z,Z-1)/LZ
    vals=[K*F(x,SUM) for x in subtotal]
    fixed=F(19,4*Z)+F(53,10)*F(15,37)*(F(297,250)*ln(F(H3))[1]+F(86,125))/(H3*isqrt(Z)*LZ)
    return [ceil(x*10**24) for x in (*vals,fixed,sum(vals)+fixed)]

if __name__=="__main__":
    local_controls()
    for s,Z,H3,H5,coarse in (
        (63,18*2**57,35000**2,1000**2,915887981),
        (64,20*2**58,36000**2,1000**2,505039187),
    ):
        y=for_point(Z,H3,H5)
        assert y[-1]<=coarse,(s,y,coarse)
        print(s,*y,flush=True)
