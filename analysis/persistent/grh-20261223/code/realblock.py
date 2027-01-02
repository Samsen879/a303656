"""Here: python3 -I -B -S code/realblock.py | cmp - code/receipts/realblock.txt"""
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbitmatch import ram, orbits, phi, div, fk
from complement import loglo, loghi

def constants():
    for j in [128,129,256,4096,1000000]:
        k=128*j
        assert 14*loghi(2)+loghi(k*j)<j and loghi(3*k)<j
        assert 12+loghi(4+16*k)<F(3*j,2)
        assert loghi(900)<j and loghi(30)+j<2*j*loglo(2)
        assert 2*loghi(16*k)<j
        assert 12*loghi(2)+F(15*j,2)+6*j-F(3*k-j-1,8)<-34*j
        assert (4*loghi(2)+F(15*j,2)+6*j+2*loghi(16*k)
                -(k-4*j)*loglo(2))<-60*j
        assert 14*loghi(2)+8*j<9*j and 32*loghi(2)<23 and 48*loglo(2)>32
    hits=powers=0
    for p in fk.primes_upto(200000):
        if p<=5 or p%4!=3:continue
        m=p//2
        amp=1
        for l,u in fk.factorize(m).items():
            L=l**u
            z=l
            while 6*z<5*p:z*=l
            if 6*z>=7*p:continue
            powers+=1
            if (z-1)%(m//L):continue
            assert z!=p and abs(z-p)>=m//L and max(z,p)<4*m
            assert 1+4*L<=L**3
            amp*=(1+4*L)**2
            hits+=1
        assert amp<=m**6
    print("analytic margins",5,"local powers",powers,"kept",hits,"PASS")

def cubature():
    ncase=nq=nu=nb=0
    for p in fk.primes_upto(149):
        if p<=5 or p%4!=3:continue
        M=p//2
        O=orbits(M)
        expected=sum(t*t*prod(F(l*l-1,l*l) for l in fk.factorize(t))/phi(t)
                     for t in div(M))
        assert len(O)==expected
        # Sum over all (i,j) of the Fourier orbit expansion of each
        # label, using two independent primitive order sums.
        H=[(a,b) for a in div(M) for b in div(M)]
        cols=[[ram(a,i%a)*ram(b,j%b) for i,j,*_ in O] for a,b in H]
        for x,y in [(M//a,M//b) for a,b in H]:
            T=[ram(t,(h*x+k*y)%t) for _,_,t,h,k in O]
            for (a,b),c in zip(H,cols):
                assert c[0]==phi(a)*phi(b)
                assert sum(d*z for d,z in zip(c,T))==M*M*(x*a==M and y*b==M)
                ncase+=1
        for r in fk.primes_upto(12800):
            if r<=5 or r%4!=3 or (r-1)%M:continue
            h,g=fk.periods(r)
            for v,d in ((9,h),(25,g)):
                e=M//gcd(M,r//2//d)
                assert e==fk.order(pow(v,r//2//M,r),r)
                if r==p:assert e==d
                nq+=1
        for l in fk.factorize(30*M):
            z=l
            while 6*z<5*p:z*=l
            if 6*z<7*p:
                assert z!=p and 6*z*l>7*p
                nb+=1
        for z in range(5*p//6,7*p//6+1):
            if z%M==1:assert z==p
            nu+=1
    print("orbit/label inversions",ncase,"projected orders",nq,
          "residue isolation",nu,"bad-power guard",nb,"PASS")

def transpose(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in transpose(B)] for r in A]
def add(*terms):return [[sum(c*A[i][j] for c,A in terms)
                         for j in range(len(terms[0][1]))] for i in range(len(terms[0][1]))]
def neg(A):
    # Inertia by exact Schur complements, with the zero-diagonal case.
    n=0
    while A:
        i=next((i for i,r in enumerate(A) if r[i]),None)
        if i is None:
            ij=next(((i,j) for i,r in enumerate(A) for j,x in enumerate(r) if x),None)
            if ij is None:break
            i,j=ij
            A[i]=[x+y for x,y in zip(A[i],A[j])]
            for r in A:r[i]+=r[j]
        d=A[i][i]
        n+=int(d<0)
        A=[[x-F(A[k][i]*A[i][j],d) for j,x in enumerate(r) if j!=i]
            for k,r in enumerate(A) if k!=i]
    return n

def scaledneg(A):
    # All entries are dyadic. Each step multiplies the Schur
    # complement by a positive scalar, and removes common content.
    den=max(x.denominator for r in A for x in r)
    assert den & (den-1)==0
    A=[[x.numerator*(den//x.denominator) for x in r] for r in A]
    count=0
    while A:
        if not A[0][0]:
            return count+neg(A)
        d=A[0][0]
        count+=int(d<0)
        a=A[0][1:]
        s=1 if d>0 else -1
        Z=[[(x*d-b*r[0])*s for x,b in zip(r[1:],a)] for r in A[1:]]
        c=gcd(*(gcd(*r) for r in Z))
        if not c:return count
        A=[[x//c for x in r] for r in Z]
    return count

def blocks():
    n=64
    I=[[int(i==j) for j in range(n)] for i in range(n)]
    # The noncommuting real Toeplitz parts have joint rank at most
    # three (period 3). The rounding of one entry may break Toeplitz.
    a=[1]*n
    def dy(x):return [[i*j for j in x] for i in x]
    C=dy(a)
    D=[[3*int((i-j)%3==0)-1 for j in range(n)] for i in range(n)]
    E=dy([int(i==3) for i in range(n)])
    assert mm(C,D)!=mm(D,C)
    assert neg([[0,1],[1,0]])==1 and neg(dy([1,-3]))==0
    counts=[]
    for er in [F(),F(1,2**48),F(-1,2**48)]:
        for x,y in [(1,1),(1,0),(0,1),(0,0)]:
            T=add((x*2**48,I),(157*2**48,C),(int(er*2**48),E))
            U=add((y*2**48,I),(-89*2**48,D),(-int(er*2**48),E))
            W=add((1,mm(T,U)),(1,mm(U,T)))
            assert transpose(W)==W
            for r,g in [(1,0),(2,0),(0,1),(0,2),(F(1,2),F(1,4)),(1,1)]:
                P=add((2**49,I),(-int(2*r),T))
                S=add((2,mm(P,P)),(-int(4*g),W))
                bad=scaledneg(add((1,P),(2**19,I)))+scaledneg(add((1,S),(2**69,I)))
                ok=(1-r*x>=0 and (1-r*x)**2>=g*x*y)
                assert (bad<n//2)==ok and (bad<=6 if ok else bad>=61)
                counts.append((ok,bad))
    print("two-block trials",len(counts),"true max negatives",max(b for v,b in counts if v),
          "false min negatives",min(b for v,b in counts if not v),"PASS")

if __name__=="__main__":constants();cubature();blocks()
