from collections import Counter
from functools import cache
from math import comb

p = 1009
A = (0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
D, C = (0,1,3,4), (1,540,1008,469)
phi = (1 << p)-1

def rem(a,b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a

def gcd(a,b):
    while b:
        a,b = b,rem(a,b)
    return a

def bits(a):
    while a:
        b = a & -a
        yield b.bit_length()-1
        a ^= b

def rot(a,k):
    k %= p
    return ((a << k)&phi) | (a >> (p-k))

def mul(a,b):
    c = 0
    for k in bits(b):
        c ^= rot(a,k)
    return rem(c,phi)

def power(a,n):
    b = 1
    while n:
        if n&1:
            b = mul(b,a)
        a,n = mul(a,a),n//2
    return b

period = lambda k: sum(1 << (k*i%p) for i in C)
omega = period(1)
assert tuple(pow(2,126*j,p) for j in range(4)) == C
assert pow(2,504,p)==1
assert all(pow(2,504//q,p)!=1 for q in (2,3,7))
assert gcd(omega,phi)==1
assert all(gcd(omega^period(pow(2,d,p)),phi)==1 for d in (18,42,63))

rt = {x*x%p:x for x in range(1,p)}
inv = [0]+[pow(x,-1,p) for x in range(1,p)]
assert 11 not in rt and {303,606} <= rt.keys()

@cache
def raw(t):
    if t in rt:
        k = 2*rt[t]%p
        return (1 << k) ^ (1 << (p-k))
    a = 0
    for x in range(1,p):
        v = t*inv[x]%p
        if x<v:
            a ^= 1 << ((x+v)%p)
    return a

@cache
def pair(t,n):
    return power(mul(raw(303*t%p),raw(606*t%p)),n)

def term(Z,y):
    a = 1
    for z,n in Z.items():
        t = (y+z)%p
        if t:
            a = mul(a,pair(t,n))
    return a

choose = lambda n,k: comb(n,k) if 0<=k<=n else 0
c = lambda j: 17*choose(36,18+j)-18*choose(35,18+j)
B = sum((choose(36,j)-choose(36,j-1))*p**j for j in range(19))
B -= sum((c(j)-c(j+1))*p**(19-j) for j in range(1,19))
m = (choose(18,9)-choose(18,8))**8
assert B%16==8 and m%512==256
eligible = [y for y in range(p) if all((y+d)%p in rt for d in D)]
assert len(eligible)==65
tau = 0
for y in eligible:
    tau ^= term(dict.fromkeys(D,18),y)

non = [int(t!=0 and t not in rt) for t in range(p)]*2
mins = {True:200,False:200}
delta, cases = 0,[]
for beta in range(1,p):
    Z = Counter((a*beta+d)%p for a in A for d in D)
    assert max(Z.values()) <= 2
    which = beta in rt
    for y in range(p):
        n = Z[-y%p]
        v = 2*sum(k*non[y+z] for z,k in Z.items())+n
        mins[which] = min(mins[which],v)
        if v==31:
            assert which
            u = rt[beta]
            a = term(Z,y)
            delta ^= rot(a,u)^rot(a,-u)
            cases.append((beta,y,n))
assert mins == {True:31,False:34}
assert cases == [(200,1005,1),(406,0,1),(603,1005,1),(809,0,1)]
assert gcd(tau,phi)==gcd(delta,phi)==1

def ev(f):
    a = 0
    for j in range(f.bit_length()-1,-1,-1):
        a = mul(a,omega)^((f>>j)&1)
    return a

P1 = 0x57cdc547be61889491ce30b379afd8e3
P2 = 0x77a446d0a09a2ee1573883e0aac0dded
T  = 0x12cae8668e9c7b8a159898768fa1e128dffe4d743fb49e63617ebdd6c8ba186
E  = 0xdc01c7b4b3d087da4bdaa40be5f41acdc89cf9b681a0c53c8d9e81824b2295e
Q = 0
for j in bits(P2):
    Q ^= P1 << j
assert P1.bit_length() == P2.bit_length() == 127 and gcd(P1,P2)==1
assert ev(Q)==0 and ev(T)==rem(tau,phi) and ev(E)==rem(delta,phi)
assert all(gcd(ev(f),phi).bit_length()==505 for f in (P1,P2))
for f in (P1,P2):
    print(*(hex(a) for a in (f,rem(T,f),rem(E,f))))

