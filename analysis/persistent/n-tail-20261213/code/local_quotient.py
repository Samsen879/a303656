# OPENBLAS_NUM_THREADS=1 python3 -I -B code/local_quotient.py
"""Finite gluing, the projected covolume of root jets, and one-dimensional layers."""
from collections import Counter
from math import comb, gcd, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from torus_interpolant import mk,eligible,indices,fac,smith
from jet_weights import piv
from hankel_box import det
from sympy import Matrix, ZZ, S
from sympy.matrices.normalforms import smith_normal_decomp,hermite_normal_form
C=Counter()

def cov(M):
    return det([[int(v) for v in row] for row in (M*M.T).tolist()])

def make_arc(s,t,r,u,c):
    # t=1 means all layers follow the arc, otherwise add a fat origin.
    # y=(r/u)x+(1/c)x^2, u>0, gcd(r,u)=1
    E=indices(s-1)
    def co(k,a,b):
        l=k-a-b
        if 0<=l<=b:
            return comb(b,l)*(S(r)/u)**(b-l)/S(c)**l
        return 0
    B=Matrix([[int((i,j)==(a,b)) for i,j in E] for a,b in indices(t-1)]
             +[[co(k,a,b) for a,b in E] for k in range(t,s)])
    BB=(B*(u*c)**s).applyfunc(int)
    _,_,T=smith_normal_decomp(BB,domain=ZZ)
    W=T.inv()[:B.rows,:]
    K=T[:,B.rows:]
    assert W*K==B*K==Matrix.zeros(B.rows,K.cols)
    h=cov(W)
    assert h==cov(K.T)
    z=1;cost=[]
    for i in range(t,s):
        p=i*(i+1)//2
        _,_,U=smith_normal_decomp(W[:,p:],domain=ZZ)
        G=U[:i+1,s-i:]
        D=smith_normal_decomp(G,domain=ZZ)[0]
        a=prod(abs(int(D[k,k])) for k in range(i))
        assert a and G.rank()==i
        assert Matrix([[u**(i-j)*r**j for j in range(i+1)]])*G==Matrix.zeros(1,G.cols)
        z*=a*a*sum(u**(2*(i-j))*r**(2*j) for j in range(i+1))
        C['unsaturated layers']+=int(a>1)
        cost.append(a)
    assert h>=z
    C['local heights']+=1
    return W,K,h,cost

def collisions(G,A,Q,s,t,r,u,K,cost):
    a,b=A
    cval=1
    for p,e in fac(G).items():
        m=p**(e*s)
        # a^(p^i),b^(p^i) are the Teichmueller lifts for i large enough.
        x,y=[(pow(z,p**(e*s),m)-z)%m for z in (a,b)]
        assert (pow(x+a,Q,m),pow(y+b,Q,m))==(1,1)
        def val(a):
            return gcd(m,int(a))
        def vp(a):
            n=val(a);l=0
            while n%p==0:n//=p;l+=1
            return l
        row=Matrix([[pow(x,i,m)*pow(y,j,m)%m for i,j in indices(s-1)]])*K
        g=gcd(m,*map(int,row))
        assert g%(p**e)==0 and m%g==0
        cval*=g;z=vp(g)
        C['strict local caps']+=int(z<s*e)
        C['exact local caps']+=int(z==s*e)
        if s<=t:continue
        beta=min(e,vp(r*(x//(p**e))-u*(y//(p**e))))
        for i,c in enumerate(cost,t):
            assert e-beta<=vp(c)+max(0,min(e,(i+1)*e-z))
        assert (s-t)*(e-beta)<=sum(map(vp,cost))+s*e-z
        C['angular tests']+=1
        C['inexact angular matches']+=int(beta<e)
    return cval

def index(M):
    H=hermite_normal_form(M)
    assert H.rows==H.cols
    return prod(abs(int(v)) for v in H.diagonal())

def root_data(W,A,j,q,s):
    a,b=A
    cols=indices(j)
    R=Matrix.zeros(q*q*W.rows,len(cols))
    for k,(u,v) in enumerate(cols):
        row=((u%q)*q+(v%q))*W.rows
        U,V=u//q,v//q
        B=[comb(U,i)*comb(V,l)*a**(U-i)*b**(V-l) if U>=i and V>=l else 0
           for i,l in indices(s-1)]
        R[row:row+W.rows,k]=W*Matrix(B)
    return R

def run(L,A,q,arc):
    P,Q,rows=mk(L)
    assert gcd(q,Q)==1
    N=len(P)
    a,b=A
    G=eligible(L,a,b)
    for w in range(N+1):
        if len(piv(rows(w),1000003))==N:break
    al=smith(rows(w))[1]
    s,t,r,u,c=arc
    W,K,h,cost=make_arc(*arc)
    z=collisions(G,A,Q,s,t,r,u,K,cost)
    v=(w+q-1)//q+1
    j=q*(s+1)-2+q*v
    E=Matrix(rows(j))
    R=root_data(W,A,j,q,s)
    n=R.rows
    assert index(R)==1
    idx=index(E)
    Z=E.col_join(R)
    f=index(Z)
    assert f%idx==0
    k=f//idx
    assert k%z==0 and z*al**n%k==0
    C['index gaps']+=int(k>z)
    C['ordinary collisions']+=int(z>1)
    C['jet joins']+=1
    C['pulled back joins']+=int(q!=1)
    ic={c:i for i,c in enumerate(indices(j))}
    F=Matrix.hstack(*(E[:,ic[x,y+q]]-b*E[:,ic[x,y]] for x,y in indices(w)))
    p=F.rref()[1]
    H=F[:,p].inv()*E[:,ic[0,q*v]]
    assert F[:,p]*H==E[:,ic[0,q*v]]
    norm=1+(b+1)*sum(map(abs,H))
    T=(s*(s+1)//2)*(b+1)**(2*(s-1))*norm**2
    v1=cov(E)
    v2=cov(Z)
    assert v2*T**n>=v1*h**(q*q)*b**(2*v*n)
    d=j//q
    M=sum(comb(d,i) for i in range(s))
    assert v2<=v1*h**(q*q)*(b**d*M*(j+1))**(2*n)
    C['two-sided heights']+=1

if __name__=='__main__':
    cases=[[(1,0,0)],[(3,2,1)],[(5,3,4)],[(1,0,0),(3,2,1)],
           [(3,2,1),(5,3,4)],[(1,0,0),(3,2,1),(3,1,0)]]
    arcs=[(1,1,0,1,1),(2,1,3,1,1),(3,1,2,3,7),(4,2,1,2,5),
          (3,3,1,1,1),(5,1,1,1,8),(4,2,-2,7,11)]
    for L in cases:
        for row in arcs:
            run(L,(9,25),1,row)
            if row[0]<=3:run(L,(9,25),2,row)
    for row in arcs[1:4]:
        run(cases[0],(9,25),3,row)
        run(cases[1],(9**2,25**2),2,row)
    # A degree just below the certified separation degree need not work.
    P,Q,rows=mk([(9,1,1),(15,1,13)])
    assert Q==45 and gcd(2**45-1,45)==1
    assert gcd(2**9-1,2**6+2**3+1)==73
    for w,last,k in [(5,5,365),(6,5,365),(7,1,73)]:
        assert smith(rows(w))[1]==last
        E=Matrix(rows(w+1))
        H=E.col_join(Matrix([[2**(x+y) for x,y in indices(w+1)]]))
        assert index(H)==k*index(E)
        C['index gaps']+=int(k>73)
    print(C)
