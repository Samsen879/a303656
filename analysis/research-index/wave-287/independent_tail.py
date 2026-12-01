"""Independently directed upper integration for the marked-clock tail."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from math import gcd, isqrt, lcm, prod

Z, H3, H5 = 35*2**58, 53000**2, 1000**2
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
    assert ln(F(H3))[0]>21 and F(251,100)/21<F(3,25)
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

def integrate(marks,mod,N=2048,sub=192):
    rows = grouped_layers(marks,mod,N)
    def kernel(q,integrated_a,integrated_b):
        u = max(F(H3),sqrt_down((q+B3*H3**2)/A3))
        v = max(F(H5),sqrt_down((q+B5*H5**2)/A5))
        m = max(u,v)
        h = max(m,cube_down((q/RANK)**2))
        return ((integrated_a*ln(u)[1]+integrated_b)/(u*v)
                + ASYM*(integrated_a*ln(m)[1]+integrated_b)/cube_down((m*h)**2))
    def cell(left,width):
        # Simpler upper quadrature: bound both the kernel and density
        # separately at the left endpoint, with all arithmetic upwards.
        a = sum(ceil(width*A/(left+M)) for M,A,B in rows)
        b = sum(ceil(width*B/(left+M)) for M,A,B in rows)
        return ceil(kernel(left,a,b))
    total_cells = cell(F(0),F(2**24))
    for ex in range(24,108):
        width = F(2**ex,sub)
        for i in range(sub):
            total_cells += cell(2**ex+i*width,width)
    q = F(2**108)
    a,b = sum(x[1] for x in rows),sum(x[2] for x in rows)
    u,v,h = sqrt_down(q/A3),sqrt_down(q/A5),cube_down((q/RANK)**2)
    far = ((a*ln(u)[1]+b+F(a,2))/(u*v)
           +ASYM*(a*ln(u)[1]+b+F(9,14)*a)/(F(7,9)*cube_down((u*h)**2)))
    retained = (F(53,10)*F(15,37)
                *(F(297,250)*ln(F(H3))[1]+F(86,125))/(H3*isqrt(Z)*LZ))
    upper = LENGTH_FACTOR*(total_cells+far)/SUM+retained+F(9,Z)
    return ceil(upper*10**24),len(rows)

if __name__ == "__main__":
    local_controls()
    for label,marks,mod,limit in (("clock",(),1,1886000000),
                                  ("four",FOUR,336,1644000000),
                                  ("ten",TEN,5040,1586000000)):
        ret,layers = integrate(marks,mod)
        assert ret < limit
        print("independent left rectangles",label,ret,"positive layers",layers,flush=True)
