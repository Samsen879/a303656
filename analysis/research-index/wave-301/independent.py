"""Independent controls for the bounded join, H91 branches, and Q4 budgets."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
import sys


ROOT=Path(__file__).resolve().parent


def join():
    # Use only pinned menu construction. The new join and all classifications are separate.
    file=ROOT/"sources/2437/replay.py"
    prefix,sep,rest=file.read_text().partition("unclipped,clipped = [],[]")
    assert sep
    sys.argv=[str(file),str(ROOT/"sources/2419")]
    env={}
    exec(compile(prefix,str(file),"exec"),env)
    left,right=env["left"],env["right"]
    ps,e,mark=(29,1181),env["E"],env["marks"]
    pows={p:[pow(3,h,p*p) for h in e] for p in ps}
    base=[env["base"][i] for i in range(2)]
    for p,j,expected in zip(ps,mark,(50,2354)):
        b=env["bad"][ps.index(p)]
        v=pows[p]
        flags=[(i&j).bit_count()%2 for i in range(1,8)]
        total=0
        # Use a different scalar: u (rather than N=26u).
        for u in range(p*p):
            zz=(u*u-v[flags.index(1)])%p
            if zz:
                continue
            y=u*u%(p*p)
            good=all((y-x)%(p*p) and ((y-x)%p==0)==bool(f)
                     for x,f in zip(v,flags))
            assert good==((26*u)%(p*p) not in b)
            total+=good
        assert total==expected

    ix=defaultdict(list)
    for j,row in enumerate(right):
        ix[(row[4],row[0]%29)].append(j)
    before,after=[0]*4,[0]*4
    survivors=Counter()
    pos=neg=False
    Fm,I=env["F"],env["I"]

    def literal_norms(row, other, U):
        a,b=row[-2:]
        d,t=other[-2:]
        v,w=b-13*a,t-13*d
        x,y=(3*v+2*w)//26,(3*w-2*v)//26
        assert (26*x,26*y)==(3*v+2*w,3*w-2*v)
        assert U==env["B"]+2*(x*x+y*y)
        def twice_product(x,y,a,b):
            return 2*(x*a-y*b),2*(x*b+y*a)
        low=twice_product(x,y,x+3*a+2*d,y-2*a+3*d)
        high=twice_product(x+3*a,y-2*a,x+2*d,y+3*d)
        assert sum(t*t for t in low)==U*U-env["B"]**2
        assert sum(t*t for t in high)==U*U-env["C"]**2
        assert tuple(y-x for x,y in zip(low,high))==(24*a*d,10*a*d)

    for row in left:
        M=row[0]
        for t in base[0]:
            for j in ix[row[4],(t-M)%29]:
                s=right[j]
                N=M+s[0]
                if N%1181 not in base[1]:
                    continue
                U,rr=divmod(N,26)
                assert rr==0 and U%64==27 and U%3==2 and env["B"]<U
                bad29,bad1181=(any((pow(U,2,p*p)-x)%(p*p)==0 for x in pows[p]) for p in ps)
                height=U<=env["V"]
                for b,c in zip((True,bad1181,bad29,bad29 and bad1181),range(4)):
                    before[c]+=b
                    after[c]+=b and height
                tag=U%2**32
                if tag==1922948251:
                    assert height and not bad29 and bad1181
                    assert (pow(U,2,1181**2)-pow(3,e[1],1181**2))%1181**2==0
                    assert (pow(U,2,23)-pow(3,e[2],23))%23==0
                    literal_norms(row,s,U)
                    neg=True
                if not height or bad29 or bad1181:
                    continue
                inert={(p,i) for p in I for i,h in enumerate(e,1) if (pow(U,2,p)-pow(3,h,p))%p==0}
                rows=[]
                for i,p in enumerate(Fm,1):
                    values=[(pow(U,2,p*p)-pow(3,h,p*p))%(p*p) for h in e]
                    if all(x!=0 and (x%p==0)==bool((i&j).bit_count()%2)
                           for j,x in enumerate(values,1)):
                        rows.append(p)
                if not inert:
                    survivors[len(rows)]+=1
                if tag==1363347227:
                    assert not inert and rows==[1181,29,53]
                    assert row[3]==22610 and s[3]==21279
                    literal_norms(row,s,U)
                    pos=True
    assert before==[1584,8,234,2] and after==[1273,6,191,2] and pos and neg
    assert survivors=={2:289,3:27}
    print("both exact residues, independent direct bounded join, 1078 valid, 316 inert survivors, two tags")


def h91():
    E=int((ROOT/"sources/2438/E.txt").read_text())
    S=int((ROOT/"sources/2438/S.txt").read_text())
    g=gcd(E,S)
    C=S//(657*g)
    l=g*C
    a,b=17545104,77449
    assert 2*a-356*b==7518364 and a*a-356*a*b+49284*b*b==119702367086724
    assert 55367==13*4259 and C%55367==0
    assert [9*j for j in (1,13,4259,55367)]==[9,117,38331,498303]
    x,y=39480499,2496966
    assert x*x-250*y*y==1
    def pell(j,d):
        def mul(u,v):
            return ((u[0]*v[0]+250*u[1]*v[1])%d,(u[0]*v[1]+u[1]*v[0])%d)
        q,v=(1,0),(2*x*x-1,2*x*y)
        while j:
            if j%2:
                q=mul(q,v)
            v=mul(v,v)
            j//=2
        return q
    def tr(k,m):
        return 2*pell(k,m)[0]%m
    def ff(t):
        return t*t+356*t+49284
    d=b*ff(356)
    assert gcd(tr(3*l,d)+1,d)==1
    assert pell(1,3)==(1,0) and ff(2)%3
    p=189377
    assert all(p%k for k in range(2,isqrt(p)+1))
    O=E+181*(S//1503)
    origins=[O+j*p*(S//3) for j in range(3)]
    assert all(gcd(o,S)==g for o in origins)
    mod=p*p
    assert len({pell(3*o,mod) for o in origins})==1
    assert tr(3*O,mod)==23988891544
    residues=[ff(tr(o,mod))%mod for o in origins]
    assert residues==[19246573887,277789950,16339432150]
    assert [gcd(v,mod) for v in residues]==[p,1,1]
    def f3(u):
        return u*u-7518364*u+119702367086724
    assert (prod(residues)-f3(tr(3*O,mod)))%mod==0
    assert gcd(ff(tr(E,mod)),mod)==gcd(f3(tr(3*E,mod)),mod)==1
    # Confirm that the linear branch reader keeps the full surviving valuation.
    assert gcd(gcd(f3(tr(3*O,mod)),mod),tr(3*O,mod)-a-b*tr(O,mod))==p
    print("H91 cubic trace norm coefficients, exceptional unit and exact three-branch 189377 control")


def q4():
    d,r,k=F(29,2000),F(1,40),F(1,5)
    J=F(1,4)
    diagonal=d-F(1,20)
    short=F(5,4)*d-F(3,20)+J/2
    assert (diagonal,short)==(-F(71,2000),-F(11,1600))
    assert F(3,10)-F(5,2)*d==F(211,800)
    assert F(5,4)*d-F(3,20)+F(11,80)==F(9,1600)
    assert 10*d<F(1,2) and F(1,2)-2*r-(k-r)==F(11,40)
    for p in (5,13,17,29,37):
        roots={i for i in range(p) if i*i%p==p-1}
        assert len(roots)==2
        for a in range(1,p):
            poles={(v-u)*a%p for u in roots for v in roots}
            assert poles=={r for r in range(p) if r*(r*r+4*a*a)%p==0}

    # Derive the shared fiber from e modulo 5 and lift c modulo 125.
    fibers=set()
    for e in range(5):
        c=(25*e-4)%125
        n=36*(625+1)+c*c+e*e-48
        m=n*pow(4,-1,5)%5
        if m*(m+24)%5==0:
            fibers.add(c)
    assert fibers=={21,96,121}
    print("Brun-wide exponent arithmetic, local pole collision locus, full-depth shared fiber")


if __name__=="__main__":
    if len(sys.argv)>1:
        {"join":join,"h91":h91,"q4":q4}[sys.argv[1]]()
    else:
        join()
        h91()
        q4()
