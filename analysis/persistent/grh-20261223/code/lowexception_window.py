# Replay here: python3 -I -B -S code/lowexception_window.py
# Assign x = C times the parity-sensitive Haar coefficient directly by the prime window.
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_price import value,T
from lowexception_tail import V,S,ceil
from lowexception_rough import A
R=Path("code/receipts")
MU=(F(0),F(1,10),F(1,8),F(1,6),F(1,5),F(1,4))
DEN=A*V*T
def table(n,z):
    return list(map(int,next(x for x in (R/("lowexception_"+n+".txt")).read_text().splitlines()
                             if x.startswith(z+" ")).split()[1:]))
def make(C,H):
    data=[]
    for b in range(18,255):
        s=[]
        for k in range(255-b):
            j=min(255,b+k+(2 if k else 1))
            if not H[k+1]-H[k] or j<41 or not C[j]:continue
            # 2^k <= w < 2^(mu*j) * m^(1/3) / 2.
            if (T**3<<(3*(k+1))) >= (C[j]**3<<(b+1)):continue
            s.append((j,C[j]*(H[k+1]-H[k])))
        data.append(s)
    return data
def price(data,W,minimum):
    total=old=0
    for b,s in enumerate(data,18):
        val=sum(x for j,x in s if j>=minimum)
        if val>old:
            total+=(val-old)*5*W[b]
            old=val
    return total
def cut(data,W,r):
    l,h=40,256
    while l+1<h:
        j=(l+h)//2
        if price(data,W,j)<<r<=DEN:h=j
        else:l=j
    v=price(data,W,h)
    assert v<<r<=DEN and (h==41 or price(data,W,h-1)<<r>DEN)
    return h,v
def main():
    W=table("tail","mass")
    H=table("rough","harmonic")
    assert len(H)==len(W)==256
    print("parameters",T,A,V,S,*MU)
    rows=[[value(j,x) for j in range(256)] for x in MU]
    blocks=[make(c,H) for c in rows]
    for r in (10,12,14,16,18,20):
        gates=[];total=0
        for d in blocks:
            j,v=cut(d,W,r)
            gates.append(j);total+=v
        C=[max([x[j] for x,h in zip(rows,gates) if h<=j]+[0]) for j in range(256)]
        assert C==sorted(C)
        final=price(make(C,H),W,41)
        assert final<=total
        print("windows",r,*gates,ceil(F(total*S,DEN)),ceil(F(final*S,DEN)))
if __name__=="__main__":
    assert __debug__
    main()
