from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

def root_floor(x,k):
    a,b=0,2**((x.bit_length()+k-1)//k)
    while b-a>1:
        m=(a+b)//2
        if m**k<=x:
            a=m
        else:
            b=m
    return a

def logarithm_edges(x, terms=30):
    v=(x-1)/(x+1)
    lo=2*sum(v**(2*j+1)/(2*j+1) for j in range(terms))
    return lo,lo+2*v**(2*terms+1)/((2*terms+1)*(1-v*v))

Y,Z=10**6,21*2**69
x2,y2=logarithm_edges(F(2))
x21,y21=logarithm_edges(F(21,16))
assert F(693147,10**6)<x2<y2<F(25,36)
assert 50<73*x2+x21<73*y2+y21<51
x10,y10=logarithm_edges(F(5,4))
assert 13<6*(x10+3*x2) and 19*y2+6*y10<15
assert ((2*Z)*(2*Y)).bit_length() <= 2**68
C0=F(693147,10**6)*2**75
C1=F(25,18)*2**75
D0=F(27,50)*C0**2
W=root_floor(Z,2)
p34=root_floor(Z**3,4)
p78=root_floor(Z**7,8)
assert 2*C1/(100*Z)+F(1,Z)+F(W+6,Z)+F(1,W)<F(1,11)
def sharp_const(A, lambd, weights):
    return lambd*F(51,50)*F(22,7)*F(99,70)*sum(a*w for a,w in zip(A,weights))
# Enclose rational powers on a new rational grid by integer inequalities.
def power34(q, grid=10**6):
    return F(root_floor(grid**4*q.numerator**3//q.denominator**3,4)+1,grid)
assert sharp_const((F(28,9),F(16,7)),F(Z,Z-1),
                   [power34(F(5,14)),power34(F(53,98))])<14
assert sharp_const((F(8,3),)*2,F(40000,39999),
                   [power34(F(55,49)),power34(F(81,49))])<31
nonperiodic=101*F(50,9)/C0
outer=F(101,100)*(F(14,50*p34)+F(2,Z))+nonperiodic*(1+150*F(25,36))+1/C0
deep=F(6,Z)+F(101,100)*( (4800+F(62,5)*578+52)/Z+F(31,25*p78)+F(2,Z))
deep+=nonperiodic*(F(W,Z)+F(1,W))
assert outer<F(9866,10**21) and deep<F(1039,10**21)
outer_total=F(11,10)*(outer+F(1,Z))+F(6*2**68)/D0
deep_total=F(11,10)*deep+6/D0
combined_total=F(11,10)*(outer+F(1,Z)+deep)+F(9*2**68)/D0
need_lo=F(4703,10**19)
assert F(27,5)*outer_total<F(5861,10**20)
assert 38*outer_total<F(4124,10**19)
assert 38*deep_total<F(4341,10**20)
assert 38*combined_total<F(456,10**18)<need_lo
# Two-sided theta interval lower bounds for the 11 mod 60 class.
assert F(1,16)-F(3,840*50)>F(1,17)
assert F(1,16)-F(3*24,1000*13)>F(1,18)
assert F(27,5)*F(15,2)*F(17,50)**11 < F(1,50)**2
assert F(3,4)*F(49,50)**2>F(18,25)
physical_lower=F(18,25)/(64*17*52*18*15*Y**2*Z**2)-F(1,2**220)
assert physical_lower>F(3,10**64)

def kernel_num(q):
    sq=Counter(x*x%q for x in range(q))
    out=[0]*q
    for a,m in sq.items():
        for b,n in sq.items():
            out[(a+b)%q]+=m*n
    return out

def labels(X):
    axes=([a**k for k in range(40) if 4*a**k<=X] for a in (3,5))
    return [a+b for a,b in product(*axes)]

P=labels(10**6)
# Compute successive norm projections by independent square-histogram convolution.
r=1512
a0,a11,a121,a13=[kernel_num(q) for q in (r,11,121,13)]
center11=[x-11*a11[u%11] for u,x in enumerate(a121)]
center13=[x-13 for x in a13]
W=[a0[(179-s)%r] for s in P]
energy=0
for u,v in product(range(121),range(13)):
    entry=sum(w*center11[(u-s)%121]*center13[(v-s)%13] for w,s in zip(W,P))
    energy+=entry**2
assert F(energy,121*13*(r*len(P)*121*13)**2)==F(42971,3571131564)
n=kernel_num(432)
L=labels(10**7)
p=[F(sum(n[(a-s)%432] for s in L),432*len(L)) for a in (0,216)]
assert p==[F(263,210),F(89,70)] and (p[0]-p[1])**2/4==F(1,11025)
r=216
k,j59,j71=[kernel_num(q) for q in (r,59,71)]
base=[k[(179-s)%r] for s in P]
z=sum(w*(j59[-s%59]-59)*(j71[-s%71]-71) for w,s in zip(base,P))
assert F(z,r*len(P)*59*71)==F(3,16756)
print('Independent ceilings pass: outer, deep, combined with mixed products')
print('Independent lower bound after endpoint errors exceeds 3e-64')
print('Exact finite native controls: 42971/3571131564, 1/11025, 3/16756')
