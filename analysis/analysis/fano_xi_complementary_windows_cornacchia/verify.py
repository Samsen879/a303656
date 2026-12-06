from itertools import combinations, product
from math import gcd, isqrt, prod
T,b,c = 3**34884,3**46189,3**11305
A,B = (b*b-c*c)//2,(b*b+c*c)//2
R,h = (B//153)**2+(A//104)**2,185**2
V = isqrt(2*b**4+25)
J = isqrt(V*V-h*R)
lo,hi = (V-J+h-1)//h,(V+J)//h
primes=(353,1093,3557,2956614893)
P=prod(primes)
N1=(185*(T*T+1)+306*T)//(26**2*17)
N2=(185*(T*T+1)-306*T)//(8**2*17)
C1,C2=N1//primes[-1],N2//prod(primes[:-1])
C=C1*C2
assert gcd(C1,C2)==gcd(C,96)==1
def pack(l,h,r):
    f=l+((r-l)%96)
    assert f<=h
    return f,h-((h-r)%96)
windows=[]
for exps in product((0,1),repeat=4):
    u=prod(p for p,e in zip(primes,exps) if e)
    for d in (37,49):
        windows.append(pack((u*C+hi-1)//hi,(u*C)//lo,u*C*pow(d,-1,96)%96))
for (a,b),(c0,d) in combinations(windows,2):
    assert a%96!=c0%96 or max(a,c0)>min(b,d)
nc=sum(1+(b-a)//96 for a,b in windows)
nd=sum(1+(b-a)//96 for a,b in [pack(lo,hi,r) for r in (37,49)])
assert (nd.bit_length(),nc.bit_length())==(146396,74746)
assert nd*3000000 > nc*3**45220

def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def conj(z): return z[0],-z[1]
def norm(z): return z[0]*z[0]+z[1]*z[1]
def div(z,w):
    a,b=mul(z,conj(w));d=norm(w)
    assert a%d==b%d==0
    return a//d,b//d
def crossing(m,root):
    if m==1: return (1,0),0
    p,s=m,root%m
    h,a=0,1
    assert (s*s+1)%m==0
    k=0
    while s*s>m:
        q,t=divmod(p,s);p,s=s,t;h,a=a,h-q*a;k+=1
    assert a*a+s*s==m
    for x,y in ((a,s),(-s,a),(-a,-s),(s,-a)):
        if x%2 and (x+y)%4==1:return (x,y),k
    raise AssertionError
L1=div((13*(T+1),4*(T-1)),(104,-26))
L2=div((13*(T-1),4*(T+1)),(32,8))
K1=(10522,-53347)
K2=mul(mul((8,-17),(2,33)),(34,-49))
Q1,Q2=div(L1,K1),div(L2,K2)
assert norm(Q1)==C1 and norm(Q2)==C2
Z=[]
for q,m in ((Q1,C1),(Q2,C2)):
    x,y=q
    assert gcd(m,y)==1
    beta,k=crossing(m,-x*pow(y,-1,m))
    assert k==15 and norm(div(q,beta))==1
    Z.append(beta)
D=1093
assert D<lo
X=mul(mul((15,-8),L1),conj(L2))
selected_block=(2,33)
# Verify both unsigned exact square norms without using the worker's recovery.
S=div(X,conj(selected_block))
assert norm(S)==289*N1*N2//D
assert norm(mul(selected_block,(185,0)))==h*D
assert (h*D+R//D)%6==4 and (h*D+R//D)%128==54
print("PASS Fanox 32 disjoint progressions; 146396 -> 74746 bits; native dual oriented 15-step control")
