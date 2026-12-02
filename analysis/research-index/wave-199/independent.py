from ast import literal_eval
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import isqrt, prod
from pathlib import Path
from re import findall
from runpy import run_path
from sys import argv


def kummer():
    with redirect_stdout(StringIO()):
        q=run_path("sources/1944/rank7_theta_trace_corestriction.py")
    G,g,J,U,V,W,Z=(q[k] for k in ("G","g","J","U","V","W","Z"))
    def ev(f,x,m):
        s=0
        for y in f[::-1]:
            s=(s*x+y)%m
        return s
    def mult(a,b,m):
        terms=[0]*(len(a)+len(b)-1)
        for j,v in enumerate(a):
            for k,w in enumerate(b):
                terms[j+k]=(terms[j+k]+v*w)%m
        return terms
    def res(a,b,m):
        n,k=len(a)-1,len(b)-1
        rows=[[0]*i+a[::-1]+[0]*(k-1-i) for i in range(k)]
        rows += [[0]*i+b[::-1]+[0]*(n-1-i) for i in range(n)]
        d=1
        for j in range(n+k):
            i=next((i for i in range(j,n+k) if rows[i][j]%m and (m!=4 or rows[i][j]%2)),None)
            assert i is not None
            if i!=j:
                rows[j],rows[i]=rows[i],rows[j]
                d=-d
            pivot=rows[j][j]%m
            d=d*pivot%m
            for h in range(j+1,n+k):
                w=rows[h][j]*pow(pivot,-1,m)%m
                rows[h][j:]=[(y-w*x)%m for y,x in zip(rows[h][j:],rows[j][j:])]
        return d%m
    assert res(g,J,4)==3
    assert q["degrees"](G,2)==[8,19] and q["degrees"](G,5)==[10,17]
    assert {0,8,19,27}&{0,10,17,27}=={0,27}
    assert q["degrees"](J,73)==[6] and 27**2%73==72
    # Integer Hensel digits for the simple root of J and direct odd-unit
    # signs of theta and the norm identities at this local branch.
    gamma=0
    for j in range(1,13):
        gamma=next(x for x in (gamma,gamma+(1<<(j-1))) if ev(J,x,1<<j)==0)
    a=-g[0]*J[0]
    def odd(x):
        return x//(abs(x)&-abs(x))%4
    assert gamma and g[0]%8==1 and odd(-gamma)==1
    assert odd(a)*odd(gamma)%4==1 and odd(-a)*odd(gamma)%4==3
    assert ev(W,gamma,2**12)**2+ev(Z,gamma,2**12)**2
    H=[0]+[-v for v in q["mul"](g,J)]
    gpp=Path("sources/1944/frobenius_11_29_37.gp").read_text()
    for ls,p in findall(r'Polrev\((\[[^\]]+\])\)\*Mod\(1,(\d+)\)',gpp):
        assert [v%int(p) for v in H]==literal_eval(ls)
    # Extract the supplied branch polynomials as input, then compute
    # all words using Sylvester resultants in the base field.
    import sys
    sys.path.insert(0,"sources/1944")
    with redirect_stdout(StringIO()):
        data=run_path("sources/1944/rank7_theta_good_reduction.py")
    sys.path.pop(0)
    for p in (29,37):
        fac=[list(f) for f in data["factors"][p]]
        normword=lambda polys:sum((pow(res(f,b,p),(p-1)//2,p)==p-1)<<j
                                 for j,(f,b) in enumerate(zip(fac,polys)))
        words=[]
        for j,b in enumerate(fac):
            comp=[1]
            for i,v in enumerate(fac):
                if i!=j: comp=mult(comp,v,p)
            words.append(normword([comp if i==j else b for i in range(len(fac))]))
        target=normword([[0,1]]*len(fac))
        expected=data["expect"][p]
        assert (target,words)==expected[:2]
        mask=expected[3]
        assert (mask&target).bit_count()%2 and not any((mask&w).bit_count()%2 for w in words)
        if p==29: assert [len(fac[j])-1 for j in range(len(fac)) if mask>>j&1]==[4,7]
        pcount=data["counts"][p]
        assert (pcount&-pcount)//expected[2]==expected[-1]
    print("Sylvester resultant, Q2 odd units, GP curve identity and all branch characters verified")


def residual():
    # Ratio of the normalizing products after removing every eligible
    # local 1/(1+1/p)^2 factor. All infinite factors cancel symbolically;
    # this checks the finite local identity and constant outside them.
    for p in (11,19,43,83):
        local=F(p*p,(p+1)**2)/F(p-2,p)
        denom=F(p-1,p+1)/F(p-2,p)
        assert local/denom==1/(1-F(1,p*p))
        # Independently sum local exact valuation densities using
        # disjoint odd valuation events on one or both axes.
        for v in range(5):
            odd_one=F(1,p+1)
            common_odd=sum(F(p-1,p**(j+1)) for j in range(1,v,2))
            if v%2:
                common_odd+=F(p-1,(p+1)*p**v)
            both_even=1-2*odd_one+common_odd
            kernel=(1-F(1,p*p))*sum(F(1,p**j) for j in range(v+1))
            assert both_even==F(p*p,(p+1)**2)*kernel
    assert F(64,21)**2*F(1,2)*F(9,8)*F(49,48)==F(16,3)
    assert 2*F(3-1,3+1)*F(7-1,7+1)==F(3,4)
    p=43
    a=F(4*p*3900*2**16,27*2**40)
    b=F(6*p,27*2**16)*(1+F(7,10)*52)
    assert a+b<F(1,100)
    assert F(12,p**3)<F(151,10**6) and F(12,p**3)*(F(22,7)/2-1)<F(87,10**6)
    # The captured pair labels match one literal p^2 root.
    s,t=3**2352+5**8,3**(1176*43)+5**3536
    assert s%(p*p)==t%(p*p)==1605
    assert (t-s)%(864*343*p*p)==0
    print("exact local valuation/parity factors, beta product and both rational allowances")


def anchor():
    def mul(a,b,m=None):
        x,y=a
        u,v=b
        z=(x*u+250*y*v,x*v+y*u)
        return z if m is None else tuple(k%m for k in z)
    def pell(n,m=None):
        a=(1,0)
        g=(39480499,2496966)
        for bit in bin(n)[2:]:
            a=mul(a,a,m)
            if bit=="1": a=mul(a,g,m)
        return a
    tr=lambda j:2*pell(2*j)[0]
    param=lambda s:20*(1-10*s-19*s*s)/(1+s*s)
    large=param(F(668230885590907,7439738256025001))
    small=param(F(11,127))
    for k,n,l,sign in ((large,1000,1200,1),(large,1000,1450,1),
                      (small,100,120,1),(small,100,145,-1)):
        a,b=-k.numerator,k.denominator
        A,B,C=17600*b*b+2*a*b,a*(2*b-a),356*a*b
        P,Q,R=A*B,C*(A+B),(A-B)**2+C*C
        D=Q*Q-4*P*R
        assert D==(A-B)**2*(C*C-4*A*B)
        # Independent polynomial forms of the first two coefficients.
        c1=8*P**2*D**2*Q
        c2=D**2*(6*P*Q**2-16*P**3+P*D)
        Up,Un=2*P*tr(n)+Q,2*P*tr(n+l)+Q
        U,V=Up*Up-D,Un*Un-D
        L=32*P**3
        V2=D**2*250*pell(2*l)[1]**2
        I=c1*(tr(2*l-n)-tr(l-n))-c2*tr(2*l-2*n)
        S=1<<(Up.bit_length()+Un.bit_length()+L.bit_length()+V2.bit_length()+200)
        w=isqrt(U*V*S*S)
        low=(L*(V2-Un*Un*U-Up*Up*V)-I)*S+2*L*Up*Un*w
        high=low+2*L*Up*Un
        assert (0<low<high<S) if sign>0 else (-S<low<high<0)
    # Literal p=101 read in Q(sqrt(250)), independent of the supplied norm.
    p=101
    c=large.numerator*pow(large.denominator,-1,p)%p
    X=(38,7)
    X2=mul(X,X,p)
    a=(17600*X2[0]-2*c*(X2[0]+178*X[0]+1)-c*c)%p
    b=(17600*X2[1]-2*c*(X2[1]+178*X[1]))%p
    N=(a*a-250*b*b)%p
    assert N==46 and pow(N,50,p)==100
    print("four independent one-radical fixed-anchor intervals and norm 46 at 101")


{"1944":kummer,"1945":residual,"1943":anchor}[argv[1]]()
