from math import comb
from itertools import product
from collections import Counter

def indices(dim,degree):
    if dim==0:
        yield ()
    else:
        for i in range(degree+1):
            for more in indices(dim-1,degree-i):
                yield (i,*more)

def valuations(matrix,p,k):
    n=len(matrix)
    vals=[]
    level=0
    mod=p**k
    for i in range(n):
        while True:
            pivot=next(((j,t) for j in range(i,n) for t in range(i,n) if matrix[j][t]%p),None)
            if pivot:
                break
            assert level<k-1
            level+=1
            mod//=p
            for j in range(i,n):
                for t in range(i,n):
                    matrix[j][t]//=p
        j,t=pivot
        matrix[i],matrix[j]=matrix[j],matrix[i]
        for row in matrix[i:]:
            row[i],row[t]=row[t],row[i]
        invert=pow(matrix[i][i],-1,mod)
        for j in range(i+1,n):
            multiple=matrix[j][i]*invert%mod
            if multiple:
                for t in range(i,n):
                    matrix[j][t]=(matrix[j][t]-multiple*matrix[i][t])%mod
        vals.append(level)
    return Counter(vals)

from math import prod

def pair_law(p,r,s):
    r,s=sorted((r,s))
    minus=(2*p-1)*r+s
    plus=r+(2*p-1)*s
    f=p*(r+s)
    return [r+s-2,p*r+s,r+p*s,minus,min(plus,f+1),max(plus,f+1)+1]

def exact_pair(p,r,s):
    # The literal six basis columns, followed by three rational Schur steps.
    from fractions import Fraction as Q
    A=p**((p-1)*r)-1
    B=p**((p-1)*s)-1
    di,dj=p**(p*r+s),p**(r+p*s)
    lo,hi,f=p**((2*p-1)*r+s),p**(r+(2*p-1)*s),p**(p*(r+s))
    b=[[Q(v) for v in row] for row in (
      [p**(r+s),A*p**(r+s-1),B*p**(r+s-1),A*di//p,B*dj//p,A*B*p**(r+s-2)],
      [0,di,0,A*di,0,B*di//p],[0,0,dj,0,B*dj,A*dj//p],
      [0,0,0,lo,0,0],[0,0,0,0,hi,0],[0,0,0,0,0,f])]
    original=[[int(v) for v in row] for row in b]
    for row in b:
        row[3]-=p**((p-1)*r)*row[1]
        row[4]-=p**((p-1)*s)*row[2]
    for i,j in ((0,5),(1,2),(2,1)):
        pivot=b[i][j]
        assert pivot
        for k in range(6):
            term=b[i][k]/pivot
            assert term.denominator%p
        for v in range(6):
            term=b[v][j]/pivot
            assert term.denominator%p
            if v!=i:
                b[v]=[x-term*y for x,y in zip(b[v],b[i])]
        for k in range(6):
            if k!=j:
                b[i][k]=0
    assert [b[i][j] for i,j in ((1,2),(2,1))]==[-Q(B*di,A),-Q(A*dj,B)]
    assert [[b[i][j] for j in (0,3,4)] for i in (3,4,5)]==[[0,lo,0],[0,0,hi],[Q(p*p*f,A*B),Q(p*f,B),Q(p*f,A)]]
    expected=pair_law(p,r,s)
    depth=max(expected)+2
    actual=valuations([[v%(p**depth) for v in row] for row in original],p,depth)
    assert actual==Counter(expected)

def grid(p,radii):
    d=len(radii)
    ix=list(indices(d,2*p))
    k=2*p*max(radii)+3
    mod=p**k
    # Different nonzero center from both original replays.
    a=tuple(2*i+3 for i in range(d))
    M=[]
    for alpha in ix:
        x=[c+p**r*n for c,r,n in zip(a,radii,alpha)]
        M.append([prod(comb(v,b) for v,b in zip(x,beta))%mod for beta in ix])
    actual=valuations(M,p,k)
    want=[]
    for alpha in ix:
        if max(alpha)>=p:
            continue
        m,w=sum(alpha),sum(e*r for e,r in zip(alpha,radii))
        T=sorted(r for e,r in zip(alpha,radii) if e)
        if m==1:
            r,=T
            want.extend((r-1,p*r,(2*p-1)*r+1))
        elif m==2 and len(T)==1:
            r,=T
            want.extend((2*r-2,(p+1)*r,2*p*r+2))
        elif m==2:
            want.extend(pair_law(p,*T))
        elif 3<=m<=p+1:
            v=[w+(p-1)*r for r in T]
            want.extend((w-1,*v[:-1],v[-1]+1))
        else:
            want.append(w)
    assert actual==Counter(want)
    print("literal grid",p,radii,len(ix),sorted(actual.items()))

if __name__=="__main__":
    for p,r,s in product((3,5,7),range(1,5),range(1,5)):
        exact_pair(p,r,s)
    assert sorted(pair_law(3,1,3))==[2,6,8,10,13,17]
    print("48 rational pair pivots; p=3 r=1 s=3",sorted(pair_law(3,1,3)))
    for p,ds in ((3,(1,2,3)),(5,(1,2,3)),(7,(1,2))):
        for d in ds:
            grid(p,(1,)*d)
    for p,r in ((3,(1,1)),(3,(1,2)),(3,(1,3)),(3,(3,1,2)),(3,(2,2,3)),(5,(1,2)),(5,(2,1,4)),(7,(1,3))):
        grid(p,r)
