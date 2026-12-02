from fractions import Fraction as F
from math import gcd

def reduce_rows(rows):
    rows = [r[:] for r in rows]

    def orthogonal():
        U,D,mu = [],[],[]
        for row in rows:
            v,coeff = list(map(F,row)),[]
            for w,h in zip(U,D):
                m = sum(a*b for a,b in zip(row,w))/h
                coeff.append(m)
                v = [a-m*b for a,b in zip(v,w)]
            U.append(v)
            D.append(sum(a*a for a in v))
            mu.append(coeff)
        return D,mu

    k = 1
    D,mu = orthogonal()
    while k < len(rows):
        for j in range(k-1,-1,-1):
            q = round(mu[k][j])
            if q:
                rows[k] = [a-q*b for a,b in zip(rows[k],rows[j])]
                mu[k][j] -= q
                for i in range(j):
                    mu[k][i] -= q*mu[j][i]
        if D[k] >= (F(3,4)-mu[k][k-1]**2)*D[k-1]:
            k += 1
        else:
            rows[k],rows[k-1] = rows[k-1],rows[k]
            D,mu = orthogonal()
            k = max(1,k-1)
    return rows

def bound(C,M,r,B):
    inverse = pow(M,-1,C)
    b = 2*r*inverse%C
    c = (r*r+1)*inverse**2%C
    # Coefficients of C², C²u, Cf, Cuf, f², scaled at B.
    rows = [
        [C*C,0,0,0,0],
        [0,C*C*B,0,0,0],
        [C*c,C*b*B,C*B**2,0,0],
        [0,C*c*B,C*b*B**2,C*B**3,0],
        [c*c,2*b*c*B,(b*b+2*c)*B**2,2*b*B**3,B**4],
    ]
    return max(sum(map(abs,row)) for row in reduce_rows(rows))

assert (11**2+1)%61 == 0
assert gcd(65,(11+61)**2+1) == 5 == 2**2+1
assert gcd(65,(11-9*61)**2+1) == 65 == 4**2+7**2
assert (11-9*61)*7%65 == 4
assert (129**2+1)%157 == 0 and 157 == 6**2+11**2
assert 161%49 == 14 and 7%4 == 3

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832
N = C-2370**2
assert gcd(C,N) == 1
r = pow(2,(N-1)//4,N)
r = min(r,N-r)
assert (r*r+1)%N == 0

for level in (1,2):
    M = N**level
    assert 0 < r < M and (r*r+1)%M == 0
    H = bound(C,M,r,2**326)
    assert H.bit_length() == 1652 and H < C*C
    print("level",level,"height bits",H.bit_length(),
          "no full transfer for |u| <= 2^326")
    r += M*(-((r*r+1)//M)*pow(2*r,-1,M)%M)

print("literal C UNKNOWN")
