# python3 -I -B -S code/nilpotent_contacts.py
"""Local indices of Macaulay matrices, exact pair lengths and gain at several centres."""
from pathlib import Path
from itertools import product, combinations
from collections import Counter
from math import comb,gcd,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_index import index,tri
from branch_height import x,y,one,mul,add,pw
from tangent import val
C=Counter()

def b(K):return K*(K+1)//2
def fee(K,m):return sum((K-i)*(m-i) for i in range(min(K,m)))
def row(H,A):return [H.get(q,0) for q in A]

def ideal(P,K):
    A=tri(K-1)
    V=[row(mul({z:1},f,K),A) for f in P for z in A if sum(z)+min(map(sum,f))<K]
    return (len(A),1) if not V else (lambda n,m:(len(A)-n,m))(*index(V))

def norm_matrix(K,m,u,v):
    # (X,Y)^K maps into jets at (u,v). Powers in offsets through m-1 suffice.
    Z=tri(m-1)
    R=[]
    for i in range(K+1):
        G=mul(pw(add(x,one,u),i),pw(add(y,one,v),K-i),m)
        for z in Z:
            R.append(row(mul({z:1},G,m),Z))
    return index(R)
def exact():
    for K,m in product(range(1,7),range(1,5)):
        D=fee(K,m)
        assert D==fee(m,K)
        if K>=m: assert 3*D==b(m)*(3*K-m+1)
        assert 3*D>=K*m*min(K,m)
        for u,v in [(7,0),(0,11),(14,21),(27,9),(50,75),(-8,24)]:
            r,t=norm_matrix(K,m,u,v)
            assert r==b(m) and t==abs(gcd(u,v))**D
            C['pair lengths']+=1
            C['larger multiplicity']+=int(m>K)
            C['nonprimitive depth']+=int(gcd(u,v) in (8,9,25))

def samples():
    for p in (2,3,7):
        for points in [[(p,1)],[(p*p,2)],[(p,1),(2*p,1)],[(p,2),(p+p*p,1)],[(p,1),(3*p,2)]]:
            m=max(v for z,v in points)
            for d in (0,1,2,4):
                P=pw(x,d)
                for z,v in points:P=mul(P,pw(add(x,one,-z),v))
                for F in (add(y,x,-2),add(add(y,x),pw(x,2),-1)):
                    Q=pw(F,m)
                    for K in (2,4,7,9):
                        r,q=ideal([P,Q],K)
                        assert r==sum(1 for i,j in tri(K-1) if i<d and j<m)
                        loss=sum(min(b(s)*t,b(t)*s)*val(z-w,p)
                                 for (z,s),(w,t) in combinations(points,2))
                        L=sum(val(z,p)*(fee(K,s)-s*r) for z,s in points)
                        assert val(q,p)>=L-loss
                        C['saturated indices']+=1
                        C['nontrivial']+=int(L>loss)
                        C['equality']+=int(val(q,p)==L-loss and L>loss)
                        C['multi centre']+=int(len(points)>1)
                        C['loss essential']+=int(val(q,p)<L)
                        if len(points)==1 and d==0 and m==1:
                            assert q==points[0][0]**fee(K,m)

    # At two non-collinear positions the index really loses one p per unit of depth.
    for p,e,K in product((2,3,7),(1,2),(1,2,4,8)):
        a=p**e
        r,q=ideal([add(add(x,y),one,-a),mul(x,y)],K)
        assert r==0 and q==a**(2*K-1)
        assert val(q,p)==2*e*fee(K,1)-e
        C['loss essential']+=1

def real():
    # Tilt simultaneous relations back to the same displacement at A^j.
    from energy import fk
    for p in (7,11,19):
        h,g=fk.periods(p)
        for m in (1,2):
            for K in (2,3,4,5):
                S=[]
                for j in (1,2,3):
                    U={(k,0):comb(j*h,k)*9**(j*h)-int(k==0) for k in range(min(K,j*h+1))}
                    V={(0,k):comb(j*g,k)*25**(j*g)-int(k==0) for k in range(min(K,j*g+1))}
                    U=add(U,V,-1)
                    # First shift introduces a nonzero centre order.
                    G=mul(U,add(x,one,-j+1),K);S.append(pw(G,m))
                    r,q=ideal(S,K)
                    assert val(q,p)>=fee(K,m)-m*r
                    assert (j==1 or not r) and (j>1 or r>0)
                    C['real shifts']+=1
                    C['positive rank']+=int(r>0)

if __name__=='__main__':
    exact();samples();real();print(C)
