# Replay: python3 -I -B -S code/moment_module.py
from collections import Counter
from itertools import product
from math import comb,gcd,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moving_roots import rho
from tangent_form import val

def trunc_logs(x,t,m):
    return sum((-1)**(i+1)*pow(i,-1,m)*pow(x-1,i,m) for i in range(1,t))%m

def power(c,l,t,m):
    return [c**h*l**h*pow(factorial(h),-1,m)%m for h in range(t)]

def test_psi(p,t,d,D,c):
    e=val(gcd(9**D-1,25**D-1),p)
    assert t<p and e>=1
    m=p**(t*e)
    A,B=pow(9,-D,m),pow(25,-D,m)
    a,b=trunc_logs(A,t,m),trunc_logs(B,t,m)
    for n,w in product([d,d+1,p,2*p,d+1001],[0,1,5,7,p,11]):
        for U,V in [(a,A),(b,B)]:
            # (x^n-A) times x^w
            left,right=power(U,n+w,t,m),power(U,w,t,m)
            for q in range(t):
                assert sum(n**i*(left[q-i]-V*right[q-i]) for i in range(q+1))%p**(e*(q+1))==0
            c['psi']+=1

def ring_index(p,t,d,D,c,short):
    e=val(gcd(9**D-1,25**D-1),p)
    g=e*t+1
    m=p**g
    N=t
    E=[(i,l,j) for i in range(N) for l in range(N-i) for j in range(t)]
    idx={v:i for i,v in enumerate(E)}
    A=[]
    for n,h,r in product(range(d,d+t+1 if short else d+2*t),
                         [(i,l) for i in range(N) for l in range(N-i)],(0,1)):
        i,l=h
        y=pow(25 if r else 9,-D,m)
        R=[0]*len(E)
        for s in range(N-i-l):
            for j in range(t):
                R[idx[i+s*(1-r),l+s*r,j]]=n**j*(comb(n,s)-y*(s==0))%m
        A.append(R)
    z=g*len(E)-rho(A,p,g)
    assert z==t*(t+1)//2*e,(z,t,p,e)
    c['matrix']+=1
    c['short']+=int(short)
    # Truncated elementary divisors.
    for g0 in sorted(set([e,2*e,e*t])):
        z0=g0*len(E)-rho(A,p,g0)
        assert z0==sum(min(g0,(j+1)*e) for j in range(t))
        c['filtered']+=1

def small_characteristic():
    # At p=t the leading map alone need not have full rank.
    t=2;p=2;d=1;N=3
    E=[(i,l,j) for i in range(N) for l in range(N-i) for j in range(t)]
    A=[]
    for n,h,r in product(range(d,d+2*t),[(i,l) for i in range(N) for l in range(N-i)],(0,1)):
        R=[0]*len(E)
        i,l=h
        for k in range(1,N-i-l):
            for j in range(t):
                R[E.index((i+k*(1-r),l+k*r,j))]=comb(n,j)*comb(n,k)%p
        A.append(R)
    return len(E)-rho(A,p,1)

def main():
    c=Counter()
    for p,D,d in [(7,3,1),(7,21,7),(11,5,12),(19,9,20),(163,81,3)]:
        for t in range(1,min(11,p)):
            test_psi(p,t,d,D,c)
        for t in range(1,5):
            for short in [0,1]:ring_index(p,t,d,D,c,short)
    z=small_characteristic()
    assert z>2
    print(c,'small characteristic',z)
if __name__=='__main__':main()
