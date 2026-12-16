# Replay: python3 -I -B -S code/unit_relation.py
from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import gcd,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from power_relation import interp
from tangent_form import val

def minors(C):
    # Reconstruct one nonzero determinant in the root variable.
    for V,p in [(25,3),(81,5)]:
        for T,U in [(1,4),(2,4),(2,6),(3,4),(3,6)]:
            N=T*U
            for M in [T+1,2*T+7]:
                cols=list(product(range(T),range(U)))
                rows=list(product(range(T),range(U)))
                def ev(z):
                    return det([[comb(i+M*j,t)*(V**i*z**j)**s for i,j in cols]
                                for t,s in rows])
                deg=T*sum(j*j for j in range(U))
                D=interp([ev(z) for z in range(deg+1)])
                assert D[-1] and ev(-1)==sum(a*(-1)**r for r,a in enumerate(D))
                z0=V**M
                E=[sum(comb(i,m)*D[i]*z0**(i-m) for i in range(m,deg+1))
                   for m in range(deg+1)]
                L=(N+3)//4
                for m in range(L):
                    r=N-m
                    assert val(E[m],p)>=r*(r-1)//2-r*(T-1)
                    C['taylor']+=1
                b=min(val(a,p) for a in E[:L])
                for s in [1,3,4,11,50]:
                    for u in [0,1]:
                        # Honest resultant with (Z-z0)^2+u(Z-z0)+p^s, via remainder.
                        a,w=0,0
                        for x in E[::-1]:a,w=x-w*p**s,a-w*u
                        R=a*a-u*a*w+p**s*w*w
                        assert val(R,p)>=min(b,L*s)
                        C['res']+=1
                C['minor']+=1

def rank(U,T,V,Y,B):
    n=T*U
    piv={}
    for i,j in product(range(4*T+4*U),range(4*U)):
        x=i+B*j
        z=V**i*Y**j
        row=[comb(x,t)*z**s for t,s in product(range(T),range(U))]
        for k,r in piv.items():
            if row[k]:
                row=[a*r[k]-b*row[k] for a,b in zip(row,r)]
                g=gcd(*row)
                if g:row=[a//g for a in row]
        k=next((j for j,a in enumerate(row) if a),None)
        if k is not None:piv[k]=row
        if len(piv)==n:return True
    return False

def special(C):
    for V,p in [(25,3),(81,5)]:
        for T,U in [(2,3),(3,4),(4,2),(1,5)]:
            for Y in (1,-1,V,-V,2*V+1,V**2):
                assert rank(U,T,V,Y,10*(T+U))
                C['special']+=1
    for e,H,R in product([1,2,3,30,1000,10**22],[1,3,300,10**30],[0,2,10,22,200]):
        n=H*2**R
        B=max(20,R)
        U=10**4*e*B
        I=10**4*H*U
        J=10**4*e*U
        T=I*J//U
        N=T*U
        assert N<=2*10**16*e**3*H*B**2
        assert 4*I*5*e+H<N
        assert (e*((N+1).bit_length()+T*B+20*U*I+2*(e+1))+4*U*J*H)*1000<3*N
        k=3*N//4
        assert k*(k-1)//2-k*T>=N*N//8
        if n>=4*I:assert 15*n*J<=T*2**B
        C['sizes']+=1

def directions(C):
    for d in [1,2,3,4,7,10]:
        for M in [1,2,3,5,19,50,77,111]:
            for x in range(-M,M+1):
                for y in [M,-M]:
                    for q in range(1,4*d+1):
                        r=round(F(q*x,y))
                        if abs(q*x-y*r)*4*d<=M and gcd(q,r)==1:break
                    else:raise ArithmeticError
                    assert abs(r)<=q
                    for l in range(-d,d+1):
                        j=(-1-l*r)//q if y<0 else -((l*r-1)//q)
                        assert (r*l+q*j)*y>=M
                        assert 4*q*(l*x+j*y)>=3*M
                    for b in [-17,-4,-1,0,5,6]:
                        a=q*x-y*r
                        for p,w,k in [(3,5,2),(5,3,4)]:
                            n,u=divmod(abs(b),k)
                            t=1 if b>=0 else -1
                            D=F(p)**a*F(w)**b
                            assert D==F(p)**a*F(w)**(t*u)*F(w**k)**(t*n)
                            C['unit']+=1
                    C['direction']+=1
    # A rational identity on X^q/Y^r = c, translated by a nonzero Laurent factor.
    for q,r,c in product(range(1,5),range(-3,4),[1,9,25,225]):
        if gcd(q,r)>1:continue
        for t in range(1,6):
            X=c*3**(r*t) if r>=0 else F(c,3**(-r*t))
            Y=3**(q*t)
            assert X**q==c**q*F(Y)**r
            C['binomials']+=1

if __name__=='__main__':
    C=Counter()
    minors(C)
    special(C)
    directions(C)
    print(C)
