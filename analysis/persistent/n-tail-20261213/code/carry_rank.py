# Replay: python3 -I -B -S code/carry_rank.py
from math import prod,gcd,factorial,comb
from random import Random
from collections import Counter
b = 25
stats = Counter()

def det(A):
    # Fraction-free Gaussian elimination with optional pivoting.
    n=len(A)
    A=[list(w) for w in A]
    c=v=1
    for j in range(n-1):
        i=next((i for i in range(j,n) if A[i][j]),None)
        if i is None: return 0
        if i!=j:
            A[j],A[i]=A[i],A[j]
            v=-v
        p=A[j][j]
        for i in range(j+1,n):
            for k in range(j+1,n):
                a,e=divmod(A[i][k]*p-A[i][j]*A[j][k],c)
                assert not e
                A[i][k]=a
        c=p
    return v*A[-1][-1]

def length(n):
    lo,hi=0,n.bit_length()
    while hi-lo>1:
        m=(lo+hi)//2
        if b**m<=n: lo=m
        else: hi=m
    return hi

def digits(n):
    R=[]
    while n:
        n,c=divmod(n,b)
        R.append(c)
    return R

def deriv(n):
    # Compute b P'(b) exactly by splitting into blocks of 8 and using a binary tree.
    def go(n,m):
        if not n: return 0
        if m<=8:
            return sum(i*x*b**i for i,x in enumerate(digits(n)))
        k=m//2
        B=b**k
        q,r=divmod(n,B)
        return B*(k*q+go(q,m-k))+go(r,k)
    y=go(n,length(n))
    assert y%b==0
    return y//b

def conv(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]+=x*y
    return z

def check(D,t,I,J,large):
    A=9**D-1
    B=b**D-1
    G=gcd(A,B)
    R = {i:A**(t-i)*B**i for i in set(I)|{i+j for i in I for j in J}}
    W = {i:deriv(v) for i,v in R.items()}
    M = [[R[i]] for i in I]
    for j in J:
        u,v=A**j,B**j
        x,y=deriv(u),deriv(v)
        for a,i in enumerate(I):
            l=x*R[i+j]+u*W[i+j]-y*R[i]-v*W[i]
            assert l%G**j==0
            M[a].append(l)
            if not large:
                F=conv(digits(u),digits(R[i+j]))
                H=conv(digits(v),digits(R[i]))
                k=max(len(F),len(H))
                F+= [0]*(k-len(F))
                H+= [0]*(k-len(H))
                old,z=0,[]
                for f,h in zip(F,H):
                    old,e=divmod(old+h-f,b)
                    assert not e and abs(old)<=24*(D*j+1)
                    z.append(old)
                assert old==0 and sum(x*b**j for j,x in enumerate(z))==l
                stats["carry"]+=1
    L=det(M)
    r=len(J)
    h=sum(J)
    assert L%(G**(t+h)*(A//G)**(t-max(I))*(B//G)**min(I))==0
    assert L%(G**(max(J)+max(I)-min(I))*A**(h-max(J)+t-max(I))*B**min(I))==0
    v=prod(R[i] for i in I)*B**h
    assert abs(L)*b**r<=v*factorial(r+1)*9**r
    if large:
        assert abs(L)*(20*b)**r*comb(lenpool,r)>=v
        assert abs(L)>A**(t+h-min(I))*B**min(I)
    stats["nonzero"]+=int(bool(L))
    stats["det"]+=1

# Sorted phases of the rotation, using integers for the order and the main jump.
# d is the nearest integer to q log_b(B/A), as checked by raising to q.
for D,q in ((1,753),(9,718),(15,573)):
    A=9**D-1
    B=b**D-1
    w=B**q
    z=A**q
    d=length(w//z)-1
    if w*w>z*z*b**(2*d+1): d+=1
    assert gcd(d,q)==1
    # The q-th power of the ratio is below (1+3/q)^q < exp(3) < 25.
    p=z*b**d
    assert max(w,p)*q<min(w,p)*(q+3)
    assert (q+3)**q < 25*q**q
    t=2*q
    N=A**t
    n=length(N)
    u=b**(n-1)
    # Compare phases via disjoint leading-mantissa intervals of width 1e-12.
    data=[]
    for i in range(2*q):
        while N>=u*b: u*=b
        assert u<=N<u*b
        data.append((N*10**12//u,i))
        if i<2*q-1:
            assert N%A==0
            N=N//A*B
    assert len(set(a for a,_ in data))==len(data)
    order=[j for a,j in sorted(data[:q])]
    cnt=Counter()
    lower=0
    for j in range(q):
        k=min(range(q),key=lambda i:data[order[i]+j])
        cnt[k]+=1
        l=data[order[k-1]+j][0]
        r=data[order[k]+j][0]
        # l at least b*0.98, r at most 1.02. Ordered correctly without real log.
        assert l>245*10**11 and r<102*10**10
        lower+=1
    assert max(cnt.values())<=6
    print("D,q,p,maximum overlap",D,q,d,max(cnt.values()))
    lenpool=q
    J=list(range(1,1+(6 if D==1 else q//400)))
    ids=[min(range(q),key=lambda i:data[i+j]) for j in [0]+J]
    assert len(set(ids))==len(ids)
    check(D,t,ids,J,True)

random=Random(578)
for D in (1,3,5,9,15):
    for t in range(4,21):
        for r in range(1,min(t//2,5)+1):
            I=random.sample(range(t-r+1),r+1)
            check(D,t,I,list(range(1,r+1)),False)
print(sorted(stats.items()))
