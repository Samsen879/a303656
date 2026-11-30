import ast
from itertools import permutations, product
from math import gcd, isqrt, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def literal(name):
    tree = ast.parse((ROOT/"sources/pr-213/verify_nine.py").read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError(name)

def factor(n):
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            yield p, e
        p += 1 if p == 2 else 2
    if n > 1:
        yield n, 1

def matmul(a, b, modulus):
    return tuple(sum(a[i*2+k]*b[k*2+j] for k in range(2)) % modulus
                 for i in range(2) for j in range(2))

def matrix(exponent, modulus):
    identity = (1,0,0,1)
    base = (39480499,250*2496966,2496966,39480499)
    a = identity
    for bit in bin(exponent)[2:]:
        a = matmul(a,a,modulus)
        if bit == "1":
            a = matmul(a,base,modulus)
    return a

def pell_target(z):
    return 500*z**4+180*z*z

def verify_frozen():
    source_rows = literal("ROWS")
    tree = ast.parse((ROOT/"sources/pr-1354/verify.py").read_text())
    supplied = next(ast.literal_eval(node.value) for node in tree.body if
                    isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="rows" for t in node.targets))
    assert tuple(supplied) == tuple(source_rows)
    congruences = [(0,25034856)] + [(r,n) for _,_,_,r,n in source_rows]
    local = {}
    for r,n in congruences:
        for p,e in factor(n):
            q = p**e
            before,s = local.get(p,(1,0))
            assert (r-s)%min(before,q)==0
            if q>before:
                local[p]=(q,r%q)
    M = lcm(*(n for _,n in congruences))
    R = sum(r*(M//q)*pow(M//q,-1,q) for q,r in local.values())%M
    assert 0<R<M and R%2==M%2==0 and all(R%n==r for r,n in congruences)
    assert 39480499**2-250*2496966**2==1
    assert matrix(R,4)==matrix(M,4)==(1,0,0,1)
    assert matrix(R,25)[0]==1 and matrix(M,25)==(1,0,0,1)
    crt = {}
    for c,d,p,r,N in source_rows:
        assert list(factor(p))==[(p,1)] and p%4==3
        y,_,w,_=matrix(R,p*p)
        assert M%N==0 and matrix(M,p*p)==(1,0,0,1)
        residue=(c*pell_target(2*y*w)+d)%(p*p)
        assert 0<residue<p*p and residue%p==0
        crt[c,d]=residue
    assert len(crt)==24
    for p in (3,7,11,19,23,31):
        assert matrix(R,p*p)==matrix(M,p*p)==(1,0,0,1)
    forms = {(1,d) for d in literal("D")} | {(2,d) for d in range(-31,90,4)}
    fixed = 0
    whole = 0
    for c,d in forms-crt.keys():
        if (c,d)==(1,43):
            assert d%4==3
            whole+=1
        else:
            assert any(p in (3,7,11,19,23,31) and e in (1,3) for p,e in factor(abs(d)))
            fixed+=1
    assert len(forms)==47 and (fixed,whole)==(22,1)
    p=4259
    assert R%1209556==40 and crt[2,73]==p*4017
    # Evaluate at the small congruent exponent from the actual original row.
    y,_,w,_=matrix(40,p*p)
    t=pell_target(2*y*w)%(p*p)
    assert (2*t+73)%(p*p)==17108403==p*4017
    print("frozen CRT digits",len(str(R)),len(str(M)),"negative split",len(crt),fixed,whole)
    print("e73 original 2t+73",p,y,w,t,crt[2,73])

def verify_coordinate_class():
    b,d1,d2=271,92845,232355
    assert d1*d2==4*b**4-18*b*b-11 and (d1+d2)%(80*b)==0
    z=(d1+d2)//(20*b)
    x=50*z*z+9-4*b*b
    twice_h=d2-d1
    t=pell_target(z)
    assert x*x+twice_h*twice_h==5*(t+25)
    assert (x,twice_h)==(-113755,139510)
    assert (x,twice_h)==(2*(-17600)-78555,-17600+2*78555)
    assert (-17600)**2+78555**2==t+25
    n=1+250*z*z
    assert z==60 and 948**2<n<949**2
    assert list(factor(2039))==[(2039,1)] and 2040%400==40
    assert [2*q for q in range(4) if (2*q)**2%8==3]==[]
    print("coordinate recovery",z,x,twice_h,t+25,"non-Pell",n)

def norm(z):
    return sum(t*t for t in z)

def repeated_label_grid():
    for x,u,y,z in product(range(-2,5),repeat=4):
        s=y-7*z
        a,b=x*x-u*u+48*z*z+22*z*s,8*z*z-2*z*s
        first=(z*a-s*b-2*z*s*s,z*b+s*a)
        second=(z*a-s*b,z*b+s*a)
        third=(z*a+s*b,z*b-s*a)
        assert norm(second)-norm(first)==norm(third)-norm(first)==4*z*z*s*s*(x*x+y*y-u*u-z*z)
        assert (third[0]-second[0],third[1]-second[1])==(2*s*b,-2*s*a)
    assert [h+norm(z) for h,z in zip((26,2,2),((-5,-1),(-7,-1),(5,-5)))]==[52]*3
    # Two minors with the independent third coordinate recover -D^2 in sum.
    for j,k,m in permutations(range(3)):
        for D,mu in product((-7,-1,1,7),range(-9,10)):
            diag=[0]*3
            diag[j],diag[k],diag[m]=D-mu,mu,-D
            assert diag[j]*diag[m]+diag[k]*diag[m]==-D*D
    print("repeated-label polynomial grid",7**4,"all six rank permutations")

if __name__=="__main__":
    verify_frozen()
    verify_coordinate_class()
    repeated_label_grid()
