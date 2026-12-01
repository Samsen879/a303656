from ast import Assign, Name, literal_eval, parse
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations, product
from math import factorial, gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path
from sys import argv, path


def switch():
    M=1512*43
    p0,q0,a,b,h=11497,11813,149,145,168
    assert a*p0-b*q0==h
    for d in (5,11,55,11*13,5*11*13):
        assert gcd(d,M*a*h)==1
        k=(-q0*pow(a*M,-1,d))%d
        for j in range(4*d):
            p,q=p0+b*M*j,q0+a*M*j
            assert (q%d==0)==((a*p-h)%(b*d)==0)==(j%d==k)
        P=p0+b*M*k
        assert gcd(P,M*b*d)==1
    assert (M*b*55,(-q0*pow(a*M,-1,55))%55)==(518502600,48)
    for ell in (5,7,11,13,17,19):
        # First-prime weight b/phi(b) and second-root density
        # yield exactly the two-linear-form correction.
        assert F(ell,ell-1)*F(ell-1,ell)/F(ell-2,ell-1)==F(ell-1,ell-2)
        assert 1/F(ell-2,ell-1)==F(ell-1,ell-2)
    for g in range(5,250):
        for G in range(4,g):
            ds=[d for d in range(1,g+1) if g%d==0]
            phi=lambda n:sum(gcd(j,n)==1 for j in range(1,n+1))
            # Cheap direct phi sum only over the omitted short part.
            assert 4*(g-sum(phi(e) for e in ds if e*e<=G))>=g
    r=lambda x:(1-x)**2/(4*(F(1,2)-x))
    assert r(F(1,3))==F(2,3) and r(F(1,4))==F(9,16)
    print("exact shared and unshared residue lifts, local correction and gcd tail allowance")


def trim(a):
    a=list(a)
    while a and not a[-1]:a.pop()
    return a


def rem(a,b):
    a=trim(a)
    while len(a)>=len(b):
        v=a[-1]/b[-1]
        j=len(a)-len(b)
        for i,x in enumerate(b):a[i+j]-=x*v
        a=trim(a)
    return a


def res(a,b):
    m,n=len(a)-1,len(b)-1
    if n==0:return b[0]**m
    if m<n:return (-1)**(m*n)*res(b,a)
    r=rem(a,b)
    if not r:return 0
    return (-1)**(m*n)*b[-1]**(m-len(r)+1)*res(b,r)


def aligned():
    path.insert(0,"sources/1965")
    with redirect_stdout(StringIO()):
        b=run_path("sources/1965/rank7_theta_binomial_joint.py")
    path.pop(0)
    c=b["c"]
    JX,G,R,t=b["JX"],c.G,b["R"],c.t
    ev=b["ev"]
    omega=abs(res(list(map(F,G)),list(map(F,JX))))
    assert omega.denominator==1 and omega.numerator.bit_length()==9776
    e0,e1=gcd(JX[0],t*G[0]),gcd(G[0],ev(R,1))
    S=c.J[0]*e0*e1*omega.numerator
    assert (e0,e1,S.bit_length(),b["D"]%omega.numerator)==(75,39,9887,0)
    H=lambda x:(t-x)*ev(G,x)*ev(JX,x)
    p=43
    ks=[x for x in range(p) if ev(R,x)%p==0]
    assert ks==[37]
    rs=[x for x in range(p) if pow(x,7,p)==37]
    assert len(rs)==7 and 3 in rs and (H(3)%p,pow(H(3),21,p))==(33,42)
    assert [x for x in rs if ev(G,x)%p==0]==[20]
    assert [x for x in rs if ev(JX,x)%p==0]==[12]
    # Lift the simple R root at the veto prime independently.
    r=ks[0]
    z=(r-ev(R,r)*pow(ev([i*x for i,x in enumerate(R) if i],r),-1,p*p))%(p*p)
    assert ev(R,z)%(p*p)==0 and z%p==r
    p,x,k=173,136,20902
    assert pow(x,7,p*p)==k and ev(R,k)%p==0 and ev(R,k)%(p*p)
    assert (ev(G,x)//p%p,ev(JX,x)//p%p)==(79,62)
    assert pow(H(x)//(p*p),(p-1)//2,p)==1
    # The degree-six factor's square test via its norm determinant,
    # independent of exponentiation by (p^6-1)/2 in the extension.
    f=[pow(x,6-i,p) for i in range(7)]
    q0=c.remainder(c.mul([t,-1],c.mul(G,JX)),f,p)
    cols=[c.remainder([0]*j+q0,f,p) for j in range(6)]
    rows=[v+[0]*(6-len(v)) for v in cols]
    D=1
    for j in range(6):
        i=next(i for i in range(j,6) if rows[i][j])
        if i!=j:
            rows[i],rows[j]=rows[j],rows[i]
            D=-D
        u=rows[j][j]
        D=D*u%p
        for i in range(j+1,6):
            m=rows[i][j]*pow(u,-1,p)%p
            rows[i]=[(v-m*w)%p for v,w in zip(rows[i],rows[j])]
    assert D and pow(D,(p-1)//2,p)==1
    print("exact Euclidean aligned resultant and both 43 and 173 local factors")


def frozen():
    vals={}
    for node in parse(Path("sources/1885/check.py").read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            key=node.targets[0].id
            if key in ("E","S","BASE"):
                vals[key]=literal_eval(node.value)
    return tuple(vals[k] for k in ("E","S","BASE"))


def blocks():
    def add(a,b):return a[0]+b[0],a[1]+b[1]
    def mul(a,b):return a[0]*b[0]+10*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def pm(a,b):
        c=[(0,0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]=add(c[i+j],mul(x,y))
        return c
    def norm(f):return sum(abs(x)+4*abs(y) for x,y in f)
    def expand(f,d):return [f[i//d] if i%d==0 else (0,0) for i in range(d*(len(f)-1)+1)]
    f=[(1,0),(0,1),(5,0),(0,2),(7,0),(0,2),(5,0),(0,1),(1,0)]
    g=[(a,-b) for a,b in f]
    polys=[f,g,expand(f,2),expand(g,2)]
    L=pm(f,g)
    assert L==[(1 if i%8==0 else -1 if i%8==4 else 0,0) for i in range(17)]
    P=pm(L,expand(L,2))
    P2=pm(P,P)
    assert len(P)==49 and P2[0]==P2[-1]==(1,0)
    for i in range(4):
        q=[(1,0)]
        for j,r in enumerate(polys):
            if j!=i:q=pm(q,pm(r,r))
        assert norm(q)<2**36
    assert 96*36+factorial(96).bit_length()<4128
    assert norm(P2)+1<2**49
    assert 8352+33+128*49<20000 and 2*(20006+50)<41000
    E,S,(x,z)=frozen()
    assert E//8>82002 and E%64==S%64==0 and x>2**25
    def epow(n,p):
        # Use a left-to-right norm-one recurrence.
        r=(1,0)
        for b in bin(n)[2:]:
            r=tuple(k%p for k in mul(r,r))
            if b=="1":r=tuple(k%p for k in mul(r,(19,6)))
        return r
    for p,order,want in ((98561,80,[-1,1]),(4481,40,[-1,1])):
        m=p*p
        root=next(r for r in range(1,p) if r*r%p==10)
        root=(root-(root*root-10)*pow(2*root,-1,m))%m
        x,y=epow(E//8,m)
        found=[]
        for r in (root,-root):
            t=(x+r*y)%m
            assert pow(t,order,p)==1 and all(pow(t,order//q,p)!=1 for q in (2,5))
            indices=[i for i,a in enumerate(polys)
                if sum((u+v*r)*pow(t,k,m) for k,(u,v) in enumerate(a))%p==0]
            assert len(indices)==1 and (40,40,80,80)[indices[0]]==order
            assert sum((u+v*r)*pow(t,k,m) for k,(u,v) in enumerate(polys[indices[0]]))%m
            found.append(indices[0])
        assert len(set(found))==2
    print("exact cyclotomic multiplication, column norms, exponent budget and both literal block locations")


def fractions():
    f=Path("sources/1963/check.py")
    s=f.read_text()
    env={}
    exec(compile(s[:s.index('def products(qs):')],str(f),"exec"),env)
    blocks,N,jobs=env["blocks"],env["N"],env["jobs"]
    assert [n for _,n in blocks]==[5168,15504,46512,139536]
    assert N==81394436149 and len(jobs)==28
    assert all(gcd(w,q)==1 for (w,_),(q,_) in combinations(blocks,2))
    for (w,m),(q,n) in combinations(blocks,2):
        g=gcd(m,n)
        assert w%m==q%n==1 and gcd(g,N)==1
    # Validate the implemented reconstruction against exhaustive
    # rational residues at small moduli, including both endpoints.
    exec(compile(s[s.index('def cf(r,n):'):s.index('count = Counter()')],str(f),"exec"),env)
    checked=0
    for n in (31,47,79,101,143):
        for r in range(n):
            independent={(t,v) for v in range(1,n//2+1)
                         for t in [r*v%n] if 0<2*t*v<n and gcd(t,v)==1}
            assert set(env["cf"](r,n))==independent
            checked+=len(independent)
    w=224314615722209
    assert gcd(w,blocks[0][0]*blocks[1][0])==1
    print("all six order pairs and 28 jobs; exhaustive rational reconstruction controls",checked)


{"1962":switch,"1965":aligned,"1964":blocks,"1963":fractions}[argv[1]]()
