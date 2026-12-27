#!/usr/bin/env python3
"""Here (SymPy): python3 -I -B code/multicell.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import gcd,lcm,prod,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from index_mod import CRT
from jet_cost import T,one,jet,vector,primitive,radical,size
from syzygy import series,cleared

def down(t):
    e=t.numerator.bit_length()-t.denominator.bit_length()
    q=F(2)**e
    if q>t:q/=2
    assert q<=t<2*q
    return q

def determinant(L):
    n=len(L)
    return sum((-1)**sum(u[i]>u[j] for i,j in combinations(range(n),2))*
               prod(L[i][u[i]] for i in range(n)) for u in permutations(range(n)))

def sample(P,a,b,st):
    cols=list(product(range(2),repeat=2))
    c=one-T
    A={}
    roots={}
    syz={}
    for p in P:
        x,y=(p-1)//a,(p-1)//b
        assert x*a==y*b==p-1
        V=defaultdict(list)
        for i in range(2,p):
            V[pow(i,x,p),pow(1-i,y,p)].append(i)
        selected=sorted(V,key=lambda q:-len(V[q]))[:3]
        rows=[[(T**x*pow(i,-1,p))**u*(c**y*pow(j,-1,p))**v
               for u,v in cols] for i,j in selected]
        B=[(-1)**l*determinant([row[:l]+row[l+1:] for row in rows]) for l in range(4)]
        assert all(B)
        A[p]=rows
        syz[p]=B
        roots[p]=[i for q in selected for i in V[q]]
        assert len(roots[p])==len(set(roots[p]))
        st['multi2']+=sum(len(V[q])>=2 for q in selected)>=2
    C=[vector([CRT(P,[int(syz[p][i].nth(j)) for p in P])
               for j in range(max(syz[p][i].degree() for p in P)+1)]) for i in range(4)]
    for p in P:
        for U in A[p]:
            assert not any(int(k)%p for k in sum(v*w for v,w in zip(C,U)).all_coeffs())
            st['identities']+=1
    def row(j):
        out=[]
        for H,(u,v) in zip(C,cols):
            J=series(F(-u,a),-1,j)
            K=series(F(-v,b),1,j)
            out.append(sum(jet(H,j-i-k)*T**(j-i)*c**(j-k)*cleared((a*b)**(2*j)*J[i]*K[k])
                        for i in range(j+1) for k in range(j-i+1)))
        return out
    rows=[row(j) for j in range(4)]
    assert determinant(rows)
    st['Wronskian']+=1
    Q=next(sum(U) for U in rows if sum(U))
    for p in P:
        for i in roots[p]:
            assert all(not int(sum(U).eval(i))%p for U in rows)
            st['roots']+=1
            st['content']+=not any(int(k)%p for k in Q.all_coeffs())
    g=radical(Q)
    g=g.exquo(g.gcd(T*c))
    for j in range(8):
        w=sum(row(j))
        z=g.gcd(w)
        v=primitive(g.exquo(z))
        if v.degree()>0:
            R=abs(int(w.resultant(v)))
            assert R>0 and R<=size(w)**v.degree()*size(v)**w.degree()
            for p in P:
                count=sum(not v.eval(i)%p and not w.eval(i)%p for i in range(2,p))
                assert R%p**count==0
                st['res roots']+=count
        g=z
        if g.degree()==0:break
    else:raise ArithmeticError

def native():
    st=Counter()
    for p in fk.inert_primes(5,181):
        H,f=fk.periods(p)
        K=H*f
        M=(p-1)//2
        m=(p-1)//H;r=(p-1)//f
        u=gcd(H,f);D=lcm(H,f)
        Q=gcd(m,r);J=M//u;P=down(F(p))
        for s in divisors(M):
            d,e=gcd(H,s),gcd(f,s)
            v=gcd(u,s)
            w1,w2=d//v,e//v
            t=s//lcm(d,e)
            assert (D//u)%(w1*w2)==0 and (Q//2)%t==0 and J==(Q//2)*(D//u)
            theta=w1*w2*t*t
            a,b=m*d,r*e
            assert theta*d*e==s*s and 2*J*Q==m*r
            x,y=H//d,f//e
            V=Counter((pow(i,x,p),pow(1-i,y,p)) for i in range(2,p))
            for n in set(V.values()):
                if n*p>2*p+8*x*y:
                    assert sum(l for l in V.values() if l>=n)*n*n<=512*x*y
                    st['C1']+=1
            for c in fk.CLASSES:
                for z in (1,2,(3**c[0]+5**c[1])%p):
                    if not z:continue
                    pts=fk.fibre(p,c,z)
                    W=max(F(1),F(M*len(pts),K))
                    assert F(len(pts),K)<=W/M and W<2*down(W)
                    cells=defaultdict(set)
                    for i,j in pts:
                        h=pow(9,i,p)*3**c[0]*pow(z,-1,p)%p
                        assert (1-h-pow(25,j,p)*5**c[1]*pow(z,-1,p))%p==0
                        cells[i%d,j%e].add((pow(h,x,p),pow(1-h,y,p)))
                    A=Counter((i%d,j%e) for i,j in pts)
                    assert all(len(h)==1 for h in cells.values())
                    assert len({next(iter(h)) for h in cells.values()})==len(A)
                    assert all(V[next(iter(cells[q]))]==n for q,n in A.items())
                    lo=Counter()
                    for n in A.values():
                        R=F(M*d*e*n,K*s)
                        assert R==F(a*b*n,2*s*(p-1))<=F(Q*n,2)
                        T0=down(R)
                        L=T0*s*P/(a*b)
                        assert n>=L and P**2/(a*b*L**2)==F(m*r,theta*T0**2)
                        assert R**4*Q*theta**2*K**3/(p-1)**6==R**4*Q*theta**2/(m*r)**3
                        assert (R**4*Q*theta**2*K**3/(p-1)**6)*(P**2/(a*b*L**2))**2<F(16,2*J)
                        lo[T0]+=1
                        st['cells']+=1
                    st['joint bins']+=sum(n>1 for n in lo.values())
                    st['cases']+=1
                    st['asymmetric']+=d!=e
                    st['v>1']+=v>1
    print(st)
def constants():
    C=10**6
    assert 5*5001<C and 2*C*C<10**20 and (1+F(2,C))**2<=2
    assert 20+824<5000 and 3*5000*4*C**4<10**30
    assert all(comb(n+2,2)*(n+1)**3<=comb(n+23,23) for n in range(300))
    assert F(49*5,2)*F(100000013,10**8)<200
    assert F(200,10**12)<F('.000001')
if __name__=='__main__':
    assert __debug__
    constants()
    native()
    from occupancy_levels import synthetic
    synthetic()
    st=Counter()
    for P,a,b in ([(13,19),3,3],[(31,61),5,3],[(31,61),6,10],[(41,61),4,5]):
        sample(P,a,b,st)
    print(st)
