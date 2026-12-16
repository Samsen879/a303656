# Replay: python3 -I -B code/split_jet.py
from collections import Counter
from math import prod,lcm,gcd,factorial
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tangent_form import val
import sympy as s

def ex(m):
    if m==1:return {n:(n,) for n in [1,3,7,11,14]}
    if m==2:return {n*n:(n,-n) for n in [1,2,3,4,7,11]}
    if m==3:return {-x*y*(x+y):(x,y,-x-y) for x,y in [(1,9),(5,6),(-1,-9),(-5,-6)]}
    return {-x*x*y*y:(x,y,-x,-y) for x,y in [(4,33),(9,32),(12,31),(23,24)]}

def grams(m,t,D,base,C):
    T=m*t
    E=ex(m)
    U=base**D
    delta=1
    cols=[]
    ns=[]
    for v,W in E.items():
        n=m*(t-1)
        a={0:1}
        for w in W:
            ns.append(abs(w))
            z={}
            for i,c in a.items():
                z[i]=z.get(i,0)-c*(1 if w>0 else U)
                z[i+abs(w)]=z.get(i+abs(w),0)+c*(U if w>0 else 1)
            a=z
        dw={w:prod(w-q for q in W if q!=w) for w in W}
        delta=lcm(delta,*map(abs,dw.values()))
        def b(j):
            return sum(Q(w**(T-1-j),dw[w]) for w in W)
        B=[b(j) for j in range(T)]
        assert all(not x for x in B[n+1:])
        for k in range(t+2):
            cols.append((v,{i+k:c for i,c in a.items()},
                         [B[j]*sum(c*(i+k)**j for i,c in a.items()) for j in range(n+1)]))
    M=s.Matrix([r[1:] for _,_,r in cols]).T
    for w in M.nullspace()[:8]:
        y=[int(lcm(*(int(x.q) for x in w))*x) for x in w]
        assert not any(M*s.Matrix(y))
        N=sum(a*R[0] for a,(_,_,R) in zip(y,cols))
        C['null']+=1
        if not N:continue
        C['N']+=1
        non=Counter()
        for a,(_,f,_) in zip(y,cols):
            for i,c in f.items():non[i]+=a*c
        C['weaker']+=int(any(i and x for i,x in non.items()))
        g=gcd(9**D-1,25**D-1)
        assert (N*factorial(T-1)*delta)%(g**T)==0
        for p in [2,7,11,19,31,163]:
            e=val(g,p)
            if e==0:continue
            if prod(ns)%p==0:
                C['singular_n']+=1
                continue
            v=val(N.numerator,p)-val(N.denominator,p)
            assert v>=e*T-(T-1)//(p-1)
            C['local']+=1
            C['sharp']+=v==e*T
            C['singular_w']+=delta%p==0
            C['small_p']+=p<=T

def packs(C):
    for J in range(1,40):
        seen=set()
        X,Y=5**(2*J),0
        for j in range(1,J+1):
            X,Y=(3*X-4*Y)//5,(4*X+3*Y)//5
            assert X*X+Y*Y==5**(4*J)
            v=-X*X*Y*Y
            assert v<0 and v not in seen and abs(X)!=abs(Y)
            seen.add(v)
            C['circles']+=1
    for m in (3,4):
        c=int(m==3)
        n=0
        V=set()
        for j in range(1,821):
            R=1+j*j+c*j
            q=Q(-(2+4*j+c*(2+j)),R)
            x,y=1+q,2+j*q
            W=[x,y,-x-y] if m==3 else [x,-x,y,-y]
            Z={w**3-7*w if m==3 else w**4-5*w*w for w in W}
            assert len(Z)==1 and all((w*R).denominator==1 and abs(w)<4 for w in W)
            if len(set(W))==m: V.update(Z)
            if j>20 and (j-20)%8==0:
                assert len(V)>=(j-20)//8
                C['rational']+=1

def lift(D,T,mul,C):
    a,b=9**D,25**D
    # Start with a small integer Bezout combination.
    h,k,g=map(int,s.gcdex(a-1,b-1))
    assert h*(a-1)+k*(b-1)==g
    N=mul*g**T
    # g^T=(g+L) * sum_{j<T} (-L)^j g^(T-1-j) mod (x,y)^T
    x,y=s.symbols('x y')
    def pol(z):return s.Poly(z,x,y,domain=s.ZZ)
    L=pol(a*h*x+b*k*y)
    R=sum((-L)**j*g**(T-1-j) for j in range(T))*mul
    u,v=(h*R).as_dict(),(k*R).as_dict()
    for l in range(T):
        for i in range(l+1):
            j=l-i
            t,r=divmod(u.get((i,j),0),b-1)
            u[i,j]=r
            v[i,j]=v.get((i,j),0)+t*(a-1)
            if l+1<T:
                u[i,j+1]=u.get((i,j+1),0)-t*b
                v[i+1,j]=v.get((i+1,j),0)+t*a
            assert abs(v[i,j])*(b-1)<=2**T*(abs(N)+2*a*(b-1))
    G=pol(u)*pol(a*x+a-1)+pol(v)*pol(b*y+b-1)
    assert all(i+j>=T for (i,j),c in (G-pol(N)).terms() if c)
    F=pol(G.as_expr().subs({x:x-1,y:y-1}))
    assert F.eval({x:s.Rational(1,a),y:s.Rational(1,b)})==0
    assert sum(map(abs,F.coeffs())) <= 4**(T+1)*T*(T+1)*(abs(N)+b*b)
    assert F.total_degree()<=T
    C['lift']+=1
    # after the symbolic specialization use a base variable instead
    P=s.Poly((1-x**D)**T,x)
    assert P.degree()-min(i for (i,),c in P.terms() if c)==D*T
    C['span']+=1

if __name__=='__main__':
    C=Counter()
    for m in range(1,5):
        for t in [2,3,4]:
            for D in [3,5,9]:
                for base in (9,25,2025):grams(m,t,D,base,C)
    packs(C)
    for D in [1,3,5,9,21]:
        for t in range(1,8):
            for m in [1,-7,1234]:lift(D,t,m,C)
    print(C)
