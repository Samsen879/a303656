# Replay here: python3 -I -B -S code/lowexception_collision.py
# Which powers of two are automatically covered for an arbitrary common index?
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product
from math import prod
T=(0,1,2,3,4,8,12,16,24,32,48,64,80,96,128)
Y=(0,4,8,16,32,48,64)
def data():
    W={}
    for line in Path("code/receipts/lowexception_support.txt").read_text().splitlines():
        word,*rest=line.split()
        if word=="powers":assert tuple(map(int,rest))==T
        if word not in ("unit","general"):continue
        h,l,*b=map(int,rest)
        assert b==sorted(b) and len(b)==len(T) and 18<=b[0] and b[-1]<=255
        assert (h,l,word) not in W
        W[h,l,word]=b
    return W
def full(l,b,u,g,z):
    # u and g are separate quotas. g=0 at l=1; u incorporates the extra unit there.
    n=1<<(254-b)
    if l==1:return u>=n
    if g>=n or (8*u)**3>=((21*(n-g))**3<<(b+1)):return True
    if z is None:return False
    d=(n<<z)-u
    return d<=0 or ((21*g)**3<<b)>=(8*d)**3
def caps(h,l,W,word):
    return [max([1<<t for t,d in zip(T,W[h,l,word]) if d<=b]+[0]) for b in range(18,255)]
def prices():
    print("columns",*Y,"all")
    W=data()
    for h in (12,14,16,18,20,22,24):
        rows=[]
        for l in range(1,10):
            u=caps(h,l,W,"unit");g=caps(h,l,W,"general")
            if l==1:
                assert u==g
                u=[x+1 for x in u];g=[0]*len(g)
            thresholds=[]
            for z in [*Y,None]:
                y=[full(l,b,a,c,z) for b,(a,c) in enumerate(zip(u,g),18)]
                assert y==sorted(y) and y[-1]
                thresholds.append(y.index(True)+18)
            assert thresholds==sorted(thresholds)
            print("cut",h,l,*thresholds);rows.append(thresholds)
        print("worst",h,*map(max,zip(*rows)))
def small():
    n=0
    for values in product([F(0),F(1,4),F(1),F(5,4),F(2)],repeat=4):
        for B in [F(1),F(13,8)]:
            for s in range(1,5):
                c=B/s
                u=[min(F(1),v/c) for v in values]
                H=sum(max(F(0),v-c) for v in values)+c*sum(prod(w) for w in combinations(u,s+1))
                assert max(F(0),sum(values)-B)<=H
                n+=1
    print("check",n)
if __name__=="__main__":
    assert __debug__
    small();prices()
