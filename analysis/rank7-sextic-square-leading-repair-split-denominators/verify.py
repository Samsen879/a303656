from hashlib import sha256
from math import isqrt

def mul(a,b):
    z = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j] += x*y
    return z

def val(a,x):
    z = 0
    for c in reversed(a):
        z = z*x+c
    return z

def quotient(aux,t):
    u,v,w,z = [mul(f,f) for f in aux]
    b = [x+y for x,y in zip(w,z)]
    term = mul([-t,1],b)+[0]
    return [x+y+c for x,y,c in zip(u,v,term)]

def digest(a):
    return sha256(",".join(map(str,a)).encode()).hexdigest()

t = 5**10
G = [3**540-3**113+7986363]+[0]*26+[1]
G[20] = -1
C,r = divmod(val(G,t),441*39929)
assert r == 0 and C.bit_length() == 832

old = [
    [-1611,617,2862,103079215264],
    [103079213121,-1565,786,-1092],
    [2232,-1809,615],
    [-1356,921,2172],
]
J = quotient(old,t)
assert digest(J) == "bb8cbda808165ae9ff6b9e850fba52507243b8d973f50e0e33b242e8e9625119"
s = isqrt(J[-1])
assert s == 103079215264 and s*s < J[-1] < (s+1)**2

M = 6144
h = 3452
m = 1+M*(1<<24)
n = m+363
u,v,K = 2*h*m*n,h*(m*m-n*n),h*(m*m+n*n)
assert u*u+v*v == K*K
assert (u%M,v%M) == (old[0][-1]%M,old[1][-1]%M)

aux = [f[:] for f in old]
aux[0][-1],aux[1][-1] = u,v
aux[1][0] = u+(old[1][0]-u+M//2)%M-M//2
Jstar = quotient(aux,t)
assert Jstar[-1] == K*K
assert all((a-b)%M == 0 for a,b in zip(Jstar,J))
assert all(32*abs(a-u*u*b) < u*u
           for a,b in zip(Jstar,[1,0,0,0,0,0,1]))
assert val(Jstar,t) == sum(val(f,t)**2 for f in aux[:2]) > 0
assert digest(Jstar) == "4d1fadf79a04c3c2ac9f8b868b710caa9c2dc778646a87be547367a0b553ec46"
assert 3*3+4*4 == 25  # Split-denominator control.
print("old leading coefficient lies strictly between",s,"and",s+1,"squared")
print("repaired D16 =",K)
print("repaired quotient SHA-256:",digest(Jstar))
