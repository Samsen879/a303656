# Replay: python3 -I -B code/jet_recurrence.py
from math import comb, prod, log, ceil, gcd, sqrt
from collections import Counter
from itertools import combinations
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form as hnf

X = s.Symbol('X')

def check(table, n, counts):
    data = [(p**(u-j), t, j) for p,t,u in table for j in range(u)]
    m = max(sum(u for q,_,u in table if q==p) for p,_,_ in table)
    assert n >= m
    M = prod(x for x,_,_ in data)
    D = s.ilcm(*(x for x,_,_ in data)) if len(data)>1 else data[0][0]
    A = s.diag(*(x for x,_,_ in data))
    E = s.Matrix([[comb(i,j)*t**(i-j) if i>=j else 0 for i in range(n)] for x,t,j in data])
    assert hnf(A.row_join(E)) == s.eye(E.rows)
    N = hnf((D*s.eye(n)).row_join(E.T*s.diag(*(D//x for x,_,_ in data))))
    assert N.det()*M == D**n
    L = D*N.inv().T
    assert all(x.is_Integer for x in L)
    assert all(x.is_Integer for x in A.inv()*E*L)
    counts['tables'] += 1
    if n > m:
        for J in (N[1:,:],N[:-1,:]):
            assert hnf(J).det()*M == D**(n-1)
            counts['truncations'] += 1
    def calc(f):
        P = s.Poly(f,X)
        k = P.degree()
        assert k <= n-m and P.content()==1
        B = s.Matrix(n,n-k,lambda i,j:P.nth(i-j) if i>=j else 0)
        F = hnf(A.row_join(E*B)).det()
        # Projection of the scaled dual by the integral map B^T.
        assert hnf(B.T*N).det()*M == F*D**(n-k)
        sq = (B.T*B).det()
        if k==1 and P.LC()==1:
            a = -P.nth(0)
            assert sq == sum(a**(2*i) for i in range(n))
        counts['indices'] += 1
        return F,sq
    for a in (1,2,-1,3,9,25,59):
        E_a = s.Matrix([[a**i for i in range(n)]])*L
        expected = prod(p**u for p,t,u in table if (t-a)%p==0)
        assert int(s.igcd(*E_a))%expected==0
        if n>m:
            assert int(s.igcd(*E_a)) == expected
            counts['gcd'] += 1
        elif int(s.igcd(*E_a)) != expected:
            counts['insufficient'] += 1
        for j in range(1,min(n-m,5)+1):
            f = calc((X-a)**j)[0]
            assert f == prod(p**(u-i) for p,t,u in table if (t-a)%p==0 for i in range(min(j,u)))
            counts['powers'] += 1
            counts['hits'] += int(bool(f>1))
    for b,c in combinations((2*X-1,X,3*X+2,X**2+2*X+3,X-9),2):
        if s.degree(b*c,X)>n-m: continue
        u,v = calc(b)
        w,z = calc(c)
        f,h = calc(b*c)
        assert u*w%f==0
        k = s.degree(c,X)
        assert h*sum(map(abs,s.Poly(b,X).all_coeffs()))**(2*k) >= v*abs(s.LC(c,X))**(2*(n-s.degree(b*c,X)))
        counts['products'] += 1

def stable(counts):
    # For each table all rows (X-9)X^i are short. The sole other
    # possible minimizer besides zero is the line (1,9,...).
    for size in [31,71,151,241,509]:
        P = prod(s.primerange(11,size))
        W = ceil(sqrt(log(P)))
        for sigma in [8,12,16,20,30,40]:
            V = []
            for n in range(2*W-1,3*W+1):
                N = (81**n-1)//80
                c = W*sigma
                # 2 < e < 3. Use a narrower rational bracket.
                l,r = 27182818,27182819
                assert sum(s.Rational(1,s.factorial(i)) for i in range(16)) > s.Rational(l,10**7)
                assert sum(s.Rational(1,s.factorial(i)) for i in range(16))+s.Rational(2,s.factorial(16)) < s.Rational(r,10**7)
                if P**2*10**(14*c)>N*r**(2*c):
                    assert log(P) >= c+(n-1)*log(9)-W
                    V.append(1)
                else:
                    assert P**2*10**(14*c)<N*l**(2*c)
                    V.append(0)
            assert V==sorted(V,reverse=True)
            counts['forced']+=sum(V)
            counts['free']+=len(V)-sum(V)
            counts['crossings']+=V[0]-V[-1]
            assert any(x==y for x,y in zip(V,V[1:]))

def prefixes(counts):
    P=prod(s.primerange(11,1000))
    W=ceil(sqrt(log(P)))
    c=8*W
    assert P>3**500 and P>3**(19*W)
    for n in range(2*W-1,3*W+1):
        assert P**2 > n*3**(2*c)
        assert P**2 > 6**(n-2)*3**(4*c)
        # The constant vector and its first derivative at 1.
        det=(n*sum(i*i for i in range(n))-sum(range(n))**2)
        assert det>=n
        counts['bad_prefix']+=1
    for b in [1,X,X-1,X+2,2*X-1,(X+2)**2,X**2+1]:
        for c0 in [1,X-2,X,X-1,(X-1)**2,(X+2)**3,X**2+4*X+4]:
            q = s.degree(b,X)
            k = s.degree(c0,X)
            n = max(2,q+k)
            def shifts(f):
                T=s.Poly(f,X)
                return s.Matrix(n,n-T.degree(),lambda i,j:T.nth(i-j) if i>=j else 0)
            D=s.gcd(b,c0)
            h=shifts(b).row_join(shifts(c0))
            assert h.rank() == h.row_join(shifts(D)).rank() == n-s.degree(D,X)
            counts['gcd_spaces']+=1

if __name__=='__main__':
    counts=Counter()
    for table in [[(2,1,4),(3,1,2),(3,2,2),(5,4,3)],
                  [(7,9,3),(7,25,1),(11,-2,2),(13,1,3)],
                  [(5,2,2),(5,9,3),(11,7,2),(13,9,1),(17,25,1)],
                  [(2,1,2),(11,20,2),(31,9,2)],
                  [(3,2,1),(7,-3,3),(7,1,2),(7,2,1)]]:
        m=max(sum(u for q,_,u in table if q==p) for p,_,_ in table)
        for n in [m,m+1,m+3,m+5]:
            check(table,n,counts)
    stable(counts)
    prefixes(counts)
    print(dict(counts))
