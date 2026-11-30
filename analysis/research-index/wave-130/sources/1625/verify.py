from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial

def log_bounds(x, n=18):
    y = (x-1)/(x+1)
    s = 2*sum(y**(2*j+1)/(2*j+1) for j in range(n))
    return s, s+2*y**(2*n+1)/((2*n+1)*(1-y*y))

l2, u2 = log_bounds(F(2))
l25, _ = log_bounds(F(25,16))
assert F(1,2) < l2 < u2 < F(25,36)
assert sum(F(1,j) for j in range(1,101))-6*l2-l25 < F(7,12)
v = F(7,12)
assert sum(v**j/factorial(j) for j in range(13)) + (
    v**13/factorial(13)/(1-v/14)) < F(9,5)
assert F(3,5)*(1+F(1,20000))*F(50,49) < F(5,8)
assert 2+734*F(25,36) < 512
w = 3*2**364
assert w > 400 and 3**400 > 401*2**400
assert (3+F(1,2**365))*F(15,16)*512+F(400,2**400) < 1441

z = F(6,5)*2**114
assert z**16 > w**5
D = 217*(F(1441,w)+F(1,2**400))
A = 2*F(11,10)*216*12*z
t, delta = F(7,2**160), F(35,10**11)
assert A*t/3+D/t**2+F(2,2**234)/t < delta
e, eps, rho = F(3107461996,10**18), F(1,10**18), F(243,250)
den = 3220063*10**15
caps = (F(225004953862798,10**18)-e+delta,
        F(226889986320740,10**18)-rho*e+delta,
        F(730590323972772871,den)+eps+delta,
        F(155940044968311763172,216*den)+2*eps+delta)
print(*(-(-x.numerator*10**18//x.denominator) for x in caps))

def orbit(a, d):
    seen, n = {}, 1%d
    while n not in seen:
        seen[n] = len(seen)
        n = n*a%d
    return list(seen)[seen[n]:]

def law(d):
    return Counter((a+b)%d for a in orbit(3,d) for b in orbit(5,d))

def moment(d):
    sq = Counter(x*x%d for x in range(d))
    K = Counter()
    for a,x in sq.items():
        for b,y in sq.items():
            K[(a+b)%d] += x*y
    P = law(d)
    return sum(F(sum(K[(n-s)%d]*c for s,c in P.items()),
                 d*sum(P.values()))**2 for n in range(d))/d

E, layers = {}, defaultdict(F)
for d in range(1,2521):
    if 2520%d:
        continue
    P = law(d)
    E[d] = F(d*sum(n*n for n in P.values()),sum(P.values())**2) - sum(
        v for b,v in E.items() if d%b==0)
    assert E[d] >= 0
    if 120%d:
        a = (d&-d).bit_length()-1
        layers[a] += F((1,0,4,4)[a],d*d)*E[d]
assert sum(layers.values()) == moment(2520)-moment(120) > 0
print([str(layers[a]) for a in range(4)])
