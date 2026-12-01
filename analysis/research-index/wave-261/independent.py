"""Standalone exact checks for Wave 261."""
import ast
import hashlib
import json
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent


def fac(n):
    f={}
    p=2
    while p*p<=n:
        while n%p==0:
            n//=p
            f[p]=f.get(p,0)+1
        p=3 if p==2 else p+2
    if n>1:
        f[n]=f.get(n,0)+1
    return f


def ap_controls():
    # Compare two independently counted conditional laws of the smaller norm.
    @cache
    def group(N):
        return [(a,b,c,d) for a,b,c,d in product(range(N),repeat=4)
                if (a*d-b*c)%N==1%N]
    @cache
    def gaussian(q):
        sq=Counter(a*a%q for a in range(q))
        out=Counter()
        for x,y in product(sq,repeat=2):
            out[(x+y)%q]+=sq[x]*sq[y]
        return out
    controls=0
    for M,h in product((1,2,3,4,5),(1,2,3,4,6,9,12,18)):
        if M==1:
            continue
        N=2*M
        G=group(N)
        hs=Counter()
        for a in range(1,h+1):
            if h%a:
                continue
            d=h//a
            for b in range(d):
                for j,k,l,m in G:
                    A,B,C,D=(j*a%N,(j*b+k*d)%N,l*a%N,(l*b+m*d)%N)
                    if (A-D)%2 or (B+C)%2:
                        continue
                    s=((A-D)//2)**2+((B+C)//2)**2
                    hs[s%M]+=1
        q=prod(p**max(e+1,fac(h).get(p,0)+2) for p,e in fac(N).items())
        rr=gaussian(q)
        target=Counter()
        for s in range(q):
            target[s%M]+=rr[s]*rr[(s+h)%q]
        assert all(hs[j]*sum(target.values())==target[j]*sum(hs.values()) for j in range(M)),(M,h)
        controls+=1

    # Count vector incidence in actual sublattices at small determinants.
    for h in range(1,31):
        mats=[(a,b,h//a) for a in range(1,h+1) if h%a==0 for b in range(h//a)]
        for u,v in product(range(-8,9),repeat=2):
            if not (u or v):
                continue
            lhs=sum(u%a==0 and (v-(u//a)*b)%d==0 for a,b,d in mats)
            rhs=sum(k for k in range(1,h+1) if h%k==u%k==v%k==0)
            assert lhs==rhs
    print("Independent AP content/parity distributions:",controls,"including noncoprime h,M; Hermite incidence passed")
    # Uniform t>=1e6 LCM coefficient from the summatory totient upper bound.
    totient=3/F(314159,100000)**2+F(16,10**6)
    assert totient*F(1098613,10**6)+F(3,4*10**6)<F(167,500)
    assert totient*F(1609438,10**6)+F(5,16*10**6)<F(49,100)
    a=F(891,1850)
    assert a*(F(17,10)-46)+F(89,375)*46<0 and a>F(89,375)
    assert F(3,4)+F(1003,4004)*F(99,100)+F(2,4096)+F(2,16384)<F(8191,8192)
    assert 1-F(1,4096)+F(1,16384)<F(8191,8192)
    print("Independent coefficients: filtered LCM, prefix monotonicity, both AP exponents")


def new_witness():
    p=ROOT/'sources/2208'
    r=json.loads((p/'M6_D1_seventh_receipt.json').read_text())
    s=json.loads((p/'independent-seventh-literal-audit.json').read_text())
    # Read only the source's declared factor indices and class parameters.
    src=ast.parse((p/'M6_D1_seventh_certificate.py').read_text())
    wanted={'J','G','F','E','I'}
    words={}
    for node in src.body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
            key=node.targets[0].id
            if key in wanted:
                words[key]=ast.literal_eval(node.value)
    @cache
    def cyclo(n):
        ps=list(fac(n))
        top,bot=[],[]
        for bits in product((0,1),repeat=len(ps)):
            d=n//prod(p for p,b in zip(ps,bits) if b)
            (bot if sum(bits)%2 else top).append(3**d-1)
        x,y=divmod(prod(top),prod(bot))
        assert y==0
        return x
    a=2*3**21088*956353*18445783*prod(cyclo(j) for j in words['J'])
    for j,k in words['G']:
        a*=gcd(cyclo(j),3**(j//6)+1+k*3**((j//6+1)//2))
    d,rem=divmod(23676985187207678801*prod(cyclo(j) for j in (272,304,816,2448,2736,8208,139536)),
                 1155979998277555969873265235621575441)
    assert not rem
    b,B0=divmod(3**92378-3**22610,2*a)
    e,C0=divmod(3**92378+3**22610,2*d)
    assert B0==C0==0 and min(a,b,d,e)>0
    U,rem=divmod(sum(z*z for z in (a,b,d,e)),2)
    assert not rem and (a-b)%2==(d-e)%2==0
    n=25+U*U
    H=25+3**184756
    assert H<n<=2*H
    bound=1372835111331906903
    assert bound*H<=10**18*n<(bound+1)*H
    assert U%2**32==s['U_tag']==2228068315 and [U%64,U%3]==s['heads']==[27,2]
    R=(b*b+d*d-a*a-e*e)//2
    assert (R*R+(b*e-a*d)**2,R*R+(b*e+a*d)**2)==(
        U*U-3**184756,U*U-3**45220)
    for label,val in zip(('a','b','d','e','U','n'),(a,b,d,e,U,n)):
        assert hashlib.sha256(format(val,'x').encode()).hexdigest()==r['sha256_hex'][label]
    sys.set_int_max_str_digits(0)
    assert len(str(n))==88152
    rows=[]
    for j,p0 in enumerate(words['F'],1):
        assert fac(p0)=={p0:1}
        line=[]
        for i,q in enumerate(words['E'],1):
            z=(U*U-pow(3,q,p0*p0))%(p0*p0)
            assert z!=0 and (z%p0==0)==((i&j).bit_count()%2==1)
            line.append(z)
        rows.append(line)
    assert rows==s['p_squared_residue_matrix']
    for p0 in words['I']:
        assert fac(p0)=={p0:1} and p0%4==3
        assert all((U*U-pow(3,q,p0))%p0 for q in words['E'])
    # Count the overlap of the binary linear functionals in the seven rows.
    mat=[[(i&j).bit_count()%2 for j in range(1,8)] for i in range(1,8)]
    assert all(sum(mat[i][k]*mat[k][j] for k in range(7))==2+2*(i==j)
               for i,j in product(range(7),repeat=2))
    print("Independent Mobius reconstruction: all six hashes, two Gaussian identities, exact height, 49 valuations, 42 inert gates")


if __name__=='__main__':
    ap_controls()
    new_witness()
