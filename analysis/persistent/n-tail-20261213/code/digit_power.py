# Replay: python3 -I -B code/digit_power.py
from collections import Counter
from math import gcd, lcm, prod
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form as hnf
X = s.Symbol("X")
stats = Counter()

def digits(z):
    digits=[]
    assert z>=0
    while z:
        z,r=divmod(z,25)
        digits.append(r)
    return s.Poly.from_list(digits[::-1] or [0],gens=X).as_expr()

def decode(P):
    return int(P.subs(X,25))

def norm(P):
    return sum(map(abs,s.Poly(P,X).all_coeffs()))

def make(A,Q,t):
    B=decode(Q)
    d=int(s.degree(Q,X))
    e,r=divmod(A**t,B)
    for j in range(d+1):
        C=digits(r)+j*(X-25)
        R=abs(int(s.resultant(C,Q,X)))
        if R:
            P=Q*digits(e)+C
            assert R<=int(norm(C))**d and norm(C)<=74*d
            assert decode(P)==A**t
            assert R==abs(int(s.resultant(P,Q,X)))
            stats["adjusted"]+=int(j!=0)
            return P,R

def floorlog(a,p):
    j=0
    while a>=p:
        j+=1
        a//=p
    return j

def verify(h,g,t,masked,whole=False,mat=False):
    Q=X**g-1 if whole else s.cyclotomic_poly(g,X)
    A=9**h-1 if whole else int(s.cyclotomic_poly(h,9))
    B=decode(Q)
    P,R=make(A,Q,t)
    d=int(s.degree(Q,X))
    M=0
    if masked:
        # Only the finite mask 25<p<=2003 is used here. Inert and 2D | p-1.
        primes=[p for p in s.primerange(26,2004) if p%4==3 and (p-1)%(2*lcm(h,g))==0]
        M=prod(p**floorlog(25**t,p) for p in primes)
        hits=[p for p in primes if s.n_order(9,p)==h and s.n_order(25,p)==g]
        target=prod(p**floorlog(25**t,p) for p in hits)
        assert target<=25**(t*len(hits))<=(target*prod(hits))
        stats['hits']+=len(hits)
        stats['mask']+=1
    else:
        target=gcd(A,B)**t
        stats['ordinary']+=1
    assert gcd(decode(P),B**t,M)==target
    if mat:
        # Modulo Q^t use multiplication by X, keeping full integral columns.
        f=s.Poly(Q**t,X)
        n=d*t
        E=s.eye(n)
        op=E[:,1:].row_join(s.Matrix([-f.nth(i) for i in range(n)]))
        v=s.zeros(n,1)
        for c in s.Poly(P,X).all_coeffs():
            v=op*v+c*E[:,0]
        columns=[]
        for _ in range(n):
            columns.append(v)
            v=op*v
        mat=s.Matrix.hstack(*columns)
        assert abs(mat.det(method="domain-ge"))==R**t
        if M:
            mat=mat.row_join(M*E)
        U=hnf(mat,D=s.Integer(R**t))
        index=int(U.det())
        assert R**t%index==0
        assert int(hnf(U.row_join(op-25*E),D=s.Integer(index)).det())==target
        stats['matrices']+=1
        return U,op,target

# Exhaust the l1 ball in each small dimension, allowing a positive or negative constant.
def separate(U,op,target,t,limit):
    assert U.rows==op.rows
    v=U.inv()*s.eye(U.rows)[:,0]
    T=U.inv()*op*U
    assert all(x.is_Integer for x in T)
    denominator=int(U.det())
    powers=[]
    for _ in range(limit+1):
        powers.append([int(x) for x in denominator*v])
        v=T*v
    def rec(j,b,w,y):
        if j<0:
            stats['leaves']+=1
            if all(x%denominator==0 for x in w):
                assert y%target==0
                if y:
                    return ()
                stats['exact_zero']+=int(any(w))
            return None
        for x in range(-b,b+1):
            ans=rec(j-1,b-abs(x),[a+x*c for a,c in zip(w,powers[j])],25*y+x)
            if ans is not None: return ans+(x,)
        return None
    for j in range(limit+1):
        ans=rec(j,t*t,[0]*U.rows,0)
        if ans is not None:
            assert target<=25**j*t*t
            return j,ans
    return ">",limit

for t in (1,2,8):
    P,R=make(24,X-1,t)
    assert R==24 and decode(P)==24**t
for whole in (False,True):
    for h,g in ((1,1),(3,3),(15,3),(5,5),(11,11),(35,5)):
        for t in (1,2,3,5,8,12,21):
            verify(h,g,t,False,whole,mat=t*int(s.degree(X**g-1 if whole else s.cyclotomic_poly(g,X),X))<=24)
for h in range(1,56,2):
    for g in range(1,56,2):
        if lcm(h,g)>100: continue
        for t in (1,3,8):
            verify(h,g,t,True,mat=t*int(s.totient(g))<=16)
for h,g in ((1,1),(15,3)):
    for t in range(1,6):
        masked=h==15
        U,op,target=verify(h,g,t,masked,mat=True)
        print(h,g,t,'gcd',target,'deg, witness',separate(U,op,target,t,3))
print(sorted(stats.items()))
