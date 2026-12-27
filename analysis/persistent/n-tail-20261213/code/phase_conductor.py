# python3 -I -B code/phase_conductor.py
"""Conductor, positive valuations, and trace projection for the two-power curve."""
from collections import Counter
from sympy import Poly,ZZ,symbols,cyclotomic_poly
from functools import cache
from math import comb
from fractions import Fraction as F
A,X,U,V,t=symbols('A X U V t')
def order(n,p):
    assert n
    a=0
    while n%p==0:a+=1;n//=p
    return a
def powpart(n,p):return p**order(n,p)
@cache
def local(p,l):
    H=Poly(1,X,domain='ZZ')
    j=1
    while p**j<=l:
        n=p**j
        M=Poly(cyclotomic_poly(n,t),t,domain=ZZ[X])
        for k in range(p-1,n,p):
            v=M.resultant(Poly(t+t**k-2+(t**k-t)*X,t,domain=ZZ[X]))
            h=Poly(v,X,domain=ZZ)
            H*=h.exquo_ground(h.LC())
        j+=1
    return H
@cache
def conductor(s):
    assert s%2
    # Newton sums of the s-1 values (2-zeta*A)^s with zeta != 1.
    B=Poly((2-A)**s,A)
    c=[Poly(1,A)];w=[None]
    f=c[0];Q={(0,s-1):1}
    for j in range(1,s):
        w.append(Poly.from_list([((s if i%s==0 else 0)-1)*(-1)**i*comb(s*j,i)*2**(s*j-i)
                                 for i in reversed(range(s*j+1))],gens=A))
        c.append(-sum(w[k]*c[j-k] for k in range(1,j+1)).exquo_ground(j))
        f=f*B+c[j]
        for (k,),y in c[j].terms():Q[k,s-1-j]=int(y)
    return f.exquo(Poly(s*A**(s-1),A)),Q
def lift(s,coef,p=None):
    # Input is in Z[A], output in Z[U,V]. Supports s odd.
    assert s%2
    Q=conductor(s)[1];z=Counter()
    for i,x in enumerate(coef):
        if x:
            for (k,j),y in Q.items():
                n=i+k-(s-1)
                if n%s==0:z[n//s,j]+=int(x*y)
    if p:z={k:v%p for k,v in z.items()}
    return {k:v for k,v in z.items() if v}
def degree(L):return max(i+j for i,j in L)
def bivariate(f,x,y):return sum(v*x**i*y**j for (i,j),v in f.items())
@cache
def coeffs(L,p):
    z=[1];r=1
    for i in range(1,L+1):
        r=r*(L-i+1)//i
        z.append((-1)**i*(r%p))
    return z
@cache
def vertical(d,p):
    s=d//powpart(d,p)
    L=64*s*s
    w=lift(s,coeffs(L,p),p)
    w[0,0]=w.get((0,0),0)-sum(w.values())
    return {k:v for k,v in w.items() if v}
def Bexp(d,p):return (p+1)*(powpart(d,p)-1)//(p-1)-2*order(d,p)
def hexp(d,p):return (powpart(d,p)-1)//(p-1)
if __name__=='__main__':
    C=Counter()
    for s in (1,3,5,7,9,11,15):
        f=conductor(s)[0]
        assert f.degree()<=(s-1)**2
        for k in range(2*s):
            w=lift(s,[0]*k+[1])
            assert all(i>=0 and j>=0 for i,j in w)
            g=Counter()
            for (i,j),v in w.items():
                for t0 in range(s*j+1):g[s*i+t0]+=v*(-1)**t0*comb(s*j,t0)*2**(s*j-t0)
            assert {i:v for i,v in g.items() if v}=={i+k:y for (i,),y in f.terms()}
            C['trace']+=1
    for d in (3,5,9,15,25,27,45,75):
        for p in (3,5):
            if d%p:continue
            P=powpart(d,p)
            H=local(p,P);h=H.degree()
            assert h==(P**2-1)//(p+1)
            assert H.LC()==1 and all(z%p==0 for z in H.all_coeffs()[1:])
            assert order(int(H.eval(0)),p)==hexp(d,p)
            assert all(x==0 or order(int(x),p)*(p-1)>=(p-1)*hexp(d,p)-i for (i,),x in H.terms())
            C['local']+=1
            B=Bexp(d,p)
            if d<=15:
                f=Poly(conductor(d)[0].as_expr().subs(A,1-X),X)
                z=f.exquo(H).exquo_ground(p**B)
                assert z.eval(0)%p
                C['content']+=1
            g=[]
            for i in range(100):
                v=(int(i==0)-sum(g[i-k]*int(H.nth(k)) for k in range(1,min(h,i)+1)))/F(int(H.nth(0)))
                assert order(v.denominator,p)<=hexp(d,p)+i//(p-1)
                g.append(v);C['inverse']+=1
            if d//P<=9:
                q=vertical(d,p);s=d//P
                assert max(i for i,j in q)<=65*s and max(j for i,j in q)<s
                assert sum(q.values())==0 and bivariate(q,pow(-3,d,p),pow(5,d,p))%p
                # Check the high zero identity in F_p using binomials of A directly.
                L=64*s*s
                f=conductor(s)[0]
                v=[0]*(66*s*s+1)
                for (i,j),y in q.items():
                    for k in range(j*s+1):
                        v[i*s+k]=(v[i*s+k]+y*(-1)**k*comb(j*s,k)*pow(2,j*s-k,p))%p
                for (i,),y in f.terms():
                    if y%p:
                        for k,z in enumerate(coeffs(L,p)):v[i+k]=(v[i+k]-int(y)*z)%p
                assert not any(v)
                C['vertical']+=1
    print(dict(C))
