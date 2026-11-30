from fractions import Fraction as F
from math import comb, gcd, isqrt

def reduce_rows(rows):
    A = [r[:] for r in rows]
    O,D,mu = [],[],[]
    for row in A:
        v,c = list(map(F,row)),[]
        for w,s in zip(O,D):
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

def height(n,B,W,k,d):
    rows = [
        [n**max(k-i,0)*comb(i,j)*B**(i-j)*W**j if j<=i else 0
         for j in range(d+1)]
        for i in range(d+1)
    ]
    return max(sum(map(abs,row)) for row in reduce_rows(rows))

p = 7817
assert all(p%d for d in range(2,isqrt(p)+1))
assert p == 61**2+64**2 and 61+64 == 125
pos,neg = p*13,7*13*701
assert pos == 311**2+70**2 and neg == 63791 and neg%49 != 0
assert 7813 <= p <= 7813+16
assert height(pos,7813,16,2,3) >= 7813**2
assert gcd(pos,p) == p
assert height(neg,7813,16,2,3) == 599625 < 7813**2

C,rem = divmod(
    3**540+5**270+7986363-3**113-5**200,441*39929
)
assert rem == 0 and C.bit_length() == 832
F90 = 5**90
for B,bits in (((F90**2+1)//2,1659),(F90**2+1,1658)):
    H = height(C,B,2**176,4,7)
    assert H.bit_length() == bits and H < B**4
    print(H.bit_length(), (B**4).bit_length())

print("both literal divisor intervals excluded; C UNKNOWN")
