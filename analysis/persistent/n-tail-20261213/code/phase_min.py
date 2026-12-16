# python3 -I -B code/phase_min.py
"""Saturate at X, then Taylor-correct a residue-block representation in Z[A,U,V]."""
from math import gcd,comb,lcm
from fractions import Fraction as F
from collections import Counter
from sympy import Poly, symbols
from functools import cache
X=symbols('X')
C=Counter()
def bezout(a,b):
    if b==0:return abs(a),int(a>0)-int(a<0),0
    g,m,n=bezout(b,a%b)
    return g,n,m-(a//b)*n
def one(f):
    return sum(abs(int(c)) for c in f.all_coeffs())
def primitive(d):
    f=Poly((1-X)**d-1,X).exquo(Poly(X,X));g=Poly((1+X)**d-1,X).exquo(Poly(X,X))
    a,b,h=f.gcdex(g);assert h==1
    L=lcm(*(int(z.q) for z in a.all_coeffs()+b.all_coeffs()))
    a,b=[(t*L).set_domain('ZZ') for t in (a,b)]
    assert f*a+g*b==Poly(L,X)
    l=(L&-L).bit_length()-1
    m=d&-d
    M=m-1
    f0=Poly((1-X)**m-1,X).exquo(Poly(X,X))
    f1=f.exquo(f0)
    j0=Poly(X**M,X)-f0*f0.LC()
    H=j0.exquo(Poly(2,X))**l
    Q=(Poly(X**(M*l),X)-H*(1<<l)).exquo(f0)
    R1=f1*(L>>l)
    p1=a*f1*H+Q*(L>>l)
    q1=b*f1*H
    assert R1.eval(4)%2==1 and p1*f+q1*g==R1*Poly(X**(M*l),X)
    z,s,r=bezout(int(f.eval(4)),int(g.eval(4)))
    w,j,k=bezout(z,int(R1.eval(4)))
    R=(j*s*f+j*r*g+k*R1)
    p=Poly(X**(M*l),X)*(j*s)+k*p1
    q=Poly(X**(M*l),X)*(j*r)+k*q1
    assert R.eval(4)==w==z//(z&-z)
    assert R*Poly(X**(M*l),X)==p*f+q*g
    C['sat']+=1;C['even_removed']+=z!=w
    return M*l+1,R,p,q,w
def normal(f,d):
    # f is a polynomial in X, put X=1-A.
    z=Poly(f.as_expr().subs(X,1-X),X)
    return {(i//d,0,i%d):int(t) for (i,),t in z.terms() if t}
def mul(a,b,d):
    out=Counter()
    for (i,j,k),x in a.items():
        for (r,s,t),y in b.items():
            out[i+r+(k+t)//d,j+s,(k+t)%d]+=x*y
    return dict((t,v) for t,v in out.items() if v)
def add(*maps):
    z=Counter()
    for a in maps:z.update(a)
    return {k:v for k,v in z.items() if v}
def scale(a,n):return {k:v*n for k,v in a.items() if v*n}
def power(a,n,d):
    z={(0,0,0):1}
    for _ in range(n):z=mul(a,z,d)
    return z
def trunc(a,u):
    out=Counter()
    for (i,j,k),z in a.items():
        for t in range(min(u,i+1)):
            for s in range(min(u-t,j+1)):
                h=z*comb(i,t)*comb(j,s)
                for l in range(t+1):
                    for m in range(s+1):
                        out[l,m,k]+=h*(-1)**(t+s-l-m)*comb(t,l)*comb(s,m)
    return {k:v for k,v in out.items() if v}
def mass(a,d):
    table=Counter()
    for (i,j,k),v in a.items():table[i,j]+=v*(-3)**k
    return sum(abs(v)*3**(i*d)*5**(j*d) for (i,j),v in table.items())
def phys(a,d):
    z=Counter()
    for (i,j,k),v in a.items():
        for t in range(j*d+1):z[i*d+k+t]+=v*comb(j*d,t)*2**(j*d-t)*(-1)**t
    return {k:v for k,v in z.items() if v}
def test(d,data,u,T):
    t,R,p,q,w=data
    assert T>=t*u
    e={(0,0,0):-1,(1,0,0):1}
    V={(0,1,0):1}
    a=add(mul(normal(p,d),e,d),mul(normal(q,d),add(V,{(0,0,0):-1}),d))
    def xpow(n):return {(k//d,0,k%d):comb(n,k)*(-1)**k for k in range(n+1)}
    exact=mul(xpow(T-u*t),power(a,u,d),d)
    basic=mul(xpow(T),power(normal(R,d),u,d),d)
    assert not trunc(exact,u)
    B=normal(Poly((1+X)**d,X),d);n=max(i+j for (i,j,k) in exact)
    E={}
    for (i,j,k),v in exact.items():
        for l in range(j):E=add(E,mul({(i,j-1-l,k):v},power(B,l,d),d))
    K=add(V,scale(B,-1))
    assert add(basic,mul(K,E,d))==exact
    bar=trunc(E,u)
    corr=mul(K,bar,d)
    ans=add(basic,corr)
    assert not trunc(ans,u)
    assert phys(ans,d)==phys(basic,d)
    S=mass(ans,d)
    assert S>=w**u*4**T
    assert mass(corr,d)<=5**(d*u+d)*2*3**d*u*(1+2*n)**u*u*3**(d*u)*sum(abs(v) for v in exact.values())
    m=phys(power(normal(R,d),u,d),d)
    H=sum(k*3**k*abs(v) for k,v in m.items())
    # Check the normalized canonical mass directly, allowing the 4/sqrt(T) term.
    assert max(0,mass(basic,d)-4**T*w**u)**2*T<=(4**T*4*H)**2
    C['corrected']+=1;C['nonzero_correction']+=bool(corr)
    C['within_1pct']+=100*S<=101*w**u*4**T
    C['joint']+=u>=2
    C['u_max']=max(C['u_max'],u)
for d in range(1,17):
    a=primitive(d)
    if d>=10:continue
    for u in (1,2,3):
        if u==3 and d>6:continue
        for n in (1,24,144):
            test(d,a,u,u*a[0]+n)
print(dict(C))
