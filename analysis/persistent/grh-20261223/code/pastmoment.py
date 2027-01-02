"""Here: python3 -I -B -S code/pastmoment.py | cmp - code/receipts/pastmoment.txt"""
from fractions import Fraction as F
from math import comb,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loglo,loghi,ehi
from pasttrace import spline
from moments import fk

def constants():
    U0,U1=(2*(12+log(30)+log(4)) for log in (loglo,loghi))
    assert F(67,2)<U0<U1<34
    assert loglo(4)/18-(1+loghi(6))/128-F(1,64)>F(1,32)
    assert F(1,2)+F(4,9)<1
    assert (F(1,6)-F(1,2**20))/(2*F('3.142'))>F(1,64)
    assert ehi(F(3,4))<F(5,2)
    assert F(2,1)*256*4==2048 and 2*2048==4096
    assert 256*6//32==48
    assert F(5,54)*1536>8+F(3,4)+1
    assert F(2*2*3*3,8)<=5
    assert loghi(96000)<F(3,4)*128
    print("moment and higher-power bounds PASS, N(d=2,T=1)=67")

def least(m,n):
    # Real symmetric Gram tests. A pivot of zero gives the smallest
    # degree monic polynomial vanishing on the support.
    A=[[F(m[abs(i-j)]) for j in range(n+1)] for i in range(n)]
    r=0
    while r<n:
        pivot=A[r][r]
        assert pivot>=0
        if not pivot:
            assert all(not A[i][r] for i in range(r,n))
            break
        for i in range(r+1,n):
            if A[i][r]:
                h=A[i][r]/pivot
                for j in range(r,n+1):
                    if A[r][j]: A[i][j]-=h*A[r][j]
        r+=1
    v=[F(0)]*r+[F(1)]
    for j in reversed(range(r)):
        v[j]=-sum((a*b for a,b in zip(v,A[j]) if a and b),F(0))/A[j][j]
    q=[F(0)]*(n-r)+v
    E=[sum((q[j]*m[abs(i-j)] for j in range(n+1) if q[j]),F(0)) for i in range(n+1)]
    assert not any(E[:n]) and E[-1]>=0 and sum(map(abs,q))<=2**n
    if r<n:assert not E[-1]
    return q,r,E[-1]

def divide(f,q):
    f=list(f)
    n=len(q)-1
    B=[F(0)]*(len(f)-n)
    for i in reversed(range(len(B))):
        b=f[n+i]
        B[i]=b
        if b:
            for j,a in enumerate(q):
                if a:f[j+i]-=b*a
            assert not f[n+i]
    return B,(f[:n]+[F(0)]*n)[:n]
def power(q,k):
    if k==0:return divide([F(1)],q)[1]
    a=power(q,k//2)
    w=[F(0)]*(2*len(a)-1+k%2)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(a):
                if y:w[i+j+k%2]+=x*y
    return divide(w,q)[1]

def run(m,n,u,target):
    q,r,E=least(m[:n+1],n)
    B,R=divide([F(0)]*u+[F(1)],q)
    assert R==power(q,u)
    norm=sum(map(abs,B))
    assert norm<=comb(u,n)
    z=sum(a*b for a,b in zip(m,R) if a and b)
    for value in target:
        assert (value-z)**2<=m[0]*E*norm**2
    return r,E,z

def dense(m,n,noise):
    # For a single dominant point and Haar noise 1/D, the Gram
    # matrix is delta*I + (1-delta)*11^t. At M=2N the constant
    # solution q_j=-u/v allows a common-denominator check of B(1)
    # and R(0), without repeated rational gcds on dense remainders.
    D=noise.denominator
    u=D-1
    v=1+n*u
    assert m[0]==1 and all(x==F(u,D) for x in m[1:])
    q=[-F(u,v)]*n+[F(1)]
    assert n*F(u,v)<1 and v-n*u==1
    assert all(not sum(q[j]*m[abs(i-j)] for j in range(n+1)) for i in range(n))
    E=sum(q[j]*m[n-j] for j in range(n+1))
    # B descending coefficients: 1 and c(1+c)^(j-1), 1<=j<=N.
    bv=(u+v)**n  # numerator of B(1) with denominator v^n
    assert bv<=comb(2*n,n)*v**n
    W=v**(n+1)
    R1=W-bv
    R0=u*u*(v+u)**(n-1)
    # Evaluate integral R against the two measures, denominator D*W.
    z=u*R1+R0
    for target in (u*W,D*W):
        err=abs(target-z)
        assert (err<<512)<D*W
        assert err**2*E.denominator<=D**2*E.numerator*bv**2*v**2
    return n,E,F(z,D*W)

def tests():
    count=sing=exact=0
    for a in [F(1),F(2,7),F(-5,13)]:
        A=[F(1),a]
        for j in range(90):A.append(2*a*A[-1]-A[-2])
        for n in [2,3,6,8,12]:
            for w in [F(0),F(1,2**40),F(1,8)]:
                m=[A[j]+int(j%3==0)+w*(j==0) for j in range(len(A))]
                for u in [2*n,3*n+1,5*n]:
                    r,E,z=run(m,n,u,[m[u],m[u]+w])
                    count+=1;sing+=int(r<n);exact+=int(z==m[u])
                    if r<n:assert not E and z==m[u]
    print("real circle models",count,"singular",sing,"exact",exact,"PASS")
    # (3110) dimensions for d=2, T=1, L=9000, with rational
    # moments from a 67-gon plus a very small uniform component.
    assert 256*34<9000 and loghi(5)<F(9000,128*34)
    n=67;delta=F(1,2**2048)
    count=0
    for r0 in (1,67):
        for noise in (F(0),delta):
            m=[F(j%r0==0)*(1-noise)+noise*(j==0) for j in range(n+1)]
            for u in (134,335,670):
                if r0==1 and noise and u>134:continue
                r,E,z=dense(m,n,noise) if r0==1 and noise else run(m,n,u,[1-noise,F(1)])
                assert r==(n if noise else r0)
                assert E<=4**n*F(66,16**500)
                assert abs(F(1)-z)<F(1,2**512)
                count+=1
    print("67-dimensional comparisons",count,"noise 0 or 2^-2048 PASS")

def powers():
    total=changed=0
    for p in fk.primes_upto(500):
        if p<=5: continue
        for t in (3,5,7,9,15,25):
            if t%p==0:continue
            for A in (9,25,9*25,9*25**2):
                h=fk.order(A,p)
                for j in range(1,10):
                    n=p**j-1
                    split=n%(t*h)==0
                    plus=split and n%4==0
                    assert split-plus==int(split and j%2==1 and p%4==3)
                    total+=1;changed+=split-plus
    print("odd and even degree tests",total,"inert odd terms",changed,"PASS")
    checks=0
    for k in (17,41,256,500):
        for x in (0,F(1,2),F(3,2),F(2)):
            v=spline(4,k,F(x))
            assert (64*v)**2*k>=1
            checks+=1
    print("kernel comparisons",checks,"PASS")

if __name__=='__main__':constants();tests();powers()
