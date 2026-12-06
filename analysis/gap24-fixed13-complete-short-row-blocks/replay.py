"""Exact checks for the full short primitive-row block comparison."""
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




def beta(p,Q):
    S=2 if Q%p==0 else 4
    return F((p-2)*S,p*(p-1))-F(4*(p-2),p*p-1)


def chi(d,Q):
    if Q%r==0:
        return F(0)
    return (F(2,r-1)-int((d*d*Q)%r in (24%r,-24%r)))/r


def matrix(u,top,d,h,t):
    a,b=u
    k=24//d
    return (k*top[0]+(h+216*t)*a,k*top[1]+(h+216*t)*b,d*a,d*b)


def inside_window(u,top,h):
    seed=matrix(u,top,1,h,0)
    a,b,c,e=seed
    u0,u1=u
    aa=108**2*(u0*u0+u1*u1)
    bb=108*(u0*(a-e)+u1*(b+c))
    goal=(Z+F(H,3)).__ceil__()
    t=(isqrt(bb*bb+4*aa*(goal-norm(seed)))-bb)//(2*aa)
    while norm(matrix(u,top,1,h,t))<goal:
        t+=1
    return t


for d in (1,2,3,4,6,8,12,24):
    values=[chi(d,c*c+e*e) for c,e in product(range(r),repeat=2)]
    assert values.count(0)==25
    assert values.count(F(-5,78))==24 and values.count(F(1,78))==120
    assert sum(values)==0
for p in A_SUPPORT:
    assert sum(abs(beta(p,c*c+e*e)) for c,e in product(range(p),repeat=2))<=8

# The exact positive means remain constant on the 13x13 blocks
# even when a positive prime divides the Mobius divisor.
for k in (1,5,17,85):
    modulus=216*(A//gcd(A,k))
    for d in (1,2,3,4,6,8,12,24):
        block=[(k*(1+modulus*i),k*(7+modulus*j))
               for i,j in product(range(r),repeat=2)]
        weights={prod(beta(p,c*c+e*e) for p in A_SUPPORT) for c,e in block}
        assert len(weights)==1 and next(iter(weights))!=0
        assert sum(chi(d,c*c+e*e) for c,e in block)==0

assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
modulus=216*A
rows=[(1,1+modulus*j) for j in range(r)]
high=[u for u in rows if chi(1,sum(x*x for x in u))==F(-5,78)]
low=[u for u in rows if chi(1,sum(x*x for x in u))==F(1,78)]
assert high and len(low)>=5
chosen=high[:1]+low[:5]
assert len(set(chosen))==6 and all(gcd(*u)==1 for u in chosen)
for phase,h in ((73,47),(181,37)):
    sums=[]
    for u in chosen:
        top=(1,u[1]-1)
        t0=inside_window(u,top,h)
        total=0
        for t in range(t0,t0+PERIOD):
            mtx=matrix(u,top,1,h,t)
            a,b,c,e=mtx
            assert a*e-b*c==24 and norm(mtx)%216==phase
            assert Z+F(H,3)<=norm(mtx)<=Z+F(2*H,3)
            total+=B_word*negative(mtx,r)*prod(positive(mtx,p) for p in A_SUPPORT)
        Q=sum(x*x for x in u)
        assert total==B_word*PERIOD*chi(1,Q)*prod(beta(p,Q) for p in A_SUPPORT)
        assert total!=0
        sums.append(total)
    assert sum(sums)==0
    print(f"phase={phase}: six distinct primitive rows give an exact signed period cancellation")
print("All gcd fibres, shared-prime Mobius blocks, and both literal endpoints checked.")

