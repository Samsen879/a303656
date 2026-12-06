from fractions import Fraction as Q
from math import prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    h,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (h-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

assert dif(5**5)[0] == 1875
assert dif(5)[1] == 4 and dif(2)[1] == 1
assert C>100000 and nu>100 and C-U>100 and K+U<=C
assert 2*(U+W)<K and 1000*K>=999*C
assert 100000*3**100<5**100 and 100000<5**100

# Delta lies between .99999 and 1.00001 times 5**C/G.
assert 99999*4*5**32>100000*138**2*G
assert 100001*4*5**32<100000*139**2*G
# Together with 3**K/G < T < 3**C/G, these give
# g**(9/25) < lambda < g**(37/100).
assert (3**999)**100>10*G*(5**680)**100
assert 5**(137*4000-1184)>3**(200*4000)

x,v,p = Q(142,100),Q(1001,1000),Q(151,100)
assert 1+Q(10000,9999)<x*x and Q(10000,9999)<v*v
assert Q(104,69)<p
assert 2*x*Q(7,20)+Q(4,10000)<1
assert (p+x+v)/Q(7,20)<12
assert 1-24*x/10000>Q(99,100)**2
assert Q(50,51)+Q(192,100)/(Q(51,100)*10000)<Q(99,100)
assert (p+v)/Q(19,10)+Q(1,10)/(2*Q(19,10)**2)<Q(3,2)
assert (1-24*x/10000)/(x+v)>Q(41,100)
assert Q(41,100)-Q(22,69)>Q(51,600)
assert 0<Q(92,139)<Q(46,69)<1
assert (Q(92,139)+Q(139,92))/2<Q(11,10) and Q(11,10)**2<2
print("PASS", dif(5**5)[0], dif(5)[1], "7/20 < |s|/lambda < 51/100")
