from math import isqrt

t, M, X = 90, (19*31)**2, 5**106206
rows = [(3,0), (1,2)]
rows += [(3+e, 1+k*5301)
         for k,e in enumerate((1,342,930,53010), 1)]
labels = [3**(t+i)+5**(t+j) for i,j in rows]
A,B = labels[:2]
K = 1+(B-A)//2
j = (K+isqrt(2*(X-A)-K*K))//2
u = j+1+(332734-j-1) % M
v = K-u
n = A+u*u+v*v
assert max(labels) < X < n < 2*X
assert n-B == (u-1)**2+(v-1)**2

def vp(n,p):
    k = 0
    while n % p == 0:
        n, k = n//p, k+1
    return k

assert [(vp(n-s,19),vp(n-s,31)) for s in labels] == [
    (0,0),(0,0),(0,0),(1,0),(0,1),(1,1)]
print(n.bit_length())

from math import lcm
def order(a,m):
    z=1
    for j in range(1,m+1):
        z=z*a%m
        if z==1:return j
    raise ValueError("nonunit")

assert tuple(order(3,p) for p in (31,131,139))==(30,65,138)
assert lcm(65,138)%30==0 and all(a%b for a,b in ((65,30),(138,30),(138,65)))
C=3**(t+3)+5**(t+1)
for p in (19,31):
    q=p**2
    k=K%q
    roots=[i for i in range(p) if (A+i*i+(k-i)**2-C)%p==0]
    assert len(roots)==2
    candidates=[i+p*j for i in roots for j in range(p)
                if (A+(i+p*j)**2+(k-i-p*j)**2-C)%q==p]
    assert len(candidates)==2 and 332734%q in candidates
assert (order(3,19**2),order(3,31**2))==(342,930)
assert order(5,M)==5301
print('private-order and Hensel controls verified')
