from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt
from hashlib import sha256
import rank7_theta_trace_corestriction as c

def det(A):
    sign, prev = 1, 1
    for k in range(len(A)-1):
        i = next((i for i in range(k,len(A)) if A[i][k]), None)
        if i is None:
            return 0
        if i!=k:
            A[i],A[k] = A[k],A[i]
            sign = -sign
        p = A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                A[i][j],r = divmod(p*A[i][j]-A[i][k]*A[k][j],prev)
                assert r==0
        prev = p
    return sign*A[-1][-1]

def ev(f,x):
    z=0
    for a in reversed(f):
        z=z*x+a
    return z

JX=[sum(comb(j,i)*c.J[j]*(-c.t)**(j-i) for j in range(i,7))
    for i in range(7)]
def norm_j(k):
    A=[[0]*7 for _ in range(7)]
    for i in range(7):
        for j,a in enumerate(JX):
            A[(i+j)%7][i]+=a*(k if i+j>=7 else 1)
    return det(A)

# R has degree six by its product formula over the six roots of J(X-t).
R,B,seq=[Q(0)]*7,[1],[norm_j(k) for k in range(7)]
for j in range(7):
    for i,a in enumerate(B):
        R[i]+=Q(a*seq[0],factorial(j))
    seq=[v-u for u,v in zip(seq,seq[1:])]
    B=c.mul(B,[-j,1])
assert all(a.denominator==1 for a in R)
R=list(map(int,R))
assert R[-1]==c.J[-1]**7 and ev(R,7)==norm_j(7)

w=c.t**7
M=[0]*28
M[0]=c.G[0]**7
M[20:]=[(-1)**(7-i)*comb(7,i) for i in range(8)]
LM=c.mul([w,-1],M)
n,m=len(R)-1,len(LM)-1
D=abs(det([[0]*i+R+[0]*(m-1-i) for i in range(m)] +
          [[0]*i+LM+[0]*(n-1-i) for i in range(n)]))
assert D.bit_length()==70410 and gcd(D,11*29*37)==1
assert sha256(D.to_bytes((D.bit_length()+7)//8,"big")).hexdigest()==(
    "d1b7ed9dd805fda29ca1ea286c63ba398e23072ceb4b8482cea6fb722362f580")
assert c.prime_gcd(R,[i*a for i,a in enumerate(R) if i],11)==0
assert R[0]%11==2
assert all(pow(R[-1],(p-1)//2,p)==1 for p in (29,37))

# Exact Sturm sign lists at the two infinities.
a=list(map(Q,c.J))
b=[i*a[i] for i in range(1,len(a))]
sig=[]
while b:
    sig.append((len(a)-1,1 if a[-1]>0 else -1))
    while len(a)>=len(b):
        q,i=a[-1]/b[-1],len(a)-len(b)
        for j,v in enumerate(b):
            a[i+j]-=q*v
        while a and not a[-1]:
            a.pop()
    a,b=b,[-v for v in a]
sig.append((len(a)-1,1 if a[-1]>0 else -1))
assert sig==[(6,1),(5,1),(4,-1),(3,-1),(2,1),(1,-1),(0,-1)]
for side in (-1,1):
    signs=[side**i*s for i,s in sig]
    assert sum(a!=b for a,b in zip(signs,signs[1:]))==3

assert c.t%7==2 and c.g[0]%7==0 and c.g[1]%7==5
assert [a%7 for a in c.J]==[0,0,0,0,5,3,4]
assert pow((3*3-4*4*5)%7,3,7)==6
assert pow((-c.g[1]*c.J[4])%7,3,7)==6
assert [k for k in range(7) if ev(R,k)%7==0]==[2]

assert [d for d in (1,2,3,5,6,10,15,30)
        if tuple(pow(d,(p-1)//2,p)==1 for p in (11,29,37))
        ==(False,True,True)]==[30]
assert w%16==9 and ev(R,w)%8==4
assert c.trim(R,2)==[0,0,0,0,1,1]
assert all(ev(M,k)%2 for k in (0,1))
rows=[]
for k in (3,7,11,15):
    l,d,r=w-k,ev(M,k),ev(R,k)
    assert l%4==r%4==2 and d%2
    rows.append((r//2%8,l*d*r//4%8))
assert rows==[(7,5),(1,1),(3,5),(5,1)]

assert (w*29*37-11)%7==0 and (w*29*37-11)%49!=0
assert (c.t-1)*ev(c.G,1)*ev(c.J,1-c.t)%7==4
a,b=1166,(29*37)**2
assert gcd(a,b)==1 and a%11==0 and a%121
assert a*pow(b,-1,7)%7==1
def hom(f):
    return sum(v*a**i*b**(len(f)-1-i) for i,v in enumerate(f))
N=hom(LM)*hom(R)
assert hom(R)%7==6 and N%128==16
assert N>0 and isqrt(N)**2!=N
print("Joint isolation, small-support exclusion, and native controls verified.")
