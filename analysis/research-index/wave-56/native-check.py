from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from math import prod

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((127*103*131*151+1)//2)
N,a,b=C//2,U//2,(U+W)//2
E=(0,N,(K+U)//2,K//2)
M=4*84**2*2**37962
B=4*M
P=5**a

low=[E[i]+E[j] for i,j in combinations_with_replacement(range(4),2)]
quartic=[K+E[i]+E[j] for i,j in combinations_with_replacement(range(1,4),2)]
cube=[sum(E[i] for i in row) for row in combinations_with_replacement(range(1,4),3)
      if row!=(3,3,3)]
assert len(set(low+quartic))==16 and len(set(low+cube))==19
assert min(t-s for s,t in zip(sorted(quartic),sorted(quartic)[1:]))==a
assert 3**a>2*B
assert 2*K-3*N-2*a>38024
assert B<2**38020
assert N>2*a+4 and b>2*a+4 and 3*a>2*a+4
assert max(next(d for d in range(4) if m%5**(d+1)) for m in range(1,65))==2
L1=B//22
L2=B//440
assert (L1+1)**22>5**a and 22*L1<=B
assert (L2+1)**44>5**(2*a+4) and 10*44*L2<=B
for u in (1,2,3,4):
    assert len({1,2}&{d for d in range(1,5) if d*u%5 in (1,4)})==1
print("22 and 44 boxes; retained 10 multiplier budget; both literal coordinate supports")

# This is the actual giant residue, computed without materializing the native v.
v5=pow(3,K//2,5*P)
kappa=v5+P
assert 0<=v5<P and P<=kappa<2*P
assert kappa%3==0 and 4*kappa>2**18981
assert (v5-kappa)%(5*P)==4*P
assert K//2>2*a+4
assert all(n>0 for n in E[1:])
# z,w each a mod-3 unit, while x,u,v,g=0 modulo 3.
Y,z,w=pow(5,N,3),pow(5,a,3),pow(5,b,3)
q=2*(z*z+w*w)
assert (Y*q)**2%3==1
print("native kappa: exact 5-adic depth a, coefficient exceeds bound, target residue 1 vs R=0 mod 3")

# Evaluate the proposed unbounded full identities with arbitrary g independent of the label v.
def norm(F):
    return sum(a*a for a in F)
for x,u,v,Y,z,w,k in product((-2,0,3),repeat=7):
    h1,h2=u*u+z*z,v*v+w*w
    g=v-k
    s,r=h1+h2,h2-h1
    q,f=2*s-g*g,2*s+g*g
    a0,b0=Y*q+g*r,x*f
    G=((a0,b0),(4*x*g*Y-x*q,a0+4*x*x*g),(4*x*g*Y+x*q,a0-4*x*x*g))
    for i,h in ((1,h1),(2,h2)):
        assert norm(G[i])-norm(G[0])==16*x*x*g*g*(Y*Y+x*x-h)
assert (F(9)+4*F(1,16))**2+F(9,16)**2<181  # strict N(F0) coefficient budget
assert F(181,16*64)<1
print("independent unbounded polar controls and strict real height below H")
