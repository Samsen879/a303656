"""Independent exact implementations for Wave 176."""
import ast
from collections import defaultdict
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def constants(pr, names):
    tree = ast.parse((ROOT / f"sources/{pr}/check.py").read_text())
    return {n.targets[0].id: ast.literal_eval(n.value) for n in tree.body
            if isinstance(n,ast.Assign) and len(n.targets)==1
            and isinstance(n.targets[0],ast.Name) and n.targets[0].id in names}

def rough_weights():
    limit=10000
    h=3**16-3**8
    sieve=bytearray(b"\1")*(limit+1)
    sieve[0:2]=b"\0\0"
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\0"*((limit-p*p)//p+1)
    coeff={1:Fr(1)}
    g={}
    for p in range(11,limit+1,4):
        if sieve[p]:
            g[p]=Fr(2-int(h%p==0),p)
            coeff.update({p*d:g[p]/(1-g[p])*a for d,a in list(coeff.items()) if p*d<=limit})
    norm=sum(coeff.values())
    totals=[]
    for marks in ((),(359,1039),(163,),(67,103),()):
        weight=Fr(0)
        for k in range(len(marks)+1):
            for js in combinations(marks,k):
                d=prod(js)
                if d<=limit:
                    partial=sum(v for j,v in coeff.items() if j<=limit//d and gcd(d,j)==1)
                    weight+=(-1)**k*partial/(norm*prod(1-g[p] for p in js))
        totals.append((10**6*weight*weight)//1)
    assert totals==[1000000,22760,181525,10932,1000000]
    print("prime-product rational Selberg weights",totals)

def combine(a,b):
    out=defaultdict(Fr)
    for i,j in product(a,b):
        out[i+j]+=a[i]*b[j]
    return dict(out)

def cutoffs():
    base=constants(1833,{"BASE"})["BASE"]
    def advance(u,z):
        a,b=base
        return a*u+250*b*z,b*u+a*z
    terms=[(1,0)]
    for _ in range(98):
        terms.append(advance(*terms[-1]))
    u,z=terms[8]
    w=lambda z:100*z**4+36*z*z+5
    value=w(z)
    old,root=value,pow(2,(value-1)//4,value)
    while root*root>value:
        old,root=root,old%root
    other=isqrt(value-root*root)
    assert root*root+other*other==value
    z2={2:Fr(1,1000),0:Fr(-1,500),-2:Fr(1,1000)}
    W={j:100*v for j,v in combine(z2,z2).items()}
    for j,v in z2.items():
        W[j]=W.get(j,0)+36*v
    W[0]+=5
    for a,b,c,ell,bits,end in ((6,0,root-6*z*z,Fr(4,500),2528,97),
                              (8,1,other-8*z*z-u,Fr(3,500),2563,98)):
        H={j:a*v for j,v in z2.items()}
        H.update({1:Fr(b,2),-1:Fr(b,2)})
        H[0]+=c
        HS=combine(H,H)
        D={j:W.get(j,0)-v for j,v in HS.items()}
        # Formal expansion of sqrt(1+q) modulo T^(-5).
        v={j-4:x/(ell*ell) for j,x in D.items() if -4<=j-4<0}
        power={0:Fr(1)}
        series=defaultdict(Fr,{2:ell})
        binom=Fr(1)
        for i in range(1,5):
            binom*=Fr(3-2*i,2*i)
            power={j:x for j,x in combine(power,v).items() if j>=-4}
            for j,x in power.items():
                series[j+2]+=ell*binom*x
        G=dict(series)
        GS=combine(G,G)
        R={j:D[j]-GS.get(j,0) for j in D if D[j]!=GS.get(j,0)}
        assert max(R)==(-2 if a==6 else -1)
        M=lcm(*(x.denominator for x in (*D.values(),*G.values())))
        r=sum(map(abs,R.values()))
        g=sum(map(abs,G.values()))
        d=sum(map(abs,D.values()))
        bound=max(1,2*(g-ell)/ell,M*M*2*r*(1+d+g)/ell,1+r/abs(R[max(R)]))
        assert (-(-bound.numerator//bound.denominator)).bit_length()==bits
        assert (bits-1)//26==end
        hits=[]
        for e,(U,Z) in enumerate(terms[:end+1]):
            n=w(Z)-(a*Z*Z+b*U+c)**2
            for j in (1,10):
                if n>=0 and n%j==0 and isqrt(n//j)**2==n//j:
                    hits.append((e,j))
        assert hits==[(8,1)]
        print("binomial Laurent cut and linear Pell walk",a,b,bits,end,hits)

def sqrt_mod(a,p):
    a%=p
    if a==0:
        return (0,)
    if pow(a,(p-1)//2,p)!=1:
        return ()
    q,s=p-1,0
    while q%2==0:
        q//=2
        s+=1
    z=next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    c,x,t=pow(z,q,p),pow(a,(q+1)//2,p),pow(a,q,p)
    while t!=1:
        i=next(i for i in range(1,s) if pow(t,2**i,p)==1)
        b=pow(c,2**(s-i-1),p)
        s,c,x,t=i,b*b%p,x*b%p,t*b*b%p
    return (x,-x%p)

@lru_cache(None)
def prime_divisors(n):
    factors=[]
    p=2
    while p*p<=n:
        if n%p==0:
            factors.append(p)
            while n%p==0:
                n//=p
        p+=1
    return tuple(factors+[n] if n>1 else factors)

def maximal(caps):
    out=set()
    for a in sorted(set(caps),reverse=True):
        if not any(b%a==0 for b in out):
            out.add(a)
    return out

def xi_menu():
    c=constants(1834,{"F","I","L","roots","P0"})
    fs,ins,ls,known=c["F"],c["I"],c["L"],c["P0"]
    b,w=3**46189,3**11305
    gx=(b*b+w*w)//306
    gy=-(b*b-w*w)//208
    scale=gcd(gx,gy)
    C=((gx//scale)**2+(gy//scale)**2)//prod(known)
    h=185**2
    R=gx*gx+gy*gy
    assert R==scale**2*C*prod(known)
    def value(d,m):
        return (h*d+R%m*pow(d,-1,m))*pow(2,-1,m)%m
    mods=(128,3,*(p*p for p in fs),*ins)
    sizes=(32,2,*(p*(p-1) for p in fs),*(p-1 for p in ins))
    M=lcm(*sizes)
    lifts=[]
    for j,p in enumerate(fs,1):
        r=R%p
        k=ls[j-1]
        active=[i for i in range(1,8) if (i&j).bit_count()%2]
        ds=set()
        # The row indexed by j need not be active. Use any active row.
        k=ls[active[0]-1]
        for u in (pow(3,k//2,p),-pow(3,k//2,p)%p):
            for t in sqrt_mod(u*u-h*r,p):
                d=(u+t)*pow(h,-1,p)%p
                if d==0:
                    continue
                v=value(d,p)
                if all(((v*v-pow(3,e,p))%p==0)==(i in active)
                       for i,e in enumerate(ls,1)):
                    ds.add(d)
        assert ds==set(c["roots"][j-1])
        rows=[]
        for d in sorted(ds):
            U=value(d,p*p)
            der=U*(h-r*pow(d,-2,p))%p
            assert der
            bad={-((U*U-pow(3,ls[i-1],p*p))//p)*pow(der,-1,p)%p for i in active}
            rows.append((d,bad))
        lifts.append(rows)
    print("independent exhaustive Fano roots",[len(r) for r in lifts])

    others={}
    for p in ins:
        blacklist={pow(3,e,p) for e in ls}
        others[p]=[d*d%p for d in range(1,p) if value(d,p)**2%p not in blacklist]
    def local_cap(v,n,m):
        order=n
        assert pow(v,n,m)==1
        for p in prime_divisors(n):
            while order%p==0 and pow(v,order//p,m)==1:
                order//=p
        cap=M
        for p in prime_divisors(order):
            while gcd(cap,n)//gcd(gcd(cap,n),n//order)%p==0:
                cap//=p
        assert (n//order)%gcd(cap,n)==0
        return cap
    caps=set()
    for mask in product((0,1),repeat=4):
        u=prod(p for p,m in zip(known,mask) if m)
        states={M}
        for i,(mod,n) in enumerate(zip(mods,sizes)):
            v=u*u*(C%mod)%mod
            inv=pow(v,-1,mod)
            if i==0:
                candidates={d*d%mod for d in range(1,128,4)
                            if ((h*d+R%128*pow(d,-1,128))%128)==54}
            elif i==1:
                candidates={1}
            elif i<9:
                p=fs[i-2]
                candidates=set()
                for d,bad in lifts[i-2]:
                    r=d*d*inv%p
                    target=pow(r,p,mod)
                    t=((v*target-d*d)//p)*pow(2*d,-1,p)%p
                    if t not in bad:
                        candidates.add((d+p*t)**2%mod)
                    # Every other lift has order p times its order mod p.
                    if len(bad|{t})<p:
                        j=next(j for j in range(p) if j not in bad|{t})
                        candidates.add((d+p*j)**2%mod)
            else:
                candidates=set(others[mod])
            local=maximal(local_cap(x*inv%mod,n,mod) for x in candidates)
            states=maximal(gcd(a,b) for a in states for b in local)
        caps.update(states)
    result=maximal(caps)
    J=gcd(*result)
    assert M==478179765862062762458255091549063114352132584000
    assert J==1548538426712128009748296711
    assert sorted(a//J for a in result)==[63,85,225,2057,5369]
    print("all-lift-class exact finite menu",J,sorted(a//J for a in result))

rough_weights()
cutoffs()
xi_menu()
