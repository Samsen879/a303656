"""Independent exact checks of the three different Wave 342 claims."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, isqrt
from pathlib import Path
from struct import iter_unpack
import runpy

ROOT=Path(__file__).resolve().parent
SIGNS=((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1))


def pi_pair():
    lower=4*sum(F((-1)**j,(2*j+1)*b**(2*j+1)) for b in (2,3) for j in range(14))
    upper=lower+4*sum(F(1,29*b**29) for b in (2,3))
    return lower,upper


def periodic_parity(b,q):
    """Detect cycles in the (residue, exponent parity) state itself."""
    s=(1%q,0)
    order=[]
    seen={}
    while s not in seen:
        seen[s]=len(order)
        order.append(s)
        s=(s[0]*b%q,1-s[1])
    tail=order[seen[s]:]
    cells=tuple(tuple(r for r,e in tail if e==parity) for parity in (0,1))
    assert len(cells[0])==len(cells[1])
    assert all(len(set(c))==len(c) for c in cells)
    return cells


def circular_difference(a,b,q):
    """Count a-b by coefficient positions of a reversed indicator."""
    m,n=bytearray(4*q),bytearray(4*q)
    for r in a:
        m[4*r]=1
    for r in b:
        n[4*(q-1-r)]=1
    raw=int.from_bytes(m,"little")*int.from_bytes(n,"little")
    coeff=[v for v, in iter_unpack("<I",raw.to_bytes(8*q,"little"))]
    return [coeff[q-1+r]+(coeff[r-1] if r else 0) for r in range(q)]


def differences(cells,q):
    out={k:circular_difference(cells[k[0]],cells[k[1]],q) for k in ((0,0),(0,1),(1,1))}
    a=out[0,1]
    out[1,0]=[a[0],*a[:0:-1]]
    return out


def gram(q):
    a,b=[periodic_parity(base,q) for base in (3,5)]
    da,db=[differences(c,q) for c in (a,b)]
    cells=tuple(product(range(2),repeat=2))
    G=[[0]*4 for _ in cells]
    for i,(u,v) in enumerate(cells):
        for j,(x,y) in enumerate(cells[:i+1]):
            G[i][j]=G[j][i]=sum(k*l for k,l in zip(da[u,x],db[y,v]))
    if q<=24:
        counts=[Counter((r+s)%q for r,s in product(a[i],b[j])) for i,j in cells]
        assert G==[[sum(c[k]*d[k] for k in c) for d in counts] for c in counts]
    gram_signs=[[sum(SIGNS[i][x]*SIGNS[j][y]*G[x][y]
        for x,y in product(range(4),repeat=2)) for j in range(4)] for i in range(4)]
    support=sum(bool(n) for n in circular_difference(set(a[0])|set(a[1]),
        {(-r)%q for r in set(b[0])|set(b[1])},q))
    return gram_signs,support,(4*len(a[0])*len(b[0]))**2


def parity():
    old=runpy.run_path(str(ROOT/"sources/wave-341/independent.py"))
    coeff=[[F()]*4 for _ in range(4)]
    support_floor=envelope=F()
    for q in range(1,4097):
        weight=old["weights"](q)
        if not weight:
            continue
        stats,support,den=gram(q)
        base=weight/q
        for i,j in product(range(4),repeat=2):
            coeff[i][j]+=base*F(stats[i][j],den)
        support_floor+=base/support
        u=q
        while u%3==0:
            u//=3
        envelope+=base/len(old["cycles"](3,u))
        if q==8:
            assert stats[0][2]==0
        if q==13:
            assert base*F(stats[0][2],den)==F(1,14976)
        if q==128:
            small=[row.copy() for row in coeff]
    gamma=min(small[i][i]-sum(abs(small[i][j]) for j in (1,2,3) if j!=i) for i in (1,2,3))
    assert F("0.034992902985")<gamma<F("0.034992902986")
    assert gamma>F(1,32)
    c=coeff[0][0]
    A=coeff[0][1:]
    _,pi_upper=pi_pair()
    energy_parity=c-32*sum(v*v for v in A)
    support_floor+=F(1,32*4097)+F(3,64*1025)
    assert pi_upper**2/(64*energy_parity)<F("0.88927")
    assert pi_upper**2/(64*support_floor)<F("0.891864")
    smooth,residual=old["section_masses"]()
    tail=F(3,2)*(smooth+residual+F(3773,983040))-envelope
    assert 0<tail<F("0.010943577375")
    for i,t in enumerate((F(1,4),F(2,5),F(1,2)),1):
        assert t*small[i][i]-2*abs(A[i-1])-(2-t)*tail>0
    x=F(1,400)
    drop=2*x*A[1]-x*x*coeff[2][2]
    assert F("0.000000847142")<drop<F("0.000000847143")<(2*x+x*x)*tail
    print("2754: independent Walsh Gram, both ceilings, three strict-loss thresholds and finite-only improvement",flush=True)


def profile(q):
    if q==60:
        # Use the actual shared length-four c clock and length-two d clock.
        shifts=Counter((pow(3,c,q)+pow(5,d,q))%q for c,d in product(range(4,8),range(4,6)))
    elif q==15:
        shifts=Counter((pow(3,c,q)+pow(5,d,q))%q for c,d in product(range(4,8),range(4,6)))
    else:
        shifts=Counter((pow(3,4,q)+pow(5,d,q))%q for d in (4,5))
    sq=Counter(x*x%q for x in range(q))
    r=Counter()
    for a,b in product(sq,repeat=2):
        r[(a+b)%q]+=sq[a]*sq[b]
    return [F(sum(sc*r[(j-s)%q] for s,sc in shifts.items()),q*q*sum(shifts.values())) for j in range(q)]


def allocate(f,u,mu2):
    """Find the active set by exhausting the sorted threshold splits."""
    q=len(f)
    order=sorted(f,reverse=True)
    solutions=[]
    for k in range(q):
        hot,cold=order[:k],order[k:]
        b=sum(cold)
        L=q*sum(x*x for x in hot)
        scale=(u/mu2-L)/b
        if scale>0 and (not hot or q*hot[-1]>=scale>=q*cold[0]) and (hot or scale>=q*cold[0]):
            solutions.append((k,b,L,F(k,q)+mu2*b*b/(u-mu2*L)))
    assert len(solutions)==1
    return solutions[0]


def conditioned():
    profile60=profile(60)
    assert Counter(profile60)=={F(1,90):16,F(7,480):16,F(4,225):8,
                                 F(13,720):8,F(7,300):8,F(13,450):4}
    # An incorrectly independent shift in the mod-4 and mod-5 coordinates
    # predicts equal types for residues 1 and 31, whose correct types differ.
    assert (profile60[1],profile60[31])==(F(1,90),F(13,720))
    U=F("0.184361195934")
    pl,pu=pi_pair()
    mue=(pl/8)**2
    for q,lower in ((3,F("0.84525562")),(15,F("0.85033401")),(60,F("0.86370224"))):
        k,b,L,cert=allocate(profile(q),U,mue)
        assert cert>lower
        assert allocate(profile(q),U,(pu/8)**2)[0]==k
        if q==60:
            assert (k,b,L)==(28,F(37,90),F(4157,5400))
    for X,values in ((F(107,4),(27,147,837,469)),(F(67),(67,442,3282,1882))):
        lo,hi=floor(X),floor(2*X)
        shifts=Counter(3**u+5**v for u,v in product(range(hi.bit_length()),repeat=2) if 3**u+5**v<=hi)
        assert shifts[28]==2
        ns=Counter()
        for s,k in shifts.items():
            for b in range(isqrt(hi-s)+1):
                for a in range(b+1):
                    n=s+a*a+b*b
                    if lo<n<=hi:
                        ns[n]+=k
        assert (hi-lo,sum(ns.values()),sum(v*v for v in ns.values()),
                sum(v*v for n,v in ns.items() if not n%2))==values
        classes=Counter(n%60 for n in range(lo+1,hi+1))
        assert all(classes[j]==floor((2*X-j)/60)-floor((X-j)/60) for j in range(60))
    print("2756: actual shared clocks, sorted convex allocation, and two original integer-window controls",flush=True)


def signed():
    q=10**18
    c=F(3526063,10**6)
    lam=F(8,225)/c
    w=F(13,100)
    a0=1/(1-F(291803558458345998,10**24))
    beta=a0*F(271012667259755671613,10**24)
    # At the floor, use v=kappa*s directly. Maximize v^11(w-beta-A0*v)^2.
    peak=F(11,13)*(w-beta)/a0
    fact=F(1123,200)*peak**11*(w-beta-a0*peak)**2/(a0*w*w)
    d=((a0-1)*F(7,20)+beta*F(31,100))/(lam*lam*a0**3)+fact/(lam*w)**2
    assert ceil(d*10**9)==827265635
    mass=sum((F(1) if not i else F(0) if i==1 else F(4,2**i)) for i in range(7))
    for axis in (sum(F(1,3**i) for i in range(4)),F(6,5),F(18,17),F(25,7)):
        mass*=axis
    bound=F(17,25000)
    assert mass==F(2350,119) and d*mass*F(167,10**6)**2<bound**2
    # Recover the transfer and compare lower and upper endpoints of the frozen unrounded baseline.
    a=F(203071536744564821325954,10**24)
    a_plus=a+F(1,10**24)
    tr=isqrt(16*203071536740874548*q)//4503+2
    assert tr==400297218182577
    combined=F(1,9500)+F(2167,10**6)
    results=[]
    for p,h,low,tolerance in ((203634608596585385,42622967564303246700,120151666273683,21311483782151),
                              (203581594171255720,32301015126979087605,77459193381342,16150507563489)):
        h=F(h,10**24)
        assert ceil(q*(a+h)+tr+low)==ceil(q*(a_plus+h+F(1,10**24))+tr+low)==p
        target=F(p-1-tr,q)
        need0,need1=[ceil(q*(combined+(x-target)/2)) for x in (a,a_plus)]
        assert need0==need1 and F(need0,q)>bound
        best=a+F(tr,q)+2*(combined-bound)
        assert best-F(p,q)>F(3,1000)
        assert floor(q*(target-a_plus-F(low,q))/2)==tolerance
        results.append(need0)
    assert results==[2190875840975745,2217383053640577]
    print("2755: recovered conditional norm and both once-rounded replacement thresholds",flush=True)


if __name__=="__main__":
    parity()
    conditioned()
    signed()
