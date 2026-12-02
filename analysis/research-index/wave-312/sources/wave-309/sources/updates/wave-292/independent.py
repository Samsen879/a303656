"""Independent rational checks for the 21 parameter tuples and order-majorant minor."""
from fractions import Fraction as F
from functools import cache
from math import isqrt, prod

@cache
def log(x):
    x = F(x)
    if x == 2:
        return log_unit(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / F(2)**k
    if y < 1:
        k -= 1
        y *= 2
    assert 1 <= y < 2
    l, u = log_unit(y)
    l2, u2 = log(F(2))
    return (l+k*(l2 if k >= 0 else u2), u+k*(u2 if k >= 0 else l2))

def log_unit(x):
    t = (x-1)/(x+1)
    p = sum((2*t**j/j for j in range(1, 64, 2)), F())
    return p, p+2*t**65/(65*(1-t*t))

def nth_down(n, k):
    lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return hi if hi**k <= n else lo

def up(x, k):
    scale = 10**22
    n = int(x * scale**k)
    return F((isqrt(n) if k == 2 else nth_down(n, k))+1, scale)

def parameters(s):
    Z = 2**(s-2)
    return Z, isqrt(isqrt(Z))**2, isqrt(isqrt(9*Z//100))**2

def uniform_guards():
    panel = [p for p in range(3, 35802, 4)
             if all(p % d for d in range(2, isqrt(p)+1))]
    P0 = 2*prod(panel)
    low_euler = 2*prod(F(p,p-1) for p in panel)
    assert P0.bit_length()*log(F(2))[1]<37000 and low_euler > F(37,5)
    assert F(251,100)/19 < F(133,1000)
    assert log(F(11,10))[1] < F(1,10)
    assert log(F(3))[1] < F(1099,1000)
    assert sum((F(55,100)**j / prod(range(1,j+1)) for j in range(6)), F())**2 > F(9999,3340)
    assert F(15,37)*F(2**55,2**55-1)*(F(297,250)+F(86,125)/38)*F(10003,10000) < F(1,2)
    assert F(1,420*38)+F(1,2**55)<F(1,10000)
    assert F(10001,10000)+F(51,50)*(F(1,2**27)+F(76,2**36))<F(1001,1000)
    assert [pow(j,16,289) for j in (3,5)] == [171,205]
    assert [pow(j,8,17) for j in (3,5)] == [16,16]
    assert pow(3,2,5)!=1 and pow(3,4,25)!=1
    depth_pairs = []
    min_slack = None
    for s in range(57,78):
        Z,H3,H5 = parameters(s)
        L,U = log(F(Z))
        assert 38 < L <= U < 52 and Z >= max(3**31, 2**50)
        assert min(H3,H5) >= 10**6 and log(F(H3))[0] > 19
        assert 1+37000 < F(1,1000)*H3
        assert H3**2*1000**2 >= 999**2*Z and H5**2*1000**2 >= 299**2*Z
        assert H3**2 <= Z and H5**2 <= F(9,100)*Z
        K=F(167,500)*H3**2+F(49,100)*H5**2
        C=F(693147,10**6)*2**s
        c=F(99,100)*C
        a,b=F(91,100)*c,F(621,1000)*c
        slack=C/2-F(1001,1000)*Z-K-230*log(F(2))[1]
        assert slack>0 and K <= F(3781,10000)*Z
        min_slack=slack if min_slack is None else min(min_slack,slack)
        assert c>2*U+140 and c*c>9*Z and 2**(s-13)>4*60011+400
        eps=K/((Z-1)*L)
        assert eps < F(1,100)
        esc=F(891,500)*(U+1/(2*L))/(1-eps)
        phi=F(50,9)*(F(3,2)*(esc-L)+F(8,5))/c+F(325,108)*Z/c**2+F(775,72)*esc/c**2
        assert 0<phi<F(1,16)
        for base, length in ((3,a),(5,b)):
            assert (c-log(F(4))[1])/log(F(base))[1] > length+4
        assert b/(a-3) <= F(137,200) and (a-3)/b > F(35,24)
        assert (b/(b-1))**6 < F(101,100)
        assert F(1,5)*b/(b-1)<F(9,20) and F(141,1700)*b/(b-1)<F(27,40)
        assert 8*F(101,100)*F(141,1700)<F(27,40)
        depths=[]
        for p in (5,17):
            j=1
            while p**j<=Z:
                j+=1
            assert (p-1)*p**(j-1) > F(4,5)*Z > H3 >= H5
            depths.append(j)
        depth_pairs.append(tuple(depths))
    print("all 21 uniform guards, low panel primes", len(panel),
          "minimum log slack floor", int(min_slack))
    print("first omitted exponents for (5,17):", depth_pairs)
    for X in (F(401,4),F(302,3),F(100),F(201,2)):
        def floor(x):
            return x.numerator//x.denominator
        for shift in (0,1,5,28,95):
            assert 2*X-shift-(X-shift)==X
            assert floor(2*X-shift)-floor(X-shift)==floor(2*X)-floor(X)
    assert 2*F(401,4)//1-F(401,4)//1==100
    print("four exact physical denominator controls")

def minor_lower():
    Z,H3,H5 = parameters(62)
    a,b,c,d = F(167,500),F(49,100),F(3339,10000),F(4891,10000)
    E=F(9999,10000)*Z
    grid=10**60
    n=0
    for j in range(28,108):
        width=F(2**j,64)
        for i in range(1,65):
            q=2**j+i*width
            u=max(H3,up((q+c*H3**2)/a,2))
            v=max(H5,up((q+d*H5**2)/b,2))
            m=max(u,v)
            h=max(m,up((q/F(391,100))**2,3))
            n+=int(grid*width/(E+q)*(1/(u*v)+F(12,5)/up((m*h)**2,3)))
    result=F(n,grid)*F(Z,Z-1)*F(10001,10000)/log(F(Z))[1]
    lower=int(result*10**24)
    assert lower >= 1684889503 > 559602291
    print("coefficient-one majorant lower grid",lower,"matching-budget grid",559602291)

if __name__ == "__main__":
    uniform_guards()
    minor_lower()
