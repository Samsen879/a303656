"""Here: python3 -I -B -S code/tdet.py | cmp - code/receipts/tdet.txt"""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from itertools import product
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import fac,phi,fk,divisors
from energy import Cell,fee,direct
from moments import logbounds

def constants():
    assert logbounds(2)[0]>F(69,100)
    assert F(3,2)**2<3 and 3**2>2**3
    for b in range(64,1025):
        y=1<<b
        s=4*b*b
        t=512*s
        r=(1<<17)*y*y*b**4
        n=b*r
        assert n+2<=y**3 and 20*t*b<y//8
        assert 8*s*32<=t-2*b
        assert 30*t*b<=61440*b**3
        assert 2*61440*y*y*b**4 <r
        assert (1<<13)*y**4<y**6 and 128*b-6>41*b
        assert 5+4+1<=y and 17+5*(b.bit_length())<=b
        assert 300*b<y and 19-13*b < -10*b and 4*n < y**4
    # For the derivative bound we use sqrt(2)+1/sqrt(2)<4*.69.
    assert F(9,2)<(4*F(69,100))**2
    print('coefficients and exponents b=64..1024 PASS')

def tr(A):return tuple(zip(*A))
def mul(A,B):
    C=tr(B)
    return tuple(tuple(sum((u*v for u,v in zip(a,b) if u and v),0) for b in C) for a in A)
def comb(ab):
    pairs=[(coef,A)for coef,A in ab if coef]
    assert pairs
    m,n=len(pairs[0][1]),len(pairs[0][1][0])
    return tuple(tuple(sum(c*A[i][j] for c,A in pairs) for j in range(n)) for i in range(m))
def eye(n):
    return tuple(tuple(F(i==j) for j in range(n))for i in range(n))
def determinant(A):
    A=[list(map(F,row)) for row in A];n=len(A);a=1
    for i in range(n):
        h=next((j for j in range(i,n)if A[j][i]),None)
        if h is None:return 0
        if h!=i:
            a=-a;A[i],A[h]=A[h],A[i]
        v=A[i][i];a*=v
        for j in range(i+1,n):
            w=A[j][i]/v
            for k in range(i,n):A[j][k]-=w*A[i][k]
    return a

def filt():
    for z,n in product((2,7,1<<32,1<<128), (3,5,12)):
        beta=F(z,z*z+1)
        W=tuple(tuple((1 if i==j+1 else -beta if i==j or i==j+2 else 0) for j in range(n))
                for i in range(n+2))
        diag=mul(tr(W),W)
        assert all(sum(abs(diag[i][j]-(i==j))for j in range(n))<=4*beta+4*beta**2 for i in range(n))
        pole=tuple(tuple(F(z)**(i-j)+F(z)**(j-i) for j in range(n+2)) for i in range(n+2))
        assert not any(any(v)for v in mul(tr(W),pole))
        B=tuple(tuple(int(i!=j)*(abs(i-j)**3+2) for j in range(n+2))for i in range(n+2))
        val=mul(tr(W),mul(B,W))
        assert all(val[i][j]==val[0][abs(i-j)] for i in range(n) for j in range(n))
    print('pole and symmetric Toeplitz',12,'PASS')

def layers(n):
    m=n//2; prime=fk.is_inert(n)
    for A in (9,25):
        G=lambda d:int(prime and pow(A,(n-1)//d,n)==1)
        v={1:F(G(1))}
        for l,k in fac(m).items():
            for j in range(1,k+1):
                t=l**j
                v[t]=F(l*G(t)-G(t//l),l-1)
        yield v

def word(m,A,native):
    J={t:comb((F(phi(d),t),A[d]) for d in divisors(t)) for t in A}
    def seq(x):
        V=None
        for l,k in sorted(fac(m).items()):
            f=fac(x).get(l,0)
            B=J[l**f] if f==k else comb([(1,J[l**f]),(-1,J[l**(f+1)])])
            V=B if V is None else mul(V,B)
        return V
    return {x:seq(x) for x in divisors(m) if native is None or x==native}

def exhausted():
    nums=primes=tests=bits=0
    for n in list(range(7,2400,4))+list(range(10**7+3,10**7+260,4)):
        if gcd(*fac(n).values())>1:continue
        m=n//2;nums+=1
        vv=list(layers(n))
        target=None
        if fk.is_inert(n):
            primes+=1
            h,g=fk.periods(n);target=(m//h,m//g)
        Ws=[]
        for a in vv:
            bits+=len(a)
            W=word(m,{t:((u,),)for t,u in a.items()},None)
            Ws.append({d:M[0][0] for d,M in W.items()})
        for (x,h),(y,g) in product(Ws[0].items(),Ws[1].items()):
            assert h*g==int(target==(x,y))
            tests+=1
    print('scalar labels',nums,'primes',primes,'split entries',bits,'words',tests,'PASS')

size=5
Id=eye(size)
def outer(a):return tuple(tuple(x*y for y in a) for x in a)
P=outer((1,1,0,0,0));Q=outer((0,1,1,0,0))
assert mul(P,Q)!=mul(Q,P)
def cost(nn,noise,reverse):
    rows={}
    cells=Counter()
    for n in nn:
        m=n//2;prime=fk.is_inert(n)
        if prime:cells[Cell(*fk.periods(n))]+=1
        W=[]
        for j,A in enumerate(layers(n)):
            B={}
            for t,u in A.items():
                shift=(m+t+(j if t>1 else 0))%2
                s=outer(tuple(1 if i==(m+3*t)%size else 0 for i in range(size)))
                B[t]=comb([(u,Id),(F((-1)**t*(m%3+1),7),Q if shift else P),(noise,s)])
            W.append(word(m,B,None))
        for x,y in product(W[0],W[1]):
            if x==y==m:continue
            U=[W[0][x],W[1][y]]
            rows[m,x,y]=Cell(m//x,m//y),mul(*U[::-1] if reverse else U)
    parts=[]
    cnt=0
    for a,(x,T) in rows.items():
        cols=[]
        for b,(y,V) in rows.items():
            if a!=b and a[0]==b[0]:continue
            f=fee(x,y)
            if f:cols.append((f,tr(V)))
        cnt+=len(cols)
        parts.append((F(250,11),mul(T,comb(cols))))
    U=comb(parts)
    assert U==tr(U)
    return F(250,11)*direct(cells),U,len(rows),cnt

def ratio(U):
    M=mul(U,U)
    return determinant(comb([(2,Id),(4,M)]))/determinant(comb([(2,Id),(1,M)]))

def verify():
    for batch in [(7,11,19,31,35,55),(43,91,271),(23,47,67,79)]:
        a,U,n,k=cost(batch,F(),False)
        _,V,_,_=cost(batch,F(1,2**80),False)
        _,R,_,_=cost(batch,F(),True)
        for v in [((1,),(-1,),(1,),(0,),(0,)),((0,),(0,),(0,),(1,),(0,)),((0,),(0,),(0,),(0,),(1,))]:
            for B in (U,R):assert mul(B,v)==comb([(a,v)])
        assert max(sum(abs(i-j)for i,j in zip(x,y)) for x,y in zip(U,V))<F(1,2**50)
        ref=(2+4*a*a)/(2+a*a)
        for D in (U,V,R):
            v=ratio(D)
            assert ref**3/2<=v<=2*16*ref**3
            if D!=V:assert ref**3<=v<=16*ref**3
        print('synthetic', *batch,'words',n,'pairs',k,'order-dependent',U!=R,
              'scaled truth',a,'ratio floor x1e9',int(ratio(U)*10**9))
    assert ratio(Id)==2**size
    print('PASS')
if __name__=='__main__':
    constants();filt();exhausted();verify()
