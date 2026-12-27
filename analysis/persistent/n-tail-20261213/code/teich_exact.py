#!/usr/bin/env python3
"""Here: python3 -I -B -S code/teich_exact.py"""
from math import comb,gcd
from itertools import product
from collections import defaultdict
def primitive(x):
    g=gcd(*x)
    return [u//g for u in x] if g>1 else x
def solve(M):
    # Lift against a modular leftmost basis. Only the final exact check is used.
    n=len(M)
    p=65537
    U=[[(x%p) for x in row]+[int(i==j) for i in range(n)] for j,row in enumerate(M)]
    piv=[]
    for k in range(len(M[0])):
        b=len(piv)
        t=next((i for i in range(b,n) if U[i][k]),None)
        if t is None:continue
        U[t],U[b]=U[b],U[t]
        z=pow(U[b][k],-1,p)
        v=U[b]=[x*z%p for x in U[b]]
        for i in range(n):
            if i!=b and U[i][k]:
                z=U[i][k]
                U[i]=[(a-z*y)%p for a,y in zip(U[i],v)]
        piv.append(k)
        if b+1==n:break
    assert len(piv)==n
    H=[[row[j] for j in piv] for row in M]
    r=[0]*(n-1)+[1]
    def cols(B,w):
        return [sum(x<<(w*i) for i,x in enumerate(c)) for c in zip(*B)]
    w=max(sum(map(abs,row)) for row in H).bit_length()+20
    w=8*((w+7)//8)
    hcols=cols(H,w)
    ucols=cols([row[-n:] for row in U],48)
    def prod(c,y,k):
        z=sum(a*b for a,b in zip(c,y))
        z+=masks[k]
        a=z.to_bytes(n*(k//8),"little")
        return [int.from_bytes(a[i:i+k//8],"little")-(1<<(k-1)) for i in range(0,len(a),k//8)]
    masks={k:sum(1<<(k*i+k-1) for i in range(n)) for k in (48,w)}
    def den(x,q):
        v,u=0,1
        b=(q.bit_length()-2)//2
        while x.bit_length()>b:
            a,y=divmod(q,x)
            q,x=x,y
            v,u=u,v-a*u
        return abs(u)
    c=[0]*n
    q=1
    for step in range(1,16385):
        y=[z%p for z in prod(ucols,[x%p for x in r],48)]
        r=[(x-t)//p for x,t in zip(r,prod(hcols,y,w))]
        c=[z+q*t for z,t in zip(c,y)]
        q*=p
        if step>=64 and not step&(step-1):
            D=den(sum((i+11)**3*z for i,z in enumerate(c))%q,q)
            if D.bit_length()>q.bit_length()//2:continue
            v=[]
            for x in c:
                y=(x*D+q//2)%q-q//2
                if abs(y).bit_length()>q.bit_length()//2:
                    D*=den(y%q,q)
                    if D.bit_length()>q.bit_length()//2:break
            if D.bit_length()>q.bit_length()//2:continue
            v=[(x*D+q//2)%q-q//2 for x in c]
            if max(abs(x).bit_length() for x in v)>q.bit_length()//2:continue
            a=[0]*len(M[0])
            for i,x in zip(piv,primitive(v)):a[i]=x
            if all(sum(x*y for x,y in zip(row,a))==0 for row in M[:-1]) and sum(x*y for x,y in zip(M[-1],a)):
                return a
    raise ArithmeticError('lift failed')
def val(x,p):
    assert x
    h=0
    while x%p==0:
        h+=1
        x//=p
    return h
def experiment(d,p):
    S,L,w,r,t=2,3,3,5,18
    # Exponents i+j are 2 and 3.
    I=[(u,s+L-1-u,l,k-l) for k in range(r,r+w+1) for l in range(k+1) for u in range(L) for s in range(S)]
    def col(u,a,k,x):
        return sum((-1)**(k-l)*comb(k,l)*a**(d*l+u)*comb(d*l+u,x) for l in range(k+1))
    X={(u,k):[col(u,9,k,x) for x in range(t)] for u in range(L) for k in range(r+w+1)}
    Y={(v,k):[col(v,25,k,x) for x in range(t)] for v in range(S+L-1) for k in range(r+w+1)}
    M=[[X[u,k][i]*Y[v,l][j] for u,v,k,l in I] for i in range(t) for j in range(t-i)]
    C=[(-1)**(l+k) if u==0 and v==L-1 else 0 for u,v,k,l in I]
    c=solve(M+[C])
    assert all(sum(x*y for x,y in zip(c,row))==0 for row in M)
    F=defaultdict(int)
    for x,(u,v,k,l) in zip(c,I):
        for i,j in product(range(k+1),range(l+1)):
            F[u+i*d,v+j*d]+=x*(-1)**(k+l-i-j)*comb(k,i)*comb(l,j)
    assert F[0,L-1] and gcd(*F.values())==1
    def jet(i,j):return sum(x*9**a*25**b*comb(a,i)*comb(b,j) for (a,b),x in F.items())
    assert all(not jet(i,j) for i in range(t) for j in range(t-i))
    assert any(jet(i,t-i) for i in range(t+1))
    # Check all predicted grouped sums at a lifted quotient root.
    assert pow(9,d,p)==pow(25,d,p)==1
    assert p>5 and d%p
    z=9*pow(25,-1,p)%p
    for i in range(1,t):
        z=(z-(z**d-1)*pow(d*z**(d-1),-1,p**(i+1)))%p**(i+1)
    assert pow(z,d,p**t)==1
    losses=[]
    for e in range(L):
        E=[d*j+s for s in (2,3) for j in range(w+e+1)]
        loss=max(sum(val(a-b,p) for b in E if a!=b) for a in E)
        h=t-r-len(E)+1-loss
        B=defaultdict(int)
        for (u,v),x in F.items():
            B[u+v]+=x*comb(u,e)*pow(z,u,p**t)
        assert all(y%p**h==0 for y in B.values())
        losses.append((loss,h,min(val(y,p) for y in B.values() if y)))
    C0=[F[i,s-i] for s in (2,3) for i in range(3)]
    assert all(x%p**min(a[1] for a in losses)==0 for x in C0)
    print(d,p,len(I),sum(x!=0 for x in c),sum(map(abs,F.values())).bit_length(),
          losses,[val(x,p) if x else None for x in C0],flush=True)
if __name__=="__main__":
    experiment(11,67)
    experiment(15,31)
