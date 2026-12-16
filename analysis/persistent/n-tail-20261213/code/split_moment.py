# Replay: python3 -I -B code/split_moment.py
from collections import Counter
from fractions import Fraction as Q
from math import gcd,prod,factorial,lcm,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moving_roots import rho
from tangent_form import val
import sympy as s

def to_mod(w,p):
    return w.numerator*pow(w.denominator,-1,p)%p

def fibres(m,shift=0,par=0):
    # P(w) = f(w-shift)
    if m==1: f=[0,1]
    if m==2: f=[0,0,1]
    if m==3: f=[0,-7,0,1]
    if m==4: f=[0,0,-5,0,1]
    F=[sum(v*comb(i,j)*(-shift)**(i-j) for i,v in enumerate(f) if i>=j) for j in range(m+1)]
    sols={}
    for b in range(1,150):
        if m<=2:
            S=[Q(b)] if m==1 else [Q(b),Q(-b)]
        else:
            c=int(m==3)
            q=Q(-(2+4*b+c*(2+b)),1+b*b+c*b)
            x,y=1+q,2+q*b
            S=([x,y,-x-y] if m==3 else [x,y,-x,-y])
        W=tuple(u+shift for u in S)
        if len(set(W))<m or 0 in W:continue
        V={sum(v*w**i for i,v in enumerate(F)) for w in W}
        assert len(V)==1
        u=V.pop()
        if par and (any(w.numerator%par==0 or w.denominator%par==0 for w in W)
                    or any(to_mod(u-z,par)==0 for z in sols)):continue
        sols.setdefault(u,W)
        if len(sols)>=10:break
    return F,sols

def divided(m,t,F,tab,C):
    h=m*t
    polys=[]
    for a in range(h):
        if a<m:
            g=[Q(int(a==m-1))]+[Q(0)]*(t-1)
        else:
            b=polys[a-m]
            g=[(b[j-1] if j>0 else 0)-sum(F[i]*polys[a-m+i][j] for i in range(m)) for j in range(t)]
        polys.append(g)
        assert all(v==0 for j,v in enumerate(g) if j*m+m-1>a)
    assert polys[h-1][-1]==1
    for v,W in tab.items():
        d=[prod(w-q for q in W if q!=w) for w in W]
        for a in range(-6,h):
            y=sum(w**a/b for w,b in zip(W,d))
            if a>=0: assert y==sum(c*v**i for i,c in enumerate(polys[a]))
            else:
                # negative divided differences
                A=[Q(1)]+[Q(0)]*(-a-1)
                for w in W:
                    for j in range(1,-a): A[j]+=A[j-1]/w
                assert y==(-1)**(m-1)*A[-1]/prod(W)
            C['functional']+=1

def local(m,t,p,D,F,tab,C):
    if p<=m*(t+1) or len(tab)<=t:return
    e=val(gcd(9**D-1,25**D-1),p)
    assert e>=1
    a=9 if val(9**D-1,p)==e else 25
    M=e*m*m*t*(t+1)//2
    B=M+1
    q=p**B
    A=pow(a,-D,q)
    N=m*t
    items=list(tab.items())[:t+2]
    mat=[]
    for u,W in items:
        pol=[1]
        for w in W:
            z=(pow(A,to_mod(1/w,q),q)-1)%q
            assert pow(1+z,w.numerator,q)==pow(A,w.denominator,q)
            pol=[(r-z*s0)%q for r,s0 in zip([0]+pol,pol+[0])]
        v=to_mod(u,q)
        for j in range(N):
            mat.append([(pol[i-j] if j<=i<=j+m else 0)*pow(v,k,q)%q
                         for k in range(t) for i in range(N)])
    r=rho(mat,p,B)
    assert N*t*B-r==M,(m,t,p,D)
    C['local']+=1
    for k in range(t):
        extra=[]
        for l in range(N):
            v=[0]*(N*t);v[k*N+l]=1;extra.append(v)
        size=rho(mat+extra,p,B)-r
        assert size==m*m*(k+1)*(t-k)*e,(size,m,k,t,e)
        C['cyclic']+=1
        # Recover smallest possible v_p(H(0)) on an isolated component.
        assert rho(mat+extra,p,B)-rho(mat+extra[1:],p,B)==m*(k+1)*e
        C['constant']+=1
    C['e>1']+=e>1

def exact(t,D,a,C):
    # Interpolate at the disjoint grids w=+-1,...,+-(t+1).
    x=s.Symbol('x')
    M=[s.Poly((a**D*x**j-1)*(x**j-a**D),x,domain=s.QQ) for j in range(1,t+2)]
    V=[j*j for j in range(1,t+2)]
    P=prod(M)
    H=s.Poly(0,x,domain=s.QQ)
    for h,v in zip(M,V):
        L=P.exquo(h)
        H-=v*L*s.invert(L,h)
    fs=[(H+u).mul_ground(s.Rational(1,prod(u-v for v in V if v!=u))) for u in V]
    den=lcm(*(int(f.clear_denoms()[0]) for f in fs))
    fs=[f.mul_ground(den) for f in fs]
    assert all(f.clear_denoms()[0]==1 and f.rem(h).is_zero for f,h in zip(fs,M))
    for j in range(t-1): assert sum(f*u**j for u,f in zip(V,fs)).is_zero
    assert sum(f*u**(t-1) for u,f in zip(V,fs))==s.Poly(den,x,domain=s.QQ)
    for p in [2,7,11,19,31,67,163]:
        e=val(gcd(9**D-1,25**D-1),p)
        if e<=0 or p<=t+1:continue
        loss=(2*t-1)//(p-1)
        assert val(den,p)>=2*t*e-loss
        C['global_p']+=1
        C['global_sharp']+=val(den,p)==2*t*e
    C['polynomials']+=len(fs)
    C['global']+=1

if __name__=='__main__':
    C=Counter()
    for m in range(1,5):
        for d in [0,4,101]:
            F,T=fibres(m,d)
            for t in (1,2,3,5):divided(m,t,F,T,C)
        for p,D in [(7,3),(7,21),(11,5),(19,9),(163,81)]:
            F,T=fibres(m,0,p)
            for t in [1,2,3,4]:local(m,t,p,D,F,T,C)
    for D in [3,5,9,21]:
        for a in [9,25]:
            for t in range(2,6):exact(t,D,a,C)
    print(C)
