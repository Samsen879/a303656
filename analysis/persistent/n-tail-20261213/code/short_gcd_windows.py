# Replay: python3 -I -B -S code/short_gcd_windows.py
from collections import Counter
from math import comb, gcd, isqrt, prod
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_index import tri, index
from jet_height import kernel
from log_dilation import basis

def g(n):
    return gcd(9**n-1,25**n-1)

def check_jet(L,times,m,N,C):
    E=tri(N)
    R=[]
    for t,s in zip(times,m,strict=True):
        for i,j in tri(s-1):
            row=[(9**a*25**b)**t * comb(a,i)*comb(b,j) for a,b in E]
            assert max(map(abs,row))<=2**N*25**(t*N)
            R.append(row)
    a=[(9**i*25**j)**L for i,j in E]
    M=prod(g(L-t)**s for t,s in zip(times,m))
    r,v=index(R)
    u,w=index(R+[a])
    C['ranks']+=1
    if u>r:
        C['raised']+=1
        assert w%(M*v)==0
    if N==1: return
    for y in kernel(basis(R)):
        assert sum(x*z for x,z in zip(y,a))%M==0
        C['rows']+=1
    if len(times)>=2 and sum(g(L-t)%7==0 for t in times)>=2:
        C['shared7']+=1

def main():
    C=Counter()
    for L in [4,6,9,12,15,21,27,33]:
        for times in [(0,1),(0,3),(0,1,3)]:
            for m in [(1,)*len(times),tuple(range(1,len(times)+1))]:
                for N in [1,2,4]:
                    check_jet(L,times,m,N,C)
    # Each exact logarithm is bounded above by bit_length(g)*ln 2.
    # Use 4 ln 2 < ln 25, never a floating approximation.
    T=3000
    gbit=[0]+[g(n).bit_length() for n in range(1,T+1)]
    for L in range(1,T+1):
        for t in set((1,isqrt(L),min(L,10),max(1,isqrt(L)//10))):
            for step in set((1,3,max(1,t//6))):
                z=gbit[L-t+1:L+1:step]
                k=len(z)
                assert sum(x*x for x in z)<=(4*13*(L+15*k*t))**2
                C['windows']+=1
    for n in list(range(1,10001))+[10**k for k in range(5,30)]:
        M=2*(isqrt(28*n-1)+1)
        assert 12<=M and M*M<=169*n
        assert (n+1)*((M+2).bit_length())+n*M<=4*M*n
        C['constants']+=1
    for k in list(range(8,2000))+[10**j for j in (4,6,8,12,15)]:
        for L in (3*k*k,3*k*k+1,10**22):
            span=L//(3*k)+1
            assert (L+span-1)//span<=3*k
            assert (2*(1-F(1,3*k))-F(k+1,18*k*k))**2>F(32,9)
        C['dyadic_constants']+=1
    for x in [1,2,4,8,16,32,64,128,256,512,1024]:
        b=[F(gbit[i],4*i) for i in range(x,2*x)]
        for j in [1,2,3,4,6,7,8,9,21,30,100]:
            assert sum(t>=F(1,j) for t in b)<=61*j**4
            C['dyadic']+=1
    print(C)

if __name__=='__main__':
    main()
