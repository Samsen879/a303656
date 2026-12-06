from math import isqrt

t, P, X = 90, 589, 5**906
A,B,C = [3**(t+i)+5**(t+j) for i,j in ((3,0),(1,2),(3,1))]
K = 1+(B-A)//2
f = lambda u: A+u*u+(K-u)**2
j = (K+isqrt(2*(X-A)-K*K))//2
a = (j-52)//P+1
u = next(52+P*k for k in range(a,a+3)
         if all((f(52+P*k)-C) % p**2 for p in (19,31)))
v, n = K-u, f(u)
assert X < n < X+12*P*isqrt(X)
assert n-A == u*u+v*v and n-B == (u-1)**2+(v-1)**2

def vp(n,p):
    assert n > 0
    k = 0
    while n % p == 0:
        n, k = n//p, k+1
    return k

for (E,h), want in zip([(91,1),(108,4),(120,7),(180,10)],
                       [(0,0),(1,0),(0,1),(1,1)]):
    S = 3**(t+3+E)+5**(t+1+9*h)
    assert S < X
    assert tuple(vp(n-S,p) for p in (19,31)) == want
assert all(E % 90 for E in range(91,180))
print(n.bit_length())  # 2104

p=19
q=p*p
forbidden = {((pow(3,t+3+e,q)-pow(3,t+3,q))%q)//p for e in range(18,343,18)}
assert forbidden == set(range(19))
for kk in (a,a+1,a+2):
    assert all((f(52+P*kk)-C)%p==0 for p in (19,31))
first=[i for i,kk in enumerate(range(a,a+3)) if all((f(52+P*kk)-C)%p**2 for p in (19,31))]
print("first viable offset",first[0],"full forbidden digit set size",len(forbidden))
