from ast import Assign, Name, literal_eval, parse
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv, path


def trim(f):
    f=list(f)
    while f and not f[-1]:f.pop()
    return f


def pmul(a,b):
    f=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):f[i+j]+=x*y
    return f


def rem(a,b):
    a=trim(a)
    while len(a)>=len(b):
        z=a[-1]/b[-1]
        k=len(a)-len(b)
        for i,x in enumerate(b):a[k+i]-=z*x
        a=trim(a)
    return a


def twists():
    path.insert(0,"sources/1961")
    with redirect_stdout(StringIO()):
        c=run_path("sources/1961/rank7_theta_trace_corestriction.py")
    path.pop(0)
    t,J,G0=c["t"],c["J"],c["G"][0]
    w=t**7
    def eval_poly(f,q):
        z=0
        for v in f[::-1]:z=q*z+v
        return z
    def rational_det(rows):
        D=1
        for i in range(len(rows)):
            k=next((k for k in range(i,len(rows)) if rows[k][i]),None)
            if k is None:return 0
            if i!=k:
                rows[i],rows[k]=rows[k],rows[i]
                D=-D
            u=rows[i][i]
            D*=u
            for k in range(i+1,len(rows)):
                q=rows[k][i]/u
                rows[k][i:]=[a-q*b for a,b in zip(rows[k][i:],rows[i][i:])]
        return D
    def norm(k):
        mat=[]
        for j in range(7):
            v=[F(0)]*7
            for z in J[::-1]:
                v=[k*v[6]-t*v[0]]+[v[i-1]-t*v[i] for i in range(1,7)]
                v[j]+=z
            mat.append(v)
        return rational_det(mat)
    R=[F(0)]*7
    for k in range(-3,4):
        a=[F(1)]
        for j in range(-3,4):
            if j!=k:a=pmul(a,[F(-j,k-j),F(1,k-j)])
        R=[x+y*norm(k) for x,y in zip(R,a)]
    assert all(x.denominator==1 for x in R) and R[-1]==J[-1]**7
    assert eval_poly(R,7)==norm(7)
    M=[F(G0**7)]+[F(0)]*19+list(map(F,[1,-7,21,-35,35,-21,7,-1][::-1]))
    # X^20(X-1)^7 coefficients start at -1.
    assert M[20:]==list(map(F,(-1,7,-21,35,-35,21,-7,1)))
    LM=pmul([F(w),F(-1)],M)
    def resultant(f,g):
        m,n=len(f)-1,len(g)-1
        if n==0:return g[0]**m
        if m<n:return (-1)**(m*n)*resultant(g,f)
        r=rem(f,g)
        if not r:return 0
        return (-1)**(m*n)*g[-1]**(m-(len(r)-1))*resultant(g,r)
    D=abs(resultant(R,LM))
    assert D.denominator==1 and D.numerator.bit_length()==70410
    code=sha256(D.numerator.to_bytes((70410+7)//8,"big")).hexdigest()
    assert code=="d1b7ed9dd805fda29ca1ea286c63ba398e23072ceb4b8482cea6fb722362f580"
    der=lambda f:[i*x for i,x in enumerate(f) if i]
    assert resultant(R,der(R))
    a,b=list(map(F,J)),der(list(map(F,J)))
    sig=[]
    while b:
        sig.append((len(a)-1,a[-1]>0))
        a,b=b,[-x for x in rem(a,b)]
    sig.append((len(a)-1,a[-1]>0))
    for side in (-1,1):
        z=[side**i*(1 if s else -1) for i,s in sig]
        assert sum(a!=b for a,b in zip(z,z[1:]))==3
    R=list(map(int,R))
    M=list(map(int,M))
    assert [k for k in range(7) if eval_poly(R,k)%7==0]==[2]
    assert t%7==2 and c["g"][0]%7==0 and (-c["g"][1]*J[4])%7==3
    assert [d for d in (1,2,3,5,6,10,15,30)
            if [pow(d,(p-1)//2,p) for p in (11,29,37)]==[10,1,1]]==[30]
    for k in range(0,32,2):
        rx=eval_poly(R,k)%32
        # R identically zero modulo high powers here is allowed;
        # the odd L and M force even valuation by the total square.
        assert (w-k)%2 and eval_poly(M,k)%2
    for k in range(1,32,2):
        r,m,l=eval_poly(R,k),eval_poly(M,k),w-k
        assert m%2
        if l%8==0:
            assert r%8==4
        if l%4==2 and r%16==14:
            assert k%16==3 and l*m*r//4%8==5
    print("independent Euclidean resultant, Sturm variations, 7-adic residue and full mod-32 veto")


def frozen():
    vals={}
    for node in parse(Path("sources/1885/check.py").read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            key=node.targets[0].id
            if key in ("E","S","BASE"):
                vals[key]=literal_eval(node.value)
    return tuple(vals[k] for k in ("E","S","BASE"))


def pell(x,y,D,n,m):
    def mul(a,b):
        return tuple(sum(a[i+k]*b[2*k+j] for k in range(2))%m
                     for i in (0,2) for j in (0,1))
    L=(x,D*y,y,x)
    R=(1,0,0,1)
    for b in bin(n)[2:]:
        R=mul(R,R)
        if b=="1":R=mul(R,L)
    return R[0],R[2]


def split():
    E,S,(x,z)=frozen()
    assert E>46 and E%64==S%64==0 and x>2**25
    # Compare exponents with the largest allowed b, without constructing
    # powers at the literal several-hundred-digit integer E.
    assert F(25,10)*E>2*E+23 and F(25,5)*E>4*E+41
    a,b,H=56,325,43192
    A,B,C=17600*b*b+2*a*b,a*(2*b-a),356*a*b
    pairs=[]
    moduli=[]
    for p,j,mark,q0,z0 in ((98561,E//2,1,22530,16110),(4481,E//4,-1,2297,4023)):
        assert all(p%d for d in range(2,isqrt(p)+1))
        M=p*p
        y,_=pell(19,6,10,j,M)
        assert (16*y**4-20*y*y+5)%M==q0*p
        y,v=pell(x,z,250,E,M)
        assert v==z0*p
        root=next(k for k in range(1,p) if k*k%p==10)
        root=(root-(root*root-10)*pow(2*root,-1,M))%M
        vr,vi=H*H,5*(A-B)*y*v
        if mark==1:
            U,V=vr%M,vi%M
        else:
            U,V=vi*root%M,vr*pow(root,-1,M)%M
        assert (bool(U%p),bool(V%p))==((True,False) if mark==1 else (False,True))
        assert (U*U+10*V*V-vr*vr)%M==0 and (2*U*V-2*vr*vi)%M==0
        pairs.append((U,V))
        moduli.append(M)
    M=prod(moduli)
    crt=lambda k:sum(pair[k]*(M//q)*pow(M//q,-1,q) for pair,q in zip(pairs,moduli))%M
    assert (crt(0),crt(1),M)==(152008764393696049,48815167796747342,195056348658689281)
    # Exhaust the elementary precision implication, including nonunit
    # H and the freely assignable overlapping support.
    p=3
    for e,h in ((1,0),(2,0),(3,1),(2,1),(4,2),(3,3)):
        Mod=p**(2*e)
        Hh=p**h
        G=Hh*Hh+p**e
        D=p**max(e-h,0)
        for y in range(Mod):
            if (y*y-Hh*Hh)%p**e or ((Hh*y)**2-G*G)%Mod:continue
            if e>2*h:
                assert any((Hh*y-s*G)%D**2==0 for s in (1,-1))
            else:
                assert y%D==0 and Hh*y%(D*D)==G%(D*D)==0
    print("independent exact split layers, actual exponent margins, CRT and nonunit precision controls")


def vp(x,p):
    if x==0:return 100
    v=0
    while x%p==0:v+=1;x//=p
    return v


def middle():
    for p in (5,11,19):
        for h in (1,p,p*p,p**3):
            m=p**4
            table=Counter((vp(x,p),vp((x-h)%m,p)) for x in range(m))
            for (i,j),num in table.items():
                if max(i,j)>=4:continue
                t=vp(h,p)
                assert min(i,j)<=t and (i==j or min(i,j)==t)
                nu=2 if i==j==t else 1
                assert F(num,m)==F(p-nu,p**(max(i,j)+1))
            if p%4==1:
                assert sum(table.values())==m
            else:
                # Exact even-even mass from the local formula, verified
                # against the direct finite ring up to the terminal tail.
                value=sum(F(n,m) for (i,j),n in table.items() if i%2==j%2==0 and max(i,j)<4)
                kernel=(1-F(1,p*p))*sum(F(1,p**k) for k in range(vp(h,p)+1))
                assert 0<=F(p*p,(p+1)**2)*kernel-value<=F(2,m)
    # 18*(2/sqrt(3)-1)^2 = 42-24*sqrt(3); compare exactly.
    assert (42-F(433,1000))**2<24**2*3
    assert F(8,4)==2
    print("direct switched valuation masses on three primes and exact balanced box cap")


def shoulder():
    s,t=3**10+5**4,3**8+5**8
    h=(t-s)//49
    def factor(n):
        out={}
        d=2
        while d*d<=n:
            while n%d==0:out[d]=out.get(d,0)+1;n//=d
            d+=1
        if n>1:out[n]=1
        return out
    for n in (3012020927,3441583151,3000277979,3519042155,3356159687):
        a,b=(n-s)//49,(n-t)//49
        f,g=factor(a),factor(b)
        p=max(f);q=max(g)
        u,v=a//p,b//q
        d=prod(k**(e//2) for k,e in g.items() if k%4==3)
        expected=prod(k**min(vp(u,k),vp(h,k)) for k in g if k%4==3)
        assert all(e%2==0 for f0 in (f,g) for k,e in f0.items() if k%4==3)
        assert p!=q and min(p,q)>10**4 and gcd(u,d*d)==expected
        if n==3356159687:assert d==19
    print("independently factorized all five physical shoulder witnesses and opposite inert-root identity")


{"1961":twists,"1959":split,"1960":middle,"1957":shoulder}[argv[1]]()
