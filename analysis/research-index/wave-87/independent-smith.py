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
from itertools import combinations

def histogram(p,d,degree):
    ix=list(indices(d,degree))
    center=tuple(range(1,d+1))
    k=2*p+2
    mod=p**k
    matrix=[]
    for a in ix:
        coords=[c+p*t for c,t in zip(center,a)]
        matrix.append([prod(comb(n,b) for n,b in zip(coords,beta))%mod for beta in ix])
    exact=valuations(matrix,p,k)
    expected=[]
    for alpha in ix:
        if max(alpha)>=p:
            continue
        m=sum(alpha)
        t=sum(j!=0 for j in alpha)
        if degree==2*p-1 and m==1:
            expected.extend((0,p,2*p))
        elif 1<=m<=degree-p+1:
            expected.extend((m-1,*([p+m-1]*(t-1)),p+m))
        else:
            expected.append(m)
    assert exact==Counter(expected) and sum(exact.values())==comb(degree+d,d)
    active1=sum(n for e,n in exact.items() if e<p+1)
    active2=sum(n for e,n in exact.items() if e<2*p)
    if degree==2*p-1:
        assert active1==comb(p+d,d) and active2==comb(2*p-1+d,d)-comb(p+d-1,d-1)
    print("full histogram",p,d,degree,sorted(exact.items()),active1,active2)
    return active1

def check():
    cases=0
    for p in (2,3,5,7):
        for d in ((2,) if p==7 else (1,2,3)):
            prior=None
            for degree in range(13 if p==7 else p,2*p):
                current=histogram(p,d,degree)
                if degree==2*p-1 and prior is not None:
                    assert current-prior==d
                prior=current
                cases+=1
    assert cases==31
    # Verify the minimum from every 2 x 2 minor of the exceptional block.
    for p in (2,3,5,7,11):
        A=p**(p-1)-1
        rows=((p,A,0),(0,p**p,-p**p),(0,0,p**(2*p-1)))
        minors=[rows[i][j]*rows[l][m]-rows[l][j]*rows[i][m] for i,l in combinations(range(3),2) for j,m in combinations(range(3),2)]
        assert all(v%p**p==0 for v in minors) and any(v%p**(p+1)!=0 for v in minors)
    print("31 nonzero-center histograms and exceptional 2x2 minors verified")

if __name__=="__main__":
    check()
