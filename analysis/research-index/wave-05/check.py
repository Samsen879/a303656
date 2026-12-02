"""Standalone exact arithmetic supporting the wave-05 scope audit."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod
import json

C, U, W = 20186395111860173428050, 696150, 156026934144900
primes = (103,127,131,151)
P = prod(primes)
G = 72*P**2
K, nu = C-U*((P+1)//2), C//2-16
m_real = 7372321460575020681550
cutoff = 7372321460575019494959
m0 = (m_real+2)//2+5
assert (m_real-cutoff,m0,cutoff-m0+1)==(
    1186591,3686160730287510340781,3686160730287509154179)
assert 2*6213024000000000+2 < m0 < nu
moduli = (2,103,131,151)
M = prod(moduli)

def label_gaps(modulus):
    m = G*modulus
    H,a,b = [(pow(3,x,m)+pow(5,y,m))%m
             for x,y in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-a)%m,(a-b)%m
    assert d%G==t%G==0
    return d//G,t//G

def mul(x,y):
    a,b=x
    c,d=y
    return (a*c-b*d)%M,(a*d+b*c)%M

z=(1,0)
for bit in bin(m0)[2:]:
    z=mul(z,z)
    if bit=="1":
        z=mul(z,(2,1))
a,B,Q = z[0],-z[1]%M,pow(5,m0,M)
assert (M,a,B,Q)==(4074886,3109986,885957,1021705)
assert gcd(B*Q,M)==1
inverse_words = []
for r in (2,12,14,22,46,104):
    choices = [[0]]
    for p in moduli[1:]:
        d,t = label_gaps(p)
        q = (r*pow(5,nu,p))%p
        choices.append([s for s in range(p)
                        if ((t-1-s*s)**2-4*d*(1+s*s)+4*q*q)%p==0])
    direction = {
        sum(x*(M//p)*pow(M//p,-1,p) for x,p in zip(xs,moduli))%M
        for xs in product(*choices)
    }
    inverse_words.append({(a+B*t)*pow(Q,-1,M)%M for s in direction for t in (s,Q-s)})
word_counts = [len(s) for s in inverse_words]
assert word_counts==[64,16,16,32,16,64] and len(set.union(*inverse_words))==208
assert 0 not in set.union(*inverse_words)

# Periods and simple-root counts checked by the separate fixed-head Pell replay.
panel=((3019,151,2),(4799,5,1),(12211,71,1),(14519,11,2),(15971,121,2),
       (19207,291,2),(21143,881,2),(40151,239,2),(54011,491,2),(326983,5839,2))
for i,(p,t,b) in enumerate(panel):
    assert all(gcd(p*t,q*u)==(11 if (p,q)==(15971,14519) else 1) for q,u,_ in panel[:i])
assert {7,8}.isdisjoint({26%11,77%11})

def veto(all_depths):
    d = {p:F(b,t)*(F(p,p+1) if all_depths else F(p-1,p)) for p,t,b in panel}
    disjoint = d.pop(14519)+d.pop(15971)
    return 1-(1-disjoint)*prod(1-x for x in d.values())

gain=veto(True)-veto(False)
assert F(830,10**11)<gain<F(831,10**11)

# Two-block field gate and its free-tail multiplicity.
p = 11
assert (7*10-8*9)%p==9
assert sum(a*b%p==8 for a,b in product(range(p),repeat=2))==10
assert 10*p**18*p**23==10*p**36*p**5

# Moment signs and cofactor warning from the literal two-point witness.
assert F(1,2)-F(1,2)**2==F(1,4) and -F(1,2)**2==-F(1,4)
u,v=4027385,4046969
assert gcd(u,v)==17 and gcd(u//47381,v//17)==1

for j in range(4):
    for factors in combinations((10,-74,-3),j):
        x=-prod(factors)
        assert x<0 or isqrt(x)**2!=x
assert 25*(4+4+3+894+3)==22700
print(json.dumps({
    "837_842":{"real_ceiling":m_real,"effective_ceiling":cutoff,"deep_start":m0,
               "deep_depth_count":cutoff-m0+1,"inverse_class_counts":word_counts},
    "838":{"panel":panel,"depth_two_density":str(veto(False)),
           "all_depths_density":str(veto(True)),"additional_density":str(gain)},
    "839":{"intersection_count":str(10*p**41),"liftable_parents":str(10*p**36),
           "children_per_parent":p**5,"comparison_block_count":"0"},
    "840":{"covariances":["1/4","-1/4"],"raw_gcd":17,"quotient_gcd":1},
    "844":{"height_coefficient":22700},
},sort_keys=True))
