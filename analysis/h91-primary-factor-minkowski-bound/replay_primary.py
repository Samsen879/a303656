from math import gcd, prod
from hashlib import sha256

qs = (13,17,29,37,41,43,47,53,59,61,67,71,79,83,89,97,101,103,
      107,109,113,127,131,137,151,163,167,173,179,181,193,211,227,
      233,239,251,263,271,281,283,293,307,313,331,347,359,367,379,
      419,431,439,443,463,467,479,487,503,547,563,587,593,643,
      739,751,787,839,991,1051,1187,1423,1447,1451,1459,1543,1747,
      1879,2011,2083,2143,2179,2203,2243,2467,2539,3011,4007,4243,4259,17923)
d = prod(qs)
assert 38**4 < 2**21 and 49063**5 < 221**5*2**39
J = 2391636976997762351982051493356864770696929477678806218415697659803526573953868
assert 5*(J-1)**3 <= 6*(3024*39*86)*(9*d) < 5*J**3
assert 10*(4*J+10) < 13*2**262

def mul(u,v):
    a,b = u
    c,e = v
    return a*c-49284*b*e, a*e+b*c-356*b*e

def add(u,v):
    return u[0]+v[0], u[1]+v[1]

def scale(k,u):
    return k*u[0], k*u[1]

def D(k,t,M=0):
    def sub(u,v):
        z = add(u,scale(-1,v))
        return tuple(x%M for x in z) if M else z
    a,b = (2,0),t
    for bit in bin(k)[2:]:
        c = sub(mul(a,b),t)
        if bit == "1":
            a,b = c,sub(mul(b,b),(2,0))
        else:
            a,b = sub(mul(a,a),(2,0)),c
    return a

X,Y = D(5,(0,1)),D(11,(-356,-1))
A = mul(X,Y)
B = add(add(mul(X,X),mul(Y,Y)),(-4,0))
C = -D(576,(38,0))[0]
a,b = add(add(mul(A,A),mul(B,B)),add((C*C-4,0),scale(-C,mul(A,B))))
M = a*a-356*a*b+49284*b*b
assert M.bit_length() == 12089
assert sha256(M.to_bytes((M.bit_length()+7)//8,"big")).hexdigest() == (
    "e838ce2de9851a3f2dd513449141063d24c9798ce3106e550f810939a9582ee3")
assert gcd(M,D(15*600836544*d,(38,0),M)[0]-1) == 1
print("PASS literal primary-factor bound and pinned Smith cut")

