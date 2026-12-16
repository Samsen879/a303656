# Replay: python3 -I -B -S code/grid_slopes.py
from collections import Counter
from math import comb, gcd, factorial, lcm, prod
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moving_roots import system
from jet_height import kernel

def echelon(A,p):
    R={}
    for a in A:
        w={i:x%p for i,x in enumerate(a) if x%p}
        while w:
            i=min(w)
            if i not in R:
                z=pow(w[i],-1,p);R[i]={k:x*z%p for k,x in w.items()}
                break
            x=w[i]
            for k,y in R[i].items():
                z=(w.get(k,0)-x*y)%p
                if z:w[k]=z
                else:w.pop(k,None)
    return len(R)

def interp(s,H,d,W,rho,p):
    A=[]
    for j in range(s*H):
        n=d+j
        for h in range(n):
            A.append([comb(j,i)*rho**(l//n) if l%n==h else 0
                      for i in range(s) for l in range(W+1)])
    return echelon(A,p)==len(A[0])

def linear(c):
    for s,H,d in product(range(1,5),range(1,6),[3,6,9]):
        W=H*d-1
        if W<0:continue
        for p,rho in [(2,1),(3,1),(3,2),(17,3)]:
            assert interp(s,H,d,W,rho,p)
            c['rank']+=1
            if p==2:c['past']+=not interp(s,H,d,W+1,rho,p)

def trunc(n,s,l,M):
    return sum(factorial(s-1)//factorial(i)*n**(s-1-i)*M**i
               *prod(l-k*n for k in range(i)) for i in range(s))

def check_trunc(c):
    for n,s,l,M in product(range(1,20),range(1,8),range(-7,8),[2,3,6,9,15]):
        assert (trunc(n,s,l+n,M)-(1+M)*trunc(n,s,l,M))%M**s==0
        c['trunc']+=1

def coeff_check(E,K,L,D,u,v,s,c):
    Q=9**(D*u)*25**(D*v)-1
    for f in K:
        a=Counter()
        for z,(i,j) in zip(f,E):
            a[i*v-j*u]+=z*9**(L*i)*25**(L*j)
        assert not any(x*factorial(s-1)**2%Q**s for x in a.values())
        c['coeff']+=1
        c['nonzero']+=bool(sum(a.values()))
        c['sharp']+=any(x%Q**(s+1) for x in a.values())
        if s>1:c['higher']+=int(any(a.values()))

def small(c):
    # Thin oblique supports leave space for nonzero restrictions even at low widths.
    for d,m,u,v in [(2,2,1,1),(2,3,1,2),(2,4,2,1),
                    (3,3,1,1),(3,4,1,1),(4,4,1,1)]:
        for s in range(1,5):
            H=m//s
            if not H:continue
            w=H*d
            E=[(i,j) for i in range(2*d*m+1) for j in range(2*d*m+1) if 0<=i*v-j*u<w]
            if len(E)>145:continue
            B=system(E,1,d,range(d,d+m),[1]*m,[None]*m)
            K=kernel(B)
            coeff_check(E,K,1,d,u,v,s,c)
            c['systems']+=1
            R={(0,0):1}
            for j in range(m):
                k=d+j
                N=Counter()
                for (a,b),z in R.items():
                    N[a+u*k,b+v*k]+=z;N[a,b]-=z*9**(u*j)*25**(v*j)
                R=N
            coeff_check(list(R),[list(R.values())],1,d,u,v,s,c)

def repetition(q,d,c):
    box=range(8*q+1,9*q+1)
    U=[(u,v) for u,v in product(box,repeat=2) if gcd(u,v)==1]
    assert len(U)*4>=q*q
    V=[9**(d*u)*25**(d*v)-1 for u,v in U]
    A=lcm(*V)
    loss=prod(abs(9**(d*r)*25**(d*max(t,0))-25**(d*max(-t,0)))
              for r in range(q) for t in range(1-q,q) if r>0 or t>0)
    assert loss%(prod(V)//A)==0
    assert A>225**(d*q**3)
    c['lcm']+=1

def main():
    c=Counter()
    linear(c);check_trunc(c);small(c)
    for q,d in product(range(2,11),range(1,4)):repetition(q,d,c)
    # Elementary tail bounds at 512, with log(9*512)<9 by exp series.
    assert sum(9**j*factorial(20)//factorial(j) for j in range(21))>9*512*factorial(20)
    assert 25*512+(2*9+9)*36<27*512
    print(c)

if __name__=="__main__":main()
