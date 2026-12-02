"""Independent rational and modular checks for the Wave 272 audit."""
from ast import Assign, Constant, Name, parse
from collections import Counter
from fractions import Fraction as F
from math import ceil, isqrt, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "sources"


def log_series(x):
    # log(x) = 2 atanh((x-1)/(x+1)) on 1 <= x <= 2.
    t = (x-1)/(x+1)
    terms = sum((2*t**(2*j+1)/(2*j+1) for j in range(60)), F(0))
    return terms, terms + 2*t**121/(121*(1-t*t))


def log_interval(n):
    e = n.bit_length() - 1
    lo, hi = log_series(F(n,2**e))
    l2, h2 = log_series(F(2))
    return lo + e*l2, hi + e*h2


def root_interval(x, grid=10**20):
    v = isqrt(x.numerator*grid**2//x.denominator)
    return F(v,grid), F(v+1,grid)


def is_prime(p):
    return p > 1 and all(p % d for d in range(2,isqrt(p)+1))


def ledger():
    Z = 19*2**61
    W = isqrt(Z)
    scale = 148619*10**18
    theta = F(502294012804831,768000000000000)
    beta = F(5,4) - theta
    Y, irregular_p = 2**49, 1006003
    published_stop = 150000*prod((2,3,5,7,11,13,17,19,23,29))
    assert Y < published_stop
    assert is_prime(irregular_p) and is_prime(11)
    assert all(pow(3,p-1,p*p)==1 for p in (11,irregular_p))
    assert irregular_p**3 <= Z < irregular_p**4
    # T(Y)/Y < 28*Y^(-7/4) + 16*Y^-2. A distinct safe
    # dyadic fence, 2^(-85-1/2) < 3/(4*2^85), is sufficient.
    rare = scale*(F(41,25*irregular_p**3*(irregular_p-1)) + F(21,2**85) + F(16,2**98))
    assert rare < F(346,1000) and ceil(beta*rare) == 1

    _,lz = log_interval(Z)
    _,lw = log_interval(W)
    _,l81 = log_interval(81)
    free = scale*F(41,25)*(F(7,6)*l81/Z+F(1,Z**2))
    linked = scale*F(169,168)**2*(
        F(W*(W+1),2*Z**2)*(F(6,5)*lz+F(8,5)) + (F(3,5)*lw+F(11,10))/W**2)
    assert (ceil(free),ceil(linked),ceil(rare+free+linked)) == (28523,146250,174773)
    assert ceil(beta*linked)==87161

    # Replay the frozen source for the ordinary term using its actual
    # scale and its two unrounded axes, before inserting our new terms.
    path = SRC/"2233/tower_phase_67.py"
    src = path.read_text()
    reference = 'Path("gates_68_69_67_corrected.py")'
    assert src.count(reference) == 1
    src = src.replace(reference, f'Path({str(SRC/"2233/gates_68_69_67_corrected.py")!r})')
    src = src.replace("T = 10**14","original_deep = BH\nT = 10**14")
    assert src.count("original_deep = BH") == 1
    env = {}
    exec(compile(src,str(path),"exec"),env)
    assert env["scale"] < scale
    ordinary = ceil(env["scale"]*(env["BH"]-env["original_deep"]))
    assert ordinary == 529544394

    deep = ceil(rare+free+linked)+ceil(F(3*scale,Z))
    mass = ordinary + deep
    assert (deep,mass)==(184950,529729344)
    correction = F(3,4)*93402
    lo0,hi0 = root_interval(F(mass))
    lo1,hi1 = root_interval(correction)
    lo,hi = (theta*(x+y)**2 for x,y in ((lo0,lo1),(hi0,hi1)))
    assert ceil(lo)==ceil(hi)==354472232
    base = ceil(hi)
    prefix = ceil((F(5,4)-F(396850262993,10**12))*correction)
    room = 773686264-239018328-base-3553510-250991-1
    assert (prefix,room)==(59765,176391202)

    # Exact quadratic comparison determines the maximum admissible integer.
    def passes(L):
        t = room-L-prefix
        return t>0 and t*t>4*L*prefix
    lo,hi = 0,room
    while hi-lo > 1:
        mid=(hi+lo)//2
        if passes(mid):
            lo=mid
        else:
            hi=mid
    limit=lo
    assert limit==169957271
    u44=ceil(F(2,5)*mass+F(3,5)*(deep+23533348+23051726+10+8))
    tower=ceil(beta*(mass+u44)/32)
    target=(limit-tower-1-20543)//F(1011241206,10**9)
    assert (u44,tower,target)==(239953763,14334659,153872357)

    # Separate scalar charges from their pinned predecessor computations.
    payments=(87161,9074803,7613270,6407992,ceil(beta*rare))
    assert sum(payments)==23183227 and target-sum(payments)==130689130
    assert 29453859-sum(payments[:-1])==6270633
    assert 29453859-sum(payments)==6270632
    assert (Z-1)*Z>0 and 13**17<=Z<13**18

    # Small complete controls for the exact distributional statement.
    # The first row has a free digit, the second has a linked digit.
    def orbit(a,q):
        out=[1]
        b=a%q
        while b!=1:
            out.append(b)
            b=b*a%q
        return out
    for m,free_digit in ((17,True),(53,False)):
        def law(q):
            h=Counter((u+v)%q for u in orbit(3,q) for v in orbit(5,q))
            return h,sum(h.values())
        lower, d0 = law(13*m)
        higher,d1 = law(169*m)
        full=all(F(higher[a],d1)==F(lower[a%(13*m)],13*d0) for a in range(169*m))
        rho0=sum(x*x for x in lower.values())*F(1,d0*d0)
        rho1=sum(x*x for x in higher.values())*F(1,d1*d1)
        assert full==free_digit and (rho1==rho0/13)==free_digit
    print("2291: ordinary",ordinary,"deep",deep,"mass",mass,"base",base,"prefix",prefix)
    print("2291: U44",u44,"tower",tower,"limit",limit,"target",target,"paid",sum(payments),
          "remainder",target-sum(payments))


def h91():
    data=(SRC/"2298/verify.py").read_text()
    names={}
    for n in parse(data).body:
        if (isinstance(n,Assign) and isinstance(n.targets[0],Name)
                and isinstance(n.value,Constant)):
            names[n.targets[0].id]=n.value.value
    E,S=names["E"],names["S"]
    assert E%128==S%128==64
    # Multiplication by the norm-one unit written as a linear operator.
    def mat(a,b,p):
        u,v,w,x=a
        y,z,s,t=b
        return ((u*y+v*s)%p,(u*z+v*t)%p,(w*y+x*s)%p,(w*z+x*t)%p)
    def pell(n,p):
        a=(1,0,0,1)
        u,v=39480499,2496966
        g=(u,250*v,v,u)
        for digit in bin(n)[2:]:
            a=mat(a,a,p)
            if digit=="1":
                a=mat(a,g,p)
        return a[0],a[2]

    def compose(u,v,p):
        a,b=u
        c,d=v
        return (a*c+250*b*d)%p,(a*d+b*c)%p
    def power(t,n,p):
        a=(1,0)
        for _ in range(n):
            a=compose(a,t,p)
        return a

    assert pell(S,127)==(126,0) and pell(2*S,127)==(1,0)
    assert pell(S,487**2)==(1,0)
    z=pell(E,487)[1]
    assert (100*z**4+36*z*z+5)%487==151
    q=4259
    assert pell(S,q*q)==(1,0)
    z=pell(E,q*q)[1]
    assert (1000*z**4+360*z*z+73)%(q*q)==4017*q

    profile=Counter()
    # Enumerate the actual square-coordinate branches, independently of
    # the pinned single-prime powering control.
    for p in range(7,2400,4):
        if p in (11,23) or not is_prime(p) or pow(250,(p-1)//2,p)!=p-1:
            continue
        M=p+1
        v=(M & -M).bit_length()-1
        g=pell(S,p)
        k=(1,0)
        for _ in range(M >> v):
            k=compose(k,g,p)
        two=0
        while k!=(1,0):
            k=compose(k,k,p)
            two+=1
        assert two==max(v-6,0)
        sq={j*j%p:j for j in range(p)}
        ds={d for d in range(p) if (d*d+11)%p==0}
        roots=[]
        torus=0
        for d in ds:
            A=(-9+2*d)*pow(50,-1,p)%p
            B=(-44+10*d)%p
            chA=pow(A,(p-1)//2,p)
            chB=pow(B,(p-1)//2,p)
            if chA != chB:
                continue
            t=(2*B-1)%p
            y=sq[(4*A*B)%p]
            torus+=1
            assert (t*t-250*y*y)%p==1
            assert (power((t,y),M//2,p)==(1,0))==(chB==1)
            if A in sq and B in sq:
                Z,X=sq[A],sq[B]
                assert (X*X-250*Z*Z)%p==1
                alpha=compose((X,Z),(X,Z),p)
                assert (100*Z**4+36*Z*Z+5)%p==0
                m=M >> min(v,7)
                assert pell(2*(E+3*S)*m,p)==(1,0)
                if v==2:
                    x=sq[B]
                    odd=power(alpha,M//4,p)==(1,0)
                    assert odd==(((1+x)*pow(2,-1,p))%p in sq)
                    assert odd==(((1-x)*pow(2,-1,p))%p in sq)
                roots.append(alpha)
        if v>=3:
            assert len(roots)<=1
        profile[v,torus,len(roots)]+=1
        if p==487:
            assert len(roots)==1 and roots[0]!=(1,0) and power(roots[0],61,p)==(1,0)
    print("2298: 127 threshold, 487 branch and frozen rejection, e=73 exact carry")
    print("2298: nonsplit depth/branch finite cross-check",sorted(profile.items()))


def holder():
    # Factor the two arithmetic progressions by sieving their index
    # residues, and cross-check the nonzero weights by Gaussian coordinates.
    H=215444
    assert (H-1)**3<10**16<=H**3
    vmax=97
    for phase,Z,want in ((73,97406569,(182,136,146)),(181,94989637,(179,121,133))):
        a=Z+1+(phase-Z-1)%216
        rows=list(range(a,Z+H+1,216))
        ub=isqrt(rows[-1]+24)
        sieve=bytearray(b"\1")*(ub+1)
        sieve[:2]=b"\0\0"
        for p in range(2,isqrt(ub)+1):
            if sieve[p]:
                sieve[p*p::p]=bytes((ub-p*p)//p+1)

        def factor_column(offset):
            pending=[m+offset for m in rows]
            out=[{} for _ in rows]
            for p in range(5,ub+1):
                if not sieve[p]:
                    continue
                first=(-(a+offset)*pow(216,-1,p))%p
                for i in range(first,len(rows),p):
                    v=0
                    while pending[i]%p==0:
                        pending[i]//=p
                        v+=1
                    if v:
                        out[i][p]=v
            for i,left in enumerate(pending):
                if left>1:
                    out[i][left]=1
            return out

        def get_weight(n,fac):
            assert n==prod(p**v for p,v in fac.items())
            if any(p%4==3 and v%2 for p,v in fac.items()):
                return F(0)
            r4=0
            for x in range(isqrt(n//2)+1):
                y=isqrt(n-x*x)
                if x*x+y*y==n:
                    r4 += 1 if x==0 or x==y else 2
            split={p:j for p,j in fac.items() if p%4==1}
            assert r4==prod(j+1 for j in split.values())
            c=prod(F(p-2,2*p-1) for p in split if p<=vmax)
            G=prod(F(j+1,2) for j in split.values())
            J=prod(F(2*p-1,2*(p-2)) for p in split if p<=vmax)
            assert (w:=r4*c)==2**sum(p>vmax for p in split)*G/J
            return w
        values=[]
        for m,fac1,fac2 in zip(rows,factor_column(0),factor_column(24)):
            if (u:=get_weight(m,fac1)*get_weight(m+24,fac2)):
                values.append(u)
        total=sum(values)
        second=sum(w*w for w in values)
        a=sum(w*root_interval(w)[0] for w in values)
        b=sum(w*root_interval(w)[1] for w in values)
        assert ceil(total**3/a**2)==ceil(total**3/b**2)
        result=(len(values),ceil(total**2/second),ceil(total**3/b**2))
        assert result==want
        print("2295: physical phase",phase,"Boolean/Cauchy/Hölder",*result)


if __name__=="__main__":
    ledger()
    h91()
    holder()
