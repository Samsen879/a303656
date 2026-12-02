from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

path=Path(__file__).resolve().parent/"receipts/generate22.stdout"
data=path.read_bytes()
digest=sha256(data).hexdigest()
rows=data.splitlines()
assert rows[-1]==b"det=5^210000"
n=22
D=[[int(v)//2**2400 for v in line.split()] for line in rows[:-1]]
assert len(D)==n and all(len(row)==n for row in D)
# Fraction-free forward elimination on the rounded matrix, then rational
# backward substitution. The source checker uses rational Gauss–Jordan.
T=[r[:]+[int(i==j) for j in range(n)] for i,r in enumerate(D)]
previous=1
for k in range(n-1):
    pivot=next(i for i in range(k,n) if T[i][k])
    T[k],T[pivot]=T[pivot],T[k]
    d=T[k][k]
    for i in range(k+1,n):
        lead=T[i][k]
        for j in range(k+1,2*n):
            value,rem=divmod(d*T[i][j]-lead*T[k][j],previous)
            assert rem==0
            T[i][j]=value
        T[i][k]=0
    previous=d
X=[]
for i in range(n-1,-1,-1):
    R=[(F(T[i][n+j])-sum(F(T[i][k])*X[n-1-k][j] for k in range(i+1,n)))/T[i][i]
       for j in range(n)]
    X.append(R)
u=max(sum(map(abs,row)) for row in X)
assert u<F(1,2**500)
assert u/(1-n*u)<1
print("full matrix receipt SHA-256",digest)
print("independent rounded-matrix inverse bound < 2^-500; perturbation <22")
