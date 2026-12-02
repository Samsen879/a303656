from ast import Assign, Name, literal_eval, parse
from bisect import bisect_left, bisect_right
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv, path


def mat_power(x,y,D,n,p):
    def mul(a,b):
        return tuple(sum(a[i+k]*b[2*k+j] for k in range(2))%p
                     for i in (0,2) for j in (0,1))
    L=(x,D*y,y,x)
    R=(1,0,0,1)
    for b in bin(n)[2:]:
        R=mul(R,R)
        if b=="1":R=mul(R,L)
    return R[0],R[2]


def fifth():
    vals={}
    for node in parse(Path("sources/1885/check.py").read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            key=node.targets[0].id
            if key in ("E","S","BASE"):
                vals[key]=literal_eval(node.value)
    E,S,(gx,gz)=(vals[k] for k in ("E","S","BASE"))
    U=lambda x:16*x**4-12*x*x+1
    Q=lambda x:16*x**4-20*x*x+5
    for j in range(1,20):
        m=10**12+39
        x,y=mat_power(19,6,10,j,m)
        X,Z=mat_power(gx,gz,250,j,m)
        assert (x*Q(x)-X)%m==(y*U(x)-5*Z)%m==0
        assert (U(2*x*x-1)-U(x)*Q(x))%m==0
    for p,z0 in ((29,11),(59,44)):
        a,y=mat_power(19,6,10,E,p)
        assert y and U(a)%p==0
        m=E//64
        a,y=mat_power(19,6,10,2*m,p)
        assert U(a)%p==0
        for i in range(1,6):
            assert Q(mat_power(19,6,10,(1<<i)*m,p)[0])%p
        assert mat_power(gx,gz,250,S,p*p)==(1,0)
        assert mat_power(gx,gz,250,E,p*p)==(1,z0*p)
    p=31
    mod=p**4
    def newton(n,r):
        m=p
        while m<mod:
            m=min(mod,m*m)
            r=(r-(r*r-n)*pow(2*r,-1,m))%m
        assert (r*r-n)%mod==0
        return r
    w=newton(10,14)
    a,b,H=56,325,43192
    A,B,C=17600*b*b+2*a*b,a*(2*b-a),356*a*b
    x,z=mat_power(gx,gz,250,2*E,mod)
    assert mat_power(gx,gz,250,E,p**3)==(1,25*p*p)
    scalar=(A+B)*x+C
    radical=5*(A-B)*z
    f=newton(scalar+radical*w,H%p)
    g=newton(scalar-radical*w,H%p)
    roots=[((f+i*g)*pow(2,-1,mod)%mod,(f-i*g)*pow(2*w,-1,mod)%mod)
           for i in (1,-1)]
    assert roots==[(43192,139345),(431489,776854)]
    assert all((x*x+10*y*y-scalar)%mod==0 and (2*x*y-radical)%mod==0 for x,y in roots)
    print("exact fifth and doubling identities, actual 29/59 low layers, both 31-adic directions")


def marks():
    def prime(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
    # Exhaust exactly the algebraic gcd gate among bounded true tuples;
    # these synthetic tuples test all mark patterns, independently of labels.
    n=0
    for p,q in combinations([p for p in range(31,90) if prime(p) and p%4==1],2):
        for u,v in product(range(1,31),repeat=2):
            h=p*u-q*v
            if not h:continue
            d=gcd(u,v)
            assert gcd(u,h)==gcd(v,h)==d and gcd(u*v//(d*d),h//d)==1
            n+=1
    s,t=3**10+5**4,3**8+5**8
    h=(t-s)//49
    # Independently discover real/native fixtures on the same finite cell
    # by searching the switched prime parameter on the complete progression.
    for r,u,v in product((71,179),(5,41),(13,41)):
        if (u,v) not in ((5,13),(41,41)):continue
        g=gcd(u,v)
        a,b=u//g,v//g
        d=h//g
        P0=d*pow(a,-1,b)%b if b>1 else 0
        Q0=(a*P0-d)//b
        n0=s+49*u*P0
        step=49*u*b
        # n == r mod 216 and n-s ==49 mod 343.
        k0=(r-n0)*pow(step,-1,216)%216
        n0+=step*k0
        P0+=b*k0
        Q0+=a*k0
        step*=216
        k0=(s+49-n0)//49*pow(step//49,-1,7)%7
        n0+=step*k0
        P0+=b*216*k0
        Q0+=a*216*k0
        step*=7
        start=(3*49*10**8//5-n0)//step+1
        finish=(4*49*10**8//5-n0)//step
        for j in range(start,finish+1):
            N=n0+j*step
            p=P0+j*b*1512
            q=Q0+j*a*1512
            if p%4==q%4==1 and N%43!=s%43 and prime(p) and prime(q):
                assert N==s+49*p*u==t+49*q*v
                assert (N%216,(N-s)%343,(N-t)%343)==(r,49,49)
                assert min(p,q)>10**4 and p!=q
                break
        else:raise AssertionError((r,u,v))
    print(n,"exhaustive gcd controls and four independently searched literal mark fixtures")


def shelves():
    # Execute only the frozen constant/ordered-atom setup, then the
    # separately named plus catalogue construction; skip the two original
    # enumerators. Rebuild all candidate sets by new scans below.
    file=Path("sources/1953/check.py")
    src=file.read_text()
    env={}
    exec(compile(src[:src.index('tally,shelves')],str(file),"exec"),env)
    exec(compile(src[src.index('rp = refine'):src.index('# Exact product comparison')],str(file),"exec"),env)
    A,S,B,V,C,lo,hi,a0,moves,free,Fp,I,E=(env[k] for k in
           ("A","S","B","V","C","lo","hi","a0","moves","free","F","I","E"))
    assert {(169*d*d+113*pow(d*d,-1,128))%128 for d in range(1,128,2)}=={26}
    def options(ell,p):
        # Allow exactly the two signs of U, from the two identities
        # (13d +/- S/d)^2 = 26U-T_A +/-26S.
        return [s for s in (-1,1) if
                all(pow(v%p,(p-1)//2,p)!=p-1 for v in (26*s-ell-26*S,26*s-ell+26*S))]
    unique=set()
    rows=Counter()
    sh=Counter()
    live=[]
    for size in range(len(moves)+1):
        for picked in combinations(range(len(moves)),size):
            mm=[(i,e) for k in picked for i,e in moves[k]]
            if len({i for i,_ in mm})!=len(mm):continue
            z=a0*prod(free[i] for i,e in mm if e==1)//prod(free[i] for i,e in mm if e==-1)
            assert A%z==0 and z not in unique
            unique.add(z)
            left,right=0,22611
            while left<right:
                k=(left+right)//2
                if z*3**k<lo:left=k+1
                else:right=k
            k=left
            flags=set()
            for k in range(k,min(k+3,22611)):
                a=z*3**k
                if a>hi:break
                ell=169*a*a+(A//a)**2
                p=tuple(p for p in Fp[-2:] if options(ell,p))
                if not p:continue
                rows["open"]+=1
                flags.add("open")
                W=26*V-ell
                if W<26*S:continue
                rows["height"]+=1
                flags.add("height")
                if ell%128!=36:continue
                rows["dyadic"]+=1
                flags.add("dyadic")
                assert p==(Fp[-1],) and 0<k<22610
                old=tuple(p for p in Fp[:5] if options(ell,p))
                rows[len(old)]+=1
                live.append((picked,k,a,ell,W))
            sh.update(flags)
    assert len(unique)==216 and sh=={"open":97,"height":86,"dyadic":22}
    assert rows=={"open":109,"height":86,"dyadic":22,2:3,3:12,4:7}
    assert len(live)==22
    L,R=env["L"],env["R"]
    # Direct floor divisions and full-size bisects, with no prefix
    # arithmetic. This recomputes the entire 20-block catalogue window.
    stats=Counter()
    witnesses=set()
    for picked,k,a,ell,W in live:
        J=isqrt(W*W-676*S*S)
        l=isqrt(-(-(W-J)//338)-1)+1
        h=isqrt((W+J)//338)
        for scale in (1,C):
            for x in L:
                xu=x*scale
                if xu>h:break
                first=bisect_left(R,-(-l//xu))
                last=bisect_right(R,h//xu)
                for y in R[first:last]:
                    d=xu*y
                    n=S//d
                    T=ell+169*d*d+n*n
                    assert 26*B<T<=26*V and T%Fp[-1] not in (26,Fp[-1]-26)
                    stats["height"]+=1
                    U,r=divmod(T,26)
                    if r:continue
                    assert U%64==27 and U%3==2
                    s=A//a
                    sol=[]
                    for j in (-2,2):
                        u=3*s-j*n-13*(3*a-j*d)
                        v=j*s+3*n-13*(j*a+3*d)
                        if not (u%26 or v%26):
                            u,v=u//26,v//26
                            assert U==B+2*(u*u+v*v)
                            sol.append(j)
                    assert len(sol)==1
                    stats["coordinate"]+=1
                    if all((U*U-pow(3,e,p))%p for e,p in product(E,I)):
                        stats["inert"]+=1
                        witnesses.add((picked,k,U%2**32))
    assert stats=={"height":218,"coordinate":72,"inert":30}
    assert ((2,4,6,7),16048,2930169179) in witnesses
    print("independent exact shelves and catalogue floor-division replay",sorted(stats.items()))


def private():
    path.insert(0,"sources/1956")
    with redirect_stdout(StringIO()):
        c=run_path("sources/1956/rank7_theta_trace_corestriction.py")
    path.pop(0)
    t,J,G0=c["t"],c["J"],c["G"][0]
    w=t**7
    def norm(a,b):
        # Horner evaluation in the binomial quotient and rational
        # determinant via Gaussian elimination, not Bareiss.
        cols=[]
        for j in range(7):
            v=[F(0)]*7
            for x in J[::-1]:
                v=[v[6]*F(a,b)-t*v[0]]+[v[i-1]-t*v[i] for i in range(1,7)]
                v[j]+=x
            cols.append(v)
        d=F(1)
        for j in range(7):
            k=next((k for k in range(j,7) if cols[k][j]),None)
            if k is None:return 0
            if k!=j:
                cols[k],cols[j]=cols[j],cols[k]
                d=-d
            pivot=cols[j][j]
            d*=pivot
            for i in range(j+1,7):
                q=cols[i][j]/pivot
                cols[i][j:]=[x-q*y for x,y in zip(cols[i][j:],cols[j][j:])]
        v=d*b**6
        assert v.denominator==1
        return v.numerator
    M=lambda a,b:G0**7*b**27+a**20*(a-b)**7
    Delta=abs(M(w,1)*norm(w,1))
    assert Delta.bit_length()==7975
    assert sha256(str(Delta).encode()).hexdigest()=="1bdca9c27978ba462169660353039c02b5e1476e1c280d7c4dd1b14951cdd5e1"
    assert all(J[-1]%p for p in (29,37))
    v=0
    for x in J[::-1]:
        v=(v*(-t)+x)%11
    assert t*G0*v%11==1
    b=(29*37)**2
    for a,g,k in ((22,21,7),(374,1,3)):
        L=w*b-a
        assert gcd(a,b)==1 and gcd(L,Delta)==g
        assert g==1 or (L%9!=0 and L%49!=0)
        assert L//g%8==k and L*M(a,b)*norm(a,b)%128==16
    print("independent rational determinant, literal shared block classes and local unit residues")


{"1955":fifth,"1954":marks,"1953":shelves,"1956":private}[argv[1]]()
