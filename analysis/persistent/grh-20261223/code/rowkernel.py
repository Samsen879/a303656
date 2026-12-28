"""Here: python3 -I -B -S code/rowkernel.py"""
import sys,math
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import edgeweight as ew
from edgeweight import fk,step,bins,top,S
from linegrid import pw
from complement import loghi,loglo,ehi
from charged import exp2,G
# Denominators. Harmonic tails S, Rankin and fee U, endpoints measured in eighths.
U=2**80
N=360
hmax=80*8
def up(x,d=U):return top(x.numerator*d,x.denominator)
def prodceil(x,y,z=U):return top(x*y,z)
def I(p):return F(4,3) if p<=31 else 2
def H(p,a):
    if not a:return F(1)
    return F(I(p)*((p-1)*(a+1)+1),p-1+I(p))
def excess(p,a):
    # Sup over powers j>=0 of g(p^(a+j))/g(p^j); summed for 0<=a'<=a.
    # At 3 this replaces H(3^a)=1+1+4*(a-1)/5 by 1+a.
    return F(a+1) if p==3 else H(p,a)
def weight(p,a):
    if not a:return 1
    return H(p,a)-H(p,a-1)
@lru_cache(None)
def factor32(p,k):
    # upper rational for p^(-k/32), 0<=k<=32.
    a=p**k
    h=(U**32-1)//a
    for _ in range(5):h=math.isqrt(h)
    h+=1
    assert (h-1)**32*a<U**32<=h**32*a
    return h
sigmas=(6,7,8,9,10,11,12,13,14,16,18,20)
@lru_cache(1)
def rankin():
    # Entry i uses primes with log2 p > (i-1)/8.
    ans=[]
    assert 3**6*9**32>10**32
    for t in sigmas:
        w=[U]*90
        for p in fk.primes_upto(2048)[1:]:
            if p**t>=2**64:break
            i=(p**8).bit_length()
            v=U;r=factor32(p,t);a=U
            for j in range(1,9):
                a=prodceil(a,r)
                v=max(v,up(excess(p,j)*a,1))
            w[i]=prodceil(w[i],v)
        for i in range(len(w)-1,0,-1):w[i-1]=prodceil(w[i-1],w[i])
        ans.append(tuple(w))
    return ans
@lru_cache(None)
def pospow(k):
    j,r=divmod(k,256)
    return up(pw(r,256))<<j
@lru_cache(None)
def pen(L):
    assert 0<=L<=767
    # F_i >= cost of the divisors after the greedy cut, for L=H-u.
    w=[]
    for i in range(hmax+2):
        d=U<<(2*(1+L*8//max(i-1,12)))
        if i<90:
            for z,t in zip(rankin(),sigmas):
                d=min(d,prodceil(z[i],pospow((L*8+i)*t)))
        w.append(d)
    for i in range(len(w)-2,-1,-1):w[i]=max(w[i],w[i+1])
    assert min(w)>=U
    return w
def precise(v,p,k):
    # local weights for distinct powers, not the squarefree majorant
    x=weight(p,1)/(p-1)
    y=weight(p,2)/(p*(p-1))
    a,b=x.numerator,x.denominator
    c,d=y.numerator,y.denominator
    r=[top(v[0]*p*c,(p-1)*d)]
    for i in range(1,len(v)):
        j=max(0,i-k)
        r.append(top(v[i]*p*c+r[j]*d,p*d))
    z=[top(v[max(0,i-k)]*a,b)+r[max(0,i-2*k)] for i in range(len(v))]
    for i,x in enumerate(z):v[i]+=x
def merged(v,k,a,m):
    step(k,3*a,F(1,m)+3*a/2,v)
@lru_cache(1)
def tables():
    # E[i][v] upper tail for g/phi with log2 <= i/8 on primes,
    # and total log >= v/8. Q[i] upper bound for the unsifted row product.
    rows=list(bins())
    n=8*N
    v=[S]+[0]*n
    E=[tuple(v)];Q=[U]
    k=0
    q=U
    for i in range(1,145):
        while k<len(rows) and rows[k][0]<=i:
            j,a,p,single=rows[k]
            k+=1
            if single:
                precise(v,p,j)
                q=up((1+I(p)*a)*q,1)
            else:
                merged(v,j,a,p)
                q=up((1+a)/(1-a)*q,1)
        E.append(tuple(v));Q.append(q)
    assert k==len(rows)
    for i in range(145,hmax+1):
        a=ew.mass(i,1,True)
        x=v[:]
        merged(x,i,a,1<<18)
        E.append(tuple(x))
        Q.append(up((1+a)/(1-a)*q,1))
        a=ew.mass(i,1,False)
        merged(v,i,a,1<<18)
        q=up((1+a)/(1-a)*q,1)
    assert all(T[0]>=S and all(a>=b for a,b in zip(T,T[1:])) for T in E)
    return E,Q
@lru_cache(None)
def overflow(u):
    # Unconstrained Euler bound for all w<=2^u (only needed for q>2^80).
    if u<=80:return tables()[0][8*u][0]
    A=tables()[0][hmax][0]
    z=F(1,2**80-1)
    # cumulative sum of 1/(p-1), by (1209) on (2^80,2^u]
    a=loghi(F(u,80))+F(225,100*2**20*80)/loglo(2)
    return up(A*ehi(3*(1+z)**2*a),1)
@lru_cache(100000)
def harmonic(L,u,B):
    # B=0 represents the unbounded top. Output in S units.
    assert 0<=u<=N and (B==0 or 1<=B<=80)
    E=tables()[0]
    if not u:return pen(L)[0]*(S//U)
    h=8*min(u,B or 80)
    F0=pen(L)
    base=E[h][0] if B or u<=80 else overflow(u)
    if L==0:return base
    stop=U if B or u<=80 else F0[h+1]
    w=stop*base
    for i in range(h,0,-1):
        z=F0[i]
        if z>stop:
            w+=(z-stop)*E[i][8*u-i]
            stop=z
    assert w>=S*U
    return top(w,U)
if __name__=='__main__':
    for j in (64,112,224,256,384,512,640,767):
        for b in (36,48,56,64,80):
            if j<=b+9:continue
            H0=j-8-b
            u=max(0,min(H0,exp2(j)//G-31))
            B=b+1 if b<80 else 0
            print(j,b,H0,u,top(tables()[1][8*b]*10**6,U),
                  top(harmonic(H0-u,u,B)*10**6,S))
