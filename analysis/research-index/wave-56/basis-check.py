from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

def check(file,n,depth,digest):
    raw=Path(file).read_bytes()
    assert sha256(raw).hexdigest()==digest
    rows=raw.splitlines()
    assert rows[-1]==f"det=5^{depth}".encode()
    H=[list(map(int,r.split())) for r in rows[:-1]]
    assert len(H)==n and all(len(r)==n for r in H)
    T=[r+[int(i==j) for j in range(n)] for i,r in enumerate(H)]
    prev=1
    for k in range(n-1):
        j=next(i for i in range(k,n) if T[i][k])
        T[j],T[k]=T[k],T[j]
        pivot=T[k][k]
        for i in range(k+1,n):
            lead=T[i][k]
            for j in range(k+1,2*n):
                v,e=divmod(pivot*T[i][j]-lead*T[k][j],prev)
                assert not e
                T[i][j]=v
            T[i][k]=0
        prev=pivot
    inv={}
    for i in range(n-1,-1,-1):
        inv[i]=[(F(T[i][n+j])-sum(T[i][k]*inv[k][j] for k in range(i+1,n)))/T[i][i]
                for j in range(n)]
    u=max(sum(map(abs,row)) for row in inv.values())
    assert u<F(1,n+1) and u/(1-n*u)<1
    print("independent inverse",n,depth,digest)

if __name__=="__main__":
    check("receipts/basis16-from-wave55.stdout",16,280000,"c8c9ee474f7afd4d0b6965dc560b79f57d142c0abb075cac1e2eeda2ccce5e78")
    check("receipts/1207-basis19.stdout",19,330000,"2a4f2d2896b7e8fe6a07d688f913be3da2d9a8ca385c9789717431bb6c9896a0")
