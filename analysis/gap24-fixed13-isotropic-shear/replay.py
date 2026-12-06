"""Exact bottom-isotropic shear checks in the fixed-13 comparison."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

r = 13
v = 2**12
X, H = v**128, 2**1024
Z = F(X,3)+F(7,10)
A_SUPPORT = (5,17)
A = prod(A_SUPPORT)


def split_prime(p):
    return p%4 == 1 and all(p%d for d in range(2,isqrt(p)+1))


def box(p):
    j = 0
    while p*p <= v:
        p *= p
        j += 1
    return j


def shear(M,t):
    a,b,c,d = M
    return a+216*t*c,b+216*t*d,c,d


def incidence(M,p):
    a,b,c,d = M
    i = next(i for i in range(p) if (i*i+1)%p == 0)
    return sum((c+s*f*b+i*(s*d-f*a))%p == 0
               for s,f in product((-1,1),repeat=2))


def positive(M,p):
    S = incidence(M,p)
    return F((p-2)*S,p-1)-F(4*(p-2),p*p-1)


def negative(M,p):
    S = incidence(M,p)
    return F(S,p-1)-int(S==2)-F(2,p*(p-1))


def fixed_row_seed(c,d,p):
    if d:
        return 24*pow(d,-1,p)%p,0,c,d
    return 0,-24*pow(c,-1,p)%p,c,d


def vectors(M):
    a,b,c,d = M
    assert (a-d)%2 == (b+c)%2 == 0
    return ((a-d)//2,(b+c)//2),((a+d)//2,(b-c)//2)


def norm(M):
    z,_ = vectors(M)
    return sum(n*n for n in z)


def lifts(z):
    x,y = z
    # Divisibility by 3+2i, then by 3-2i, then by the integer 13.
    return (((3*x+2*y)%r==(3*y-2*x)%r==0),
            ((3*x-2*y)%r==(3*y+2*x)%r==0),
            (x%r==y%r==0))


def uv(ps,j):
    K = 12+2*j
    E = [F(1)]+[F(0)]*(K+1)
    for p in ps:
        for k in range(K+1,0,-1):
            E[k] += F(2,p)*E[k-1]
    return sum((-1)**k*E[k] for k in range(K+1)),E[-1]


ps = [p for p in range(5,v+1) if split_prime(p)]
boxes = [[p for p in ps if box(p)==j] for j in range(max(map(box,ps))+1)]
data = [uv(p,j) for j,p in enumerate(boxes)]
a_v = prod(u for u,_ in data)-sum(
    s*prod(u for j,(u,_) in enumerate(data) if j!=i)
    for i,(_,s) in enumerate(data))
d_support = (*A_SUPPORT,r)
assert v**128==X and H**3==X**2 and box(5)==2
assert all(len(boxes[box(p)]) <= 12+2*box(p) for p in d_support)
assert all(p<=v//4 for p in A_SUPPORT) and prod(d_support)<=v**29
B_word = -a_v*prod(F(p+1,2*p-1)/ (1-F(2,p)) for p in d_support)
assert B_word != 0

# The exact conditional mean over all top rows at a given bottom residue.
counts = {"isotropic":0,"normalizer":0,"generic":0}
for c,d in product(range(r),repeat=2):
    if not (c or d):
        continue
    seed = fixed_row_seed(c,d,r)
    norm_row = (c*c+d*d)%r
    normalizer = int(norm_row in (24%r,-24%r))
    expected = 0 if norm_row==0 else normalizer-F(2,r-1)
    assert sum(negative(shear(seed,t),r) for t in range(r)) == -expected
    counts["isotropic" if norm_row==0 else "normalizer" if normalizer else "generic"]+=1
assert counts == {"isotropic":24,"normalizer":24,"generic":120}

# Full residue l1 bound for sample positive moduli, including zero slopes.
for p in A_SUPPORT:
    for c,d in product(range(p),repeat=2):
        if c or d:
            seed = fixed_row_seed(c,d,p)
            assert sum(abs(positive(shear(seed,t),p)) for t in range(p)) <= 8

assert (X+H)*(X+H+24) < 9*X*X
assert F(H,9*X)>F(H,100*X)
assert F(2,3)-F(2,5)-F(29,128)==F(77,1920)
for phase,seed in ((73,(-12,-12,-4,-6)),(181,(-12,-24,4,6))):
    a,b,c,d = seed
    assert norm(seed)%216==phase and (c*c+d*d)==52
    a2 = 108**2*(c*c+d*d)
    a1 = 108*(c*(a-d)+d*(b+c))
    goal = (Z+F(H,3)).__ceil__()
    first = (isqrt(a1*a1+4*a2*(goal-norm(seed)))-a1)//(2*a2)
    while norm(shear(seed,first)) < goal:
        first += 1
    first += (-first)%A
    matrices = [shear(seed,first+A*j) for j in range(r)]
    states=[]
    hits=[0,0]
    positive_factors=set()
    for M in matrices:
        aa,bb,cc,dd = M
        assert aa*dd-bb*cc==24 and norm(M)%216==phase
        assert Z+F(H,3) <= norm(M) <= Z+F(2*H,3)
        z,w = vectors(M)
        assert sum(x*x for x in w)==norm(M)+24
        iz,iw = lifts(z),lifts(w)
        assert not iz[2] and not iw[2]
        hits[0] += sum(iz[:2])
        hits[1] += sum(iw[:2])
        states.append(incidence(M,r))
        assert states[-1]==sum(iz[:2])+sum(iw[:2])
        positive_factors.add(prod(positive(M,p) for p in A_SUPPORT))
    assert hits==[1,1] and states.count(1)==2 and states.count(0)==11
    assert len(positive_factors)==1 and 0 not in positive_factors
    terms=[B_word*negative(M,r)*next(iter(positive_factors)) for M in matrices]
    assert sum(terms)==0 and any(t>0 for t in terms) and any(t<0 for t in terms)
    print(f"phase={phase}: one full block for a={A}, both norm lifts, "
          "nonzero signed entries sum exactly to zero")

print("All 168 bottom residues, positive residue costs, and literal endpoint margins verified.")

