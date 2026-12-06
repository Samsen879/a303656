from collections import Counter
from itertools import product

def ev(xs,c):
    return sum(x*c**j for j,x in enumerate(xs))

def recarry(xs,c,P):
    d=len(xs)
    B=c**(d-1)
    M=ev(P,c)
    w=(M+B-1)//B
    h=c//2
    L=-h*sum(c**i for i in range(d-1))
    A=L-(w//2)*B
    U=w*B
    xs=list(xs)
    start=ev(xs,c)
    count=0
    while True:
        for i in range(d-1):
            z,r=divmod(xs[i]+h,c)
            xs[i]=r-h
            xs[i+1]+=z
        val=ev(xs,c)
        q=(xs[-1]+w//2)//w
        y=val-A
        assert q==y//U
        assert all(-h<=x<c-h for x in xs[:-1])
        if not q:
            assert 0<=y<U and (val-start)%M==0
            return val,count
        for i,p in enumerate(P[:-1]):
            xs[i]-=q*p
        xs[-1]-=q*c
        new_y=ev(xs,c)-A
        assert new_y==y-q*M and new_y==y%U+q*(U-M)
        dist=lambda y:max(0,-y,y-U+1)
        assert dist(new_y)<dist(y)
        if w>=2:
            assert abs(new_y//U)<=(abs(q)+1)//2
        count+=1
        assert count<=dist(start-A)

total=folds=0
for c,d in product(range(2,6),range(1,6)):
    B=c**(d-1)
    for M in (1,max(1,B-1),B,B+1,2*B,2*B+1,3*B-1):
        P=(M,)+(0,)*(d-2)+(-c,1) if d>=2 else (M-c,1)
        assert ev(P,c)==M
        w=(M+B-1)//B
        assert (w-1)*B<M<=w*B
        for a in range(-16,17):
            for b in (-c-1,0,c+1):
                xs=[a]+[0]*(d-1)
                xs[-1]+=b
                _,steps=recarry(xs,c,P)
                total+=1
                folds+=steps
        h=c//2
        L=-h*sum(c**i for i in range(d-1))
        A=L-(w//2)*B
        C=Counter((x-A)%M for x in range(A,A+w*B))
        k,r=divmod(w*B,M)
        assert C=={x:k+(x<r) for x in range(M)}
for c,d in ((2,3),(3,4),(5,6),(7,6)):
    B=c**(d-1)
    h=c//2
    A=-h*sum(c**i for i in range(d-1))
    P=(1,)+(0,)*(d-2)+(-c,1)
    r,k=recarry([A+2*B-1]+[0]*(d-1),c,P)
    assert r==A+B-1 and k==B
print("PASS exact acceptance width, redundancy, parity, signed trials and folds",total,folds)
