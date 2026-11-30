from fractions import Fraction as Q
from itertools import product
from math import prod, isqrt

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
ls = (2,103,131,151)
M = prod(ls)

tab = {}
for r in (2,12,14,22,46,104):
    vals = [[0]]
    for l in ls[1:]:
        m = G*l
        H,h1,h2 = [(pow(3,c,m)+pow(5,d,m))%m for c,d in
                   ((C,C),(K+U,U),(K,U+W))]
        d,t = (H-h1)%m,(h1-h2)%m
        assert d%G == t%G == 0
        d,t = d//G,t//G
        p = r*pow(5,nu,l)%l
        vals.append([s for s in range(l)
            if ((t-1-s*s)**2-4*d*(1+s*s)+4*p*p)%l==0])
    for xs in product(*vals):
        s = sum(x*(M//l)*pow(M//l,-1,l)
                for x,l in zip(xs,ls))%M
        assert s not in tab
        tab[s] = r

S = sorted(tab)
assert len(S)==104
assert min((S[(i+1)%len(S)]-s)%M for i,s in enumerate(S))==870

# Native-scale inequalities and short error constants.
assert nu>10000 and C>100000 and 1000*K>=999*C and C-U>100
assert K+U<C and 2*U<K and 4*(U+W)<C
assert 3**200<5**137
assert (3**999)**100>10*G*(5**680)**100
assert 5**(137*4000-1184)>3**(200*4000)
assert 99999*4*5**32>100000*138**2*G
assert 100001*4*5**32<100000*139**2*G
assert (Q(151,100)**2/Q(35,100)+Q(302,100)/276)/Q(197,100)<4
assert (Q(51,100)/(16*69**2)+Q(302,100)/276)/Q(197,100)<1
assert Q(35,100)**2*1000/2>4
assert Q(1,4)+Q(1,69)+Q(1,5**24)+Q(4,5**10)<1

rad = Q(58,100)
right = (Q(151,100)**2/3500+Q(302,100)*rad)/Q(197,100)
left = (Q(51,100)*3350+Q(302,100)*rad)/Q(197,100)+Q(103,10000)
assert rad**2>Q(3350,10000)
assert left+right+Q(1,100)+Q(1,16)<870

def floor_surd(num,den,scale):
    return isqrt(num*scale**2//den)

def narrow(j,L):
    a,b = divmod(j%(L*M),L)
    return tab.get(a) if b==0 else None

def wide(j):
    a = Q(j%(16*M),16)
    lo,hi = a-left-Q(1,100),a+Q(1,16)+right
    return [r for s,r in tab.items()
            if -((s-lo)//M)<=(hi-s)//M]

s,L = 65098,125
for sign in (1,-1):
    num = (2*L*s+sign)**2+1
    den = 4*L**2
    j = floor_surd(num,den,L)
    assert j==L*s-(sign==-1)
    assert narrow(j,L)==(104 if sign==1 else None)
    assert wide(floor_surd(num,den,16))==[104]
    print(sign,j-L*s,narrow(j,L),wide(floor_surd(num,den,16)))
assert wide(16*5000)==[] and narrow(5000*L,L) is None
print(M,len(tab),"PASS")
