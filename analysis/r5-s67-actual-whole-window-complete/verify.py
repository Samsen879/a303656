from fractions import Fraction as F
from math import ceil

G = 10**22

def logs(x):
    x = F(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    def atanh_log(x):
        t = (x-1)/(x+1)
        l = 2*sum(t**(2*j+1)/(2*j+1) for j in range(32))
        return l, l+2*t**65/(65*(1-t*t))
    l,u = atanh_log(x/F(2)**k)
    a,b = atanh_log(F(2))
    return (F(-ceil(-G*(l+k*(a if k>=0 else b))),G),
            F(ceil(G*(u+k*(b if k>=0 else a))),G))

def root(x,k):
    n = int(x*G**k)
    if not n:
        return F()
    y = 1 << ((n.bit_length()+k-1)//k)
    while True:
        z = ((k-1)*y+n//y**(k-1))//k
        if z >= y:
            assert y**k <= n < (y+1)**k
            return F(y,G)
        y = z

Z, H, K = 19*2**61, 57500**2, 52200**2
eps, L = F(9,100000), logs(Z)[0]
C, a, b = F(644,2125), F(297,250), F(86,125)
theta = F(502294012804831,768000000000000)
scale = 148619*10**18*(F(5,4)-theta)
assert F(1,420)/L+F(2,Z)<eps
assert 4*logs(3)[1]*logs(5)[1]<3*F(59,25)
assert logs(3)[0]*logs(5)[0]>F(7,4)
v = F(1541,1000)
assert (v**3+F(9,4*57500)*v*v)/F(7,4)<F(21,10)
assert 5*K>2000**3 and F(K,5)>800**3
assert F(293,100)**3>25 and 27*80<13**3 and F(13,9)**2*27<64

def cell(t):
    p = max(Z,(t+(1-eps)*Z)/(1+eps))
    x = max(H,root(t/F(167,500),2))
    y = max(K,root(t/F(49,100),2))
    n = max(H,root((t/F(21,10))**2,3))
    q = 8/root(x*y*n,2)
    return C*q*(a*logs(1/q)[1]+b)/((p-1)*logs(p)[0])

t, T = F(Z,2**19), Z*2**11
integral = t*cell(F(0))
while t < T:
    r = min(t*F(9,8),T)
    integral += (r-t)*cell(t)
    t = r
assert (1+2*eps)*(F(T)/(1+eps)-1)>T
assert 8**12*(F(167,500)*F(49,100))**3*F(21,10)**4<16**12
tail = (1+2*eps)*16*C*F(6,5)*(F(5,6)*a*logs(T)[1]+b+a)/(L*root(T**5,6))

def power(q,s):
    v = a*logs(1/q)[1]+b
    return F(Z,Z-1)*C*q/L*((1+eps)*(v+a)/s+2*eps*v)

cross = power(22/(root(K,2)*root(H,4)*root(Z,2)),F(1,2))
assert ceil(scale*(integral+tail+cross+power(F(13,Z),1)))==38372620

P = 9161964+7613270+6407992+1+4846834+72311185+39745037
R = ceil(F(1011241206,10**9)*P+14334659+1+20543)
U, E = 162183137, 59765
assert U-1-R-E>0 and (U-R-E)**2>4*R*E>(U-1-R-E)**2
payment = 239018328+354472232+3553510+250991+1+U
assert (P,R,payment)==(140086283,156016225,759478199)
assert 224201585006408+payment+2==224202344484609

def floor(x):
    return x.numerator//x.denominator

for m in (2**512,2**512+1,2**512+8):
    h = F(1,2**384)
    for tau in (0,F(1,2)-h,F(1,2),F(1,2)+h,1-h):
        X = m+tau
        N = floor(2*X)-floor(X)
        assert N==m+(tau>=F(1,2)) and abs(X-N)<=F(1,2)
        assert X/N<1+F(1,10**18)
        for q in (3,17,216,379):
            for r in (0,1,q-1):
                count = (floor(2*X)-r)//q-(floor(X)-r)//q
                assert abs(count-F(N,q))<1
