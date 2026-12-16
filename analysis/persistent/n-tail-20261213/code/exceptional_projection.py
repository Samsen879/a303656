# Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/exceptional_projection.py
from math import gcd,prod
from collections import Counter
from sympy import Poly,symbols,resultant,Rational,factorint
x,W,t,Z=symbols('x W t Z')
count=Counter()

def vp(z,p):
    if not z:return 10**10
    if not isinstance(z,int):
        a,b=z.as_numer_denom()
        return vp(int(a),p)-vp(int(b),p)
    i=0
    while z%p==0:z//=p;i+=1
    return i

def gauss(T,p):
    return min(vp(a,p) for a in T.coeffs())

def norm(T):return sum(map(abs,T.coeffs()))

def test(u,v,r,m,shifts):
    q=gcd(u,v);a,b=u//q,v//q;w0=Rational(v,u)
    U=prod(a*W-b+j*a*(x-u) for j in shifts)
    C=U+x*(x-u)
    S=C+x**m*(x-u)
    assert C.subs({x:u,W:w0})==S.subs({x:u,W:w0})==0
    P,Q=C.subs(W,W-t*x),S.subs(W,W-t*x)
    T=Poly(resultant(P,Q,x),t,W)
    M=Poly(T.as_expr(),t)
    B=Poly(M.LC(),W);scale,E=B.primitive()
    if E.LC()<0:scale,E=-scale,-E
    V=Poly(0,W)
    for z in M.all_coeffs():V=V.gcd(Poly(z,W))
    assert E==V.primitive()[1]
    assert E==Poly(U.subs(x,0)**m,W).primitive()[1]
    assert norm(E)*abs(scale)<=norm(T)
    assert norm(T)<=norm(Poly(P,x,W,t))**Poly(Q,x).degree()*norm(Poly(Q,x,W,t))**Poly(P,x).degree()
    L=E.sqf_part()
    J=resultant(E.as_expr(),L.diff().as_expr(),W)
    assert J and abs(J)<=norm(E)**(L.degree()-1)*norm(L.diff())**E.degree()
    count['projections']+=1
    for p,nu in factorint(q).items():
        if a%p==0:continue
        R=Poly(T.as_expr().subs(W,w0+p**nu*Z),Z,t)
        R1=Poly(T.as_expr().subs(W,w0+t*u+p**nu*Z),Z,t)
        z=gauss(R,p)
        assert z==gauss(R1,p) and z>=m*nu
        count['p-adic']+=1
        K=Counter(shifts)
        H=[(min(nu,vp(j*u,p)),m*c) for j,c in K.items()]
        A=max(H)
        value=sum(i*j for i,j in H)
        assert gauss(Poly(E.as_expr().subs(W,w0+p**nu*Z),Z),p)==value
        assert z<=vp(scale,p)+value
        assert value-A[0]*A[1]<=vp(J,p)
        count['several']+=len(H)>1
        count['extra']+=z>m*nu
        count['odd']+=p>2

def disjoint():
    # Only a proper subproduct of the initial forms is common.
    for c,d in [(1,3),(2,6),(3,7),(1,-5)]:
        P=(W-c)*(W-d)+x+x**2
        Q=(W-c)**2+x**3
        T=Poly(resultant(P.subs(W,W-t*x),Q.subs(W,W-t*x),x),t)
        U=Poly(0,W)
        for v in T.all_coeffs():U=U.gcd(Poly(v,W))
        assert U.sqf_part()==Poly(W-c,W)
        assert U.primitive()[1]==Poly(T.LC(),W).primitive()[1]
        count['proper']+=1
    for a,b in [(2,3),(7,9),(4,5)]:
        P=x+(a*W-1)*(b*W-2)
        Q=P+x**2*(x-1)
        T=Poly(resultant(P.subs(W,W-t*x),Q.subs(W,W-t*x),x),t)
        E=Poly(T.LC(),W).primitive()[1]
        assert E==Poly(((a*W-1)*(b*W-2))**2,W).primitive()[1]
        for p in [2,3,5,7,11]:
            for w0 in [0,1,2,4,9,17]:
                near=[min(3,max(0,vp(w0-alpha,p))) for alpha in (Rational(1,a),Rational(2,b))]
                assert gauss(Poly(E.as_expr().subs(W,w0+p**3*Z),Z),p)==2*sum(near)
                L=E.sqf_part()
                assert 2*min(near)<=vp(resultant(E.as_expr(),L.diff().as_expr(),W),p)
                count['root sets']+=1

for D in [1,2,3,5,9,15,16]:
    u0,v0=9**D-1,25**D-1
    for u,v in [(u0,v0),(v0,u0)]:
        for m,shifts in [(1,[1]),(3,[0,1]),(2,[0,0,1]),(2,[1,2,3])]:
            test(u,v,len(shifts),m,shifts)
disjoint()
K=3**16
assert 16*85**3<K
assert 76*10**6<K**3
for L in [K,2**26,2**37,2**80]:
    assert L**12>2*(L**10+1) and 4*L**10+1<L**12
    assert L**900>100*L**24
    assert 440<L and 22<L
    assert L**3>76*10**6
print(dict(count))
