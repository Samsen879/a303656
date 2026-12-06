from collections import Counter
from fractions import Fraction as F
from itertools import product

g = F(3034132321, 10**18)
B = 217*(F(11,10)*216)**2
D = 2**26
assert g**3/(27*B)*D**4*F(7*26,10) < F(1,8)

def profile(p):
    a = {pow(3,j,p) for j in range(p-1)}
    b = {pow(5,j,p) for j in range(p-1)}
    h = Counter((x+y)%p for x,y in product(a,b))
    nu = Counter((x*x+y*y)%p for x,y in product(range(p),repeat=2))
    return [sum(F(v*nu[(t-s)%p],p*len(a)*len(b))
                for s,v in h.items()) for t in range(p)]

def energy(h):
    return sum((x-1)**2 for x in h)/len(h)

h7,h11,h17 = map(profile,(7,11,17))
assert energy(h7)==F(1,10584) and energy(h11)==F(18,15125)
assert energy(h17)==F(1,17**2*16**3)
f = lambda n: h7[n%7]+h11[n%11]-1
haar = 1+energy(h7)+energy(h11)
W = range(129,257)
assert sum(f(n)**2 for n in W)/128-haar == F(215009803,307359360000)

r2 = Counter(a*a+b*b for a,b in product(range(-16,17),repeat=2))
labels = [3**c+5**d for c,d in product(range(6),range(4))
          if 3**c+5**d<=256]
raw = [sum(r2[n-s] for s in labels) for n in W]
assert len(labels)==22 and sum(x*x for x in raw)==522741
assert sum(x*f(n) for n,x in zip(W,raw))/128 == F(542200199,8870400)
