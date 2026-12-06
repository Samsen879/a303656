from fractions import Fraction as F
from math import comb, gcd, isqrt

def reduce_rows(rows):
    A = [r[:] for r in rows]
    O, D, mu = [], [], []
    for row in A:
        v, c = list(map(F, row)), []
        for w, s in zip(O, D):
            a = sum(x*y for x,y in zip(row,w))/s
            c.append(a)
            v = [x-a*y for x,y in zip(v,w)]
        O.append(v)
        D.append(sum(x*x for x in v))
        mu.append(c)
    k = 1
    while k < len(A):
        for j in range(k-1,-1,-1):
            q = round(mu[k][j])
            if q:
                A[k] = [a-q*b for a,b in zip(A[k],A[j])]
                mu[k][j] -= q
                for i in range(j):
                    mu[k][i] -= q*mu[j][i]
        t = mu[k][k-1]
        B = D[k]+t*t*D[k-1]
        if B >= F(3,4)*D[k-1]:
            k += 1
            continue
        A[k],A[k-1] = A[k-1],A[k]
        for j in range(k-1):
            mu[k][j],mu[k-1][j] = mu[k-1][j],mu[k][j]
        u = t*D[k-1]/B
        mu[k][k-1] = u
        D[k],D[k-1] = D[k]*D[k-1]/B,B
        for j in range(k+1,len(A)):
            v = mu[j][k]
            mu[j][k] = mu[j][k-1]-t*v
            mu[j][k-1] = v+u*mu[j][k]
        k = max(1,k-1)
    return A

# For the homogeneous case L bounds T and W bounds U.
# For a sliding interval use L=1.
def height(n,B,W,k,d,L=1):
    rows = [
        [n**max(k-i,0)*comb(i,j)*B**(i-j)*W**j*L**(d-j)
         if j<=i else 0 for j in range(d+1)]
        for i in range(d+1)
    ]
    return max(sum(map(abs,row)) for row in reduce_rows(rows))

def interval(n,k,f,R):
    a, b = f*f+R*R, f*f
    return (k*n+a-1)//a, k*n//b

def batch(n,I):
    a,b = I
    product = 1
    for j in range(a,b+1):
        product = product*j%n
    return gcd(n,product)

pos,neg = 812513,63791
assert 62501 == 250**2+1 and pos == 13*62501 == 748**2+503**2
assert all(62501%d for d in range(2,isqrt(62501)+1))
assert height(pos,62501,16,2,3) >= 62501**2
assert batch(pos,interval(pos,1,125,256)) == 13
assert neg == 7*13*701 and neg%49 != 0
assert batch(neg,interval(neg,2,125,256)) == 7
assert height(neg,7813,16,2,3) == 599625 < 7813**2

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r == 0 and C.bit_length() == 832
f = 5**90
D = f*f
for t,kappa in ((2,1),(3,1),(3,2)):
    B = (D*t*t+1)//kappa
    H = height(C,B,2**176,4,7)
    assert H.bit_length() == 1658 and H < B**4

H = height(C,D,2**144,4,7,L=2**28)
assert H.bit_length() == 1644 and H*2**14 < ((D+1)//2)**4

I1,I2 = (interval(C,k,f,256) for k in (1,2))
assert [b-a+1 for a,b in (I1,I2)] == [3864,7727]
assert I2[0] <= 2*I1[0] <= 2*I1[1] <= I2[1]
assert batch(C,I2) == 1
assert all(isqrt(a-1)==isqrt(b) for a,b in (I1,I2))

print("three new sliding windows and both uniform ranges excluded")
print("positive and odd-inert controls verified; literal C UNKNOWN")
