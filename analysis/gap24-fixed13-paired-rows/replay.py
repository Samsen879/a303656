"""Exact native check of six nonisotropic fixed-13 shear classes."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod

r = 13
v = 2**12
X,H = v**128,2**1024
Z = F(X,3)+F(7,10)
A_SUPPORT = (5,17)
A = prod(A_SUPPORT)
PERIOD = r*A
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


def vectors(M):
    a,b,c,d = M
    assert (a-d)%2 == (b+c)%2 == 0
    return ((a-d)//2,(b+c)//2),((a+d)//2,(b-c)//2)


def norm(M):
    z,_ = vectors(M)
    return sum(n*n for n in z)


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



SLOTS = {
    73: ((1,47),(3,69),(3,85),(3,123),(3,139),(4,70)),
    181: ((1,37),(3,15),(3,31),(3,177),(3,193),(4,16)),
}


def matrix(u,top,d,h,t):
    k = 24//d
    a,b = u
    return (k*top[0]+(h+216*t)*a,k*top[1]+(h+216*t)*b,d*a,d*b)


def shift_into_window(u,top,d,h,phase):
    seed = matrix(u,top,d,h,0)
    a,b,c,e = seed
    u0,u1 = u
    aa = 108**2*(u0*u0+u1*u1)
    bb = 108*(u0*(a-e)+u1*(b+c))
    goal = (Z+F(H,3)).__ceil__()
    t = (isqrt(bb*bb+4*aa*(goal-norm(seed)))-bb)//(2*aa)
    while norm(matrix(u,top,d,h,t)) < goal:
        t += 1
    return t


assert F(2,3)-F(2,5)-F(29,128) == F(77,1920)
assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)

# This primitive direction has norm 10 mod 17. The d=1 and d=4
# fibres then contain S=2 at the positive prime 17; d=3 does not.
u = (1,33697)
top = (1,u[1]-1)
q = sum(i*i for i in u)
assert gcd(*u)==1 and all(i%2808==1 for i in u)
assert top[0]*u[1]-top[1]*u[0]==1 and top[0]%216==1 and top[1]%216==0
assert q%13==2 and q%17==10

for phase,slots in SLOTS.items():
    average_positive = None
    local_at_17 = {}
    totals = []
    for d,h in slots:
        seed = matrix(u,top,d,h,0)
        assert norm(seed)%216==phase
        assert (seed[2]*seed[2]+seed[3]*seed[3])%r != 0
        marginals = []
        for p in A_SUPPORT:
            states = [incidence(matrix(u,top,d,h,t),p) for t in range(p)]
            assert sum(states) == (2 if q%p==0 else 4)
            marginals.append(sum(positive(matrix(u,top,d,h,t),p)
                                 for t in range(p))/p)
            if p==17:
                local_at_17[d] = states.count(2)
        this_average = prod(marginals)
        if average_positive is None:
            average_positive = this_average
        assert this_average == average_positive != 0
        negative_sum = sum(negative(matrix(u,top,d,h,t),r) for t in range(r))
        assert negative_sum == (F(-5,6) if d==1 else F(1,6))

        t0 = shift_into_window(u,top,d,h,phase)
        subtotal = 0
        for t in range(t0,t0+PERIOD):
            M = matrix(u,top,d,h,t)
            a,b,c,e = M
            m = norm(M)
            assert a*e-b*c==24 and gcd(c,e)==d and m%216==phase
            assert Z+F(H,3) <= m <= Z+F(2*H,3)
            assert 4*q*m == (d*q-24//d)**2 + (a*u[0]+b*u[1])**2
            subtotal += B_word*negative(M,r)*prod(positive(M,p) for p in A_SUPPORT)
        assert subtotal == B_word*F(PERIOD,r)*negative_sum*average_positive != 0
        totals.append(subtotal)
    assert local_at_17 == {1:1,3:0,4:1}
    assert sum(totals)==0 and totals[0]==-5*totals[1]
    print(f"phase={phase}: 6 native full periods for a={A}; nonzero sums cancel; "
          "positive S2 counts 1,0,1.")

print("Exact primitive-row determinant, completed square, and both endpoint margins verified.")


for phase,slots in SLOTS.items():
    phase_counts = {}
    for d in (1,2,3,4,6,8,12,24):
        eligible = []
        for h in range(216):
            a,b,c,e = matrix(u,top,d,h,0)
            if (a-e)%2 == (b+c)%2 == 0 and norm((a,b,c,e))%216 == phase:
                eligible.append(h)
        phase_counts[d] = len(eligible)
        assert all(h in eligible for dd,h in slots if dd==d)
    assert phase_counts == {1:4,2:0,3:4,4:4,6:0,8:0,12:4,24:0}
print("Complete mod-216 phase slot counts verified for every divisor of 24.")

