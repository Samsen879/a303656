from math import comb, gcd, isqrt
from hashlib import sha256
import rank7_theta_trace_corestriction as c

JX = [sum(comb(j,i)*c.J[j]*(-c.t)**(j-i) for j in range(i,7))
      for i in range(7)]
w = c.t**7

def det(A):
    sign, prev = 1, 1
    for k in range(len(A)-1):
        i = next((i for i in range(k,len(A)) if A[i][k]), None)
        if i is None:
            return 0
        if i != k:
            sign = -sign
            A[i], A[k] = A[k], A[i]
        a = A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                v,r = divmod(a*A[i][j]-A[i][k]*A[k][j],prev)
                assert r == 0
                A[i][j] = v
        prev = a
    return sign*A[-1][-1]

def M(a,b):
    return c.G[0]**7*b**27 + a**20*(a-b)**7

def R(a,b):
    # Multiplication by b*J(X-t) in Q[X]/(X^7-a/b).
    B = [[0]*7 for _ in range(7)]
    for i in range(7):
        for j,v in enumerate(JX):
            B[(i+j)%7][i] += v*(a if i+j>=7 else b)
    q,r = divmod(det(B),b)
    assert r == 0
    return q

def saturated(g,z):
    d = gcd(g,z)
    while True:
        t = gcd(g,d*d)
        if t == d:
            return d
        d = t

Delta = abs(M(w,1)*R(w,1))
assert Delta.bit_length()==7975
assert sha256(str(Delta).encode()).hexdigest()==(
    "1bdca9c27978ba462169660353039c02b5e1476e1c280d7c4dd1b14951cdd5e1")
b0 = (29*37)**2

for a,d,residue in ((22,21,7),(374,1,3)):
    step = 128*a*(29*37)**3*21**2*Delta
    L = w*b0-a
    P,Q = M(a,b0),R(a,b0)
    assert L>0 and gcd(a,b0)==1 and a%11==0 and a%121
    assert gcd(L,P*Q)==gcd(L,Delta)==d
    assert saturated(L,Delta)==d and (L//d)%8==residue
    assert L*P*Q%128==16
    assert all(step%m==0 for m in (Delta,128,a,29**3,37**3,21**2))
    assert d==1 or (L%9 and L%49)
    print(a, "shared block", d, "private residue", residue)

u = 5**35*(29*37)
a = 22*u-121
L = w*b0-a
assert gcd(a,b0)==1 and L==(u-11)**2 and a%11==0 and a%121
private = L//saturated(L,Delta)
assert isqrt(private)**2==private
N = L*M(a,b0)*R(a,b0)
assert N>0 and isqrt(N)**2!=N
print("Literal square-L control passes the private test and fails the full norm.")