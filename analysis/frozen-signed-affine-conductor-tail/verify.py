from collections import Counter
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import ceil, factorial, floor, isqrt, prod

def mean(xs):
    xs=list(xs)
    return sum(xs, F(0))/len(xs)

def norm(d):
    C=Counter((x*x+y*y)%d for x,y in product(range(d),repeat=2))
    return [F(C[r],d) for r in range(d)]

X=F(457,4)
L=[next(i for i in range(20) if (4*b**i)**100>X**99) for b in (3,5)]
J=[3**u+5**v for u,v in product(*map(range,L))]
assert L==[4,3] and J.count(28)==2
N = floor(2*X) - floor(X)
assert N == 114 and N != X
assert (floor(X-28), floor(2*X-28)) == (86, 200)
assert all(floor(2*X-s)-floor(X-s)==N and (2*X-s)-(X-s)==X for s in J)
p,q=7,19
F0=64*27*5*17
M=F0*p*q
assert pow(3,147,M)==pow(3,3,M) and pow(5,145,M)==pow(5,1,M)
assert pow(3,1011,M*p)==pow(3,3,M*p) and pow(5,1009,M*p)==pow(5,1,M*p)
for base, start in ((3, 3), (5, 1)):
    full = Counter(pow(base,i,M*p)%M for i in range(start,start+1008))
    small = Counter(pow(base,i,M) for i in range(start,start+144))
    assert full == Counter({s:7*n for s,n in small.items()})
H=[(pow(3,u,M)+pow(5,v,M))%M for u,v in product(range(3,147),range(1,145))]
mu=Counter({s:F(n,len(J)) for s,n in Counter(J).items()})
for s,n in Counter(H).items():mu[s]-=F(n,len(H))
phase=[pow(9,u,p*q)+1 for u in range(9)]
gamma=F(61,50)
c=F(6,7)*F(18,19)
assert 1/(gamma*c)>1
n8,n27,n64,n49=map(norm,(8,27,64,49))
assert all(mean(n49[r::7])==F(8,7)-(r==0) for r in range(7))
phase_mark=[((pow(9,u,64)+pow(5,18*v,64))%64,pow(9,u,5),
              (pow(9,u,17)+pow(5,18*v,17))%17)
             for u,v in product(range(8),repeat=2)]
def marks(n):
    rlist=list(range(n%8,64,8))
    data={}
    for r in rlist:
        h=[]
        for x in range(5):
            v=[F(0)]*17
            for s,z,y in phase_mark:v[y]+=n64[(r-s)%64]*(1+(x==z))
            assert sum(v)==64*n8[(n-2)%8]*(1+F(x in (1,4),2))
            b5=F(2,3) if x in (1,4) else F(1)
            h.append([b5*(F(16,17)*F(81,85)+(1-F(4,5)*t/sum(v))/17) for t in v])
        data[r]=[[F(4,25)*sum(h[x][sy] for x in range(5))+h[sx][sy]/5
                  for sy in range(17)] for sx in range(5)]
    @cache
    def inner(s64,s5,s17):
        return mean(n64[(r-s64)%64]*data[r][s5][s17] for r in rlist)
    return lambda s: n27[(n-s)%27]*inner(s%64,s%5,s%17)

def check(n):
    low=marks(n)
    T=[[F(0)]*q for _ in range(p)]
    for s,mass in mu.items():
        T[s%p][s%q]+=mass*low(s)
    R=list(map(sum,T)); C=list(map(sum,zip(*T))); d=sum(R)
    g0=[[1-gamma*mean(F(s%p!=y and s%q!=z) for s in phase)
         for z in range(q)] for y in range(p)]
    g=[[max(F(0),v) if d>=0 else v for v in row] for row in g0]
    D=[[F(p+1,p)*F(q+1,q)*d-F(q+1,q)*R[y]-F(p+1,p)*C[z]+T[y][z]-d
        for z in range(q)] for y in range(p)]
    for y,z in product(range(p),range(q)):
        direct = sum(T[i][j]*(F(p+1,p)-(i==y))*(F(q+1,q)-(j==z))
                     for i,j in product(range(p),range(q))) - d
        assert direct == D[y][z]
    assert mean(value for row in D for value in row) == 0
    full=mean(D[y][z]*g[y][z] for y,z in product(range(p),range(q)))
    clip=mean(D[y][z]*(g[y][z]-g0[y][z]) for y,z in product(range(p),range(q)))
    def beta(y,s,r):return (F(y==s%r)-1/F(r))/(r-1)
    one=-gamma*c*sum(T[y][z]*mean(beta(y,s,p)+beta(z,s,q) for s in phase)
                 for y,z in product(range(p),range(q)))
    two=-gamma*c*sum(T[y][z]*mean(beta(y,s,p)*beta(z,s,q) for s in phase)
                 for y,z in product(range(p),range(q)))
    assert one+two==mean(D[y][z]*g0[y][z] for y,z in product(range(p),range(q)))
    assert full==one+two+clip
    return d,full,one,two,clip
A0=1/(1-F(291803558458345998,10**24))
b0=A0*F(271772074279126736580-759407019371064967,10**24)
for n, d0, all0, clip0 in (
    (12, F(2040961,10404000), -F(1011721310197,559010431350000), F(6057059418419,4024875105720000)),
    (86, F(1120669,5508000), F(119142878131117,20124375528600000), -F(2850155361839,591893397900000)),
):
    out=check(n)
    assert (out[0],out[1],out[4])==(d0,all0,clip0)
    assert n8[(n-2)%8]>0 and n%3!=1
    print(f"control {n}: d_Z={out[0]} center={out[1]} clip={out[4]}")
gamma=1/(c*(A0+b0))
lo,hi=check(12),check(86)
assert lo[0]>0 and hi[0]>0 and lo[1]<0<hi[1] and lo[4]>0>hi[4]
assert X < 116 <= 2*X and X < 12+216 <= 2*X
on_window = check(116)
assert on_window[0] == F(14993,277440)
assert on_window[1] == F(79330783998216244829139935464589,955908008988790320923977382582808000)
assert on_window[4] < 0
print("native threshold formula: both signs and both literal low representatives checked")

Z,W=2**26,F(1,50)
# log 2 > 9/13 and log 3 < 11/10, hence log 9 / log Z < 11/90.
assert 2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(3)) > F(9,13)
assert sum(F(11,10)**j/factorial(j) for j in range(6)) > 3
K=F(11,90*Z)
assert F(1,6)+F(1,2*128)+F(1,3*128**2)+F(9,16)<F(3,4)
cube=F(3,2)**3*F(3,8)*K**2*(W**2/2)**2
gap=F(553,10**11)-F(25,64)*K**2*128**2-W**2/2*(F(2,Z)+F(1,Z*Z))
assert gap>0 and gap**3>cube
# Exact head prefactor and the signed replacement threshold.
primes = [p for p in range(7,35802,4) if all(p%d for d in range(2,isqrt(p)+1))]
assert len(primes) == 1913 and prod(F(p,p-1) for p in primes) < F(5,2)
assert F(270760259111,10**12)+F(19,1000) < F(3,10)
assert F(5,2)/(1-F(3,10)) == F(25,7)
weights = F(47,16)*F(40,27)*F(6,5)*F(18,17)*F(25,7)
assert weights == F(2350,119) < 20
lam=F(320000,31734567)
assert lam == F(8,225)/F(3526063,10**6)
prefactor_sq = (F(25,7)*2/lam)**2 * 20 * F(2,3)
assert prefactor_sq == (F(50,7)/lam)**2 * F(40,3)
assert prefactor_sq*F(553,10**11)**2 < F(144,10**7)**2
scale = 10**18
A = F(203071536744564821325955,10**24)
raw = 203071536740874548
transfer = isqrt(16*raw*scale//4503**2)+2
low, old_center, old_P = 120151666273683, 42622967564304, 203634608596585385
assert transfer == 400297218182577
assert low + old_center + transfer == 563071852020564
assert 224201585006408 + old_P + 2 == 203858810181591795
target = F(old_P-1,scale)
tol = floor((target-A-F(low+transfer,scale))*scale/2)
assert tol == 21311483782151 and tol-144*10**11 == 6911483782151
assert A+F(low+transfer+2*tol,scale) <= target
assert A+F(low+transfer+2*(tol+1),scale) > target
print(f"pair kernel < {F(553,10**11)}, affine degree >=2 < {F(144,10**7)}")
print(f"safe center tolerance {tol}; remaining affine-one+clip tolerance {tol-144*10**11} (1e-18 ticks)")
print("PASS: marked adaptive control, affine conductor identity, and safe rational tail")

