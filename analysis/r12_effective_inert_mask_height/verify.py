from math import isqrt

P, t = 7*67, 2211
M, X = P**2, 5**66330
assert [pow(3,t,M), pow(5,t,M)].count(pow(5,t,M)) == 2
assert (pow(3,33,67**2)-pow(5,33,67**2)) % 67**2 == 36*67

offsets = [(3,0), (1,2), (5,66), (9,462), (25,4422), (69,30954)]
labels = [3**(t+i)+5**(t+j) for i,j in offsets]
A, B = labels[:2]
assert max(labels) < X and (B-A) % (2*M) == 0
K = 1+(B-A)//(2*M)
j = (K+isqrt(2*(X-A)//M-K*K))//2
u, v = j+1, K-j-1
n = A+(P*u)**2+(P*v)**2
assert X < n < 2*X
assert n-B == (P*(u-1))**2+(P*(v-1))**2

def vp(n, p):
    k = 0
    while n % p == 0:
        n, k = n//p, k+1
    return k

assert [(vp(n-s,7),vp(n-s,67)) for s in labels] == [
    (2,2),(2,2),(0,0),(1,0),(0,1),(1,1)]
print(n.bit_length())  # 154014

from math import lcm, gcd, log

def factors(n):
    p=2
    while n>1:
        if p*p>n:
            yield n
            break
        if n%p==0:
            yield p
            while n%p==0: n//=p
        p+=1

def order(a,m,phi):
    assert pow(a,phi,m)==1
    t=phi
    for p in factors(phi):
        while t%p==0 and pow(a,t//p,m)==1:t//=p
    return t

mods=[7**2,67**2]
phi=[q-q//p for q,p in zip(mods,(7,67))]
L0=lcm(*(order(3*pow(5,-1,m),m,b) for m,b in zip(mods,phi)))
L5=lcm(*(order(5,m,b) for m,b in zip(mods,phi)))
assert (L0,L5,lcm(*phi))==(2211,30954,30954)
J=[frozenset(),frozenset({0}),frozenset({1}),frozenset({0,1})]
D=[]
for mask in J:
    D.append(lcm(*(order(5,p*p,p*(p-1)) if i in mask else order(5,p,p-1)
                   for i,p in enumerate((7,67)))))
used=set();chosen={}
for i in sorted(range(4),key=lambda i:-D[i]):
    j=D[i]
    while j in used:j+=D[i]
    chosen[i]=j;used.add(j)
assert [chosen[i] for i in range(4)]==[66,462,4422,30954]
for r in (32,33,100,1000,10000):
    U=16*r*log(r)
    assert U>1000 and U/(4*log(2*U))>r
    assert 64*log(3)*r*r*log(r)<71*r*r*log(r)
print("exact period and four row periods checked")
