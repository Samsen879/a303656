"""Independent arithmetic controls for Wave 299 using only Python's standard library."""
from array import array
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod


def up(x):
    return -(-x.numerator//x.denominator)


def native_checks():
    k = 22610
    B, C = 3**92378, 3**k
    A, S = (B-C)//2, (B+C)//2
    V = isqrt(2*B**2+25)
    Q = 169*A*S
    R = isqrt(169*(V*V-B*B))

    # Independent interval enumeration, applying a different sieve than the tree.
    lo = 7*R//8+1
    hi = lo+2**18*3**12-1
    wheel = tuple(p for p in range(101,500,2)
                  if all(p%j for j in range(2,isqrt(p)+1)))
    counts, after = [], []
    for e0, e1 in ((12,14),(16,18)):
        d = 3**e0
        low, high = -(-lo//d), hi//d
        # Work in offsets to avoid giant integer work during the wheel loop.
        m = 4*13*3**(e1-e0+1)
        ns = {z for z in range(13)}-{z*z%13 for z in range(13)}
        residues = {u for u in range(m) if d*u%4==2 and (d*u)%13 in ns
                    and u%3**(e1-e0+1)}
        hits = {j for j in range(high-low+1) if (low+j)%m in residues}
        counts.append(len(hits))
        for p in wheel:
            squ = {i*i%p for i in range(p)}
            a, b, c = low%p, d%p, 4*Q%p
            hits = {j for j in hits if (((a+j)*b)**2+c)%p in squ}
        after.append(len(hits))
    assert counts == [29127,361] and after == [0,0], (counts, after)

    # Independent endpoint-bracket recurrences in each signed limb.
    lo = 5*R//8+1
    hi = lo+32*3**(k+1)-1
    counts = []
    for sign, limb in ((-1,"Y"),(-1,"X"),(1,"Y"),(1,"X")):
        # Y-Q/Y is minus the literal determinant, X-Q/X is plus.
        s,t = (lo,hi) if (sign==-1)==(limb=="Y") else (-hi,-lo)
        step = 2*3**(k+1)*(13**3 if limb=="X" else 1)
        base = (s+isqrt(s*s+4*Q))//(2*step) * step
        while base*(base-s)<Q:
            base += step
        assert (base-step)*(base-step-s)<Q<=base*(base-s)
        count = 0
        while base*(base-t)<=Q:
            u=base//step
            if u%13 and u%3**(k-1):
                assert Q%base
                count += 1
            base += step
        counts.append(count)
    assert counts == [11,0,4,0]
    assert 7*V<10*B and B>25*C
    assert (F(7,18)+F(18,7))/2==F(373,252)>F(10,7)
    assert 80*169%64==16 and 26*(9*27-27)%64==48
    print("native independent disjoint-interval counts", [29127,361], counts)


def terminal_anchor():
    p,h,g = 1152921504606843299,576460752303421649,2771445924535681
    assert h-1==208*g and p-1==2*h
    # A Pocklington proof for each large factor.
    for n, a, factors in ((g,11,(2,3,5,7,17,97,241,257,673)),(h,3,(g,)),(p,2,(h,))):
        assert pow(a,n-1,n)==1
        assert all(gcd(pow(a,(n-1)//r,n)-1,n)==1 for r in factors)
        assert (g*g if n==h else h*h if n==p else (g-1)**2)>n
    assert pow(9,h,p)==pow(5**18,h,p)==1 and 0<5**18%p!=1
    assert len(range(h-1,2*h,h))==len(range(h-1,3*h-1,h))==2
    assert 2**50<p<2**60
    scale, lim = 10**24, 2**24

    # Factor sieve on odd integers only. Zero signifies prime.
    spf = array("I",[0])*(lim//2)
    for p0 in range(3,isqrt(lim)+1,2):
        if spf[p0//2]==0:
            for q in range(p0*p0,lim,2*p0):
                if spf[q//2]==0:
                    spf[q//2]=p0

    def factors(m):
        while m>1:
            p0=spf[m//2] or m
            yield p0
            while m%p0==0:
                m//=p0

    def read_order(a,q):
        n=(q-1)//2
        for r in reversed(tuple(factors(n))):
            while n%r==0 and pow(a,n//r,q)==1:
                n//=r
        assert pow(a,n,q)==1
        return n

    groups=[defaultdict(lambda:F(1)),defaultdict(lambda:F(1))]
    cap=[scale,0,0,0]
    nsmall,nfull=0,0
    mass=0
    mint=(lim,0)
    for q in range(35803,lim,4):
        if spf[q//2]:
            continue
        nfull+=1
        orders=read_order(9,q),read_order(5**18,q)
        for D,k in zip(groups,orders):
            if k>1:
                D[max(factors(k))]*=F(q-2,q-1)
        if q>=2**20:
            continue
        nsmall+=1
        mint=min(mint,(max(orders),q))
        mass+=up(F(scale,q-1))
        # Update the degree <=3 ledger in-place, high to low.
        for k in range(3,-1,-1):
            cap[k]=up(F((q-2)*cap[k]+(cap[k-1] if k else 0),q-1))
    assert (nsmall,nfull,mint)==(39158,537193,(505,205031))
    lower=scale-sum(cap)
    assert lower==14146529784591100810
    assert lower*(F(1,2)-F(1,505))>7045251962029033373>9500*741350529927283
    assert 1-F(mass,2*scale)>F(9302,10000)

    def ceilings(gp,budgets):
        B=max(budgets)
        total=0
        vals=defaultdict(list)
        for r,w in gp.items():
            x=scale*(1-F(1,r))*(1-w)
            total+=x//1
            vals[r.bit_length()-1].append(up(x))
        # Retain only the highest weights at a fixed cost that can ever be used.
        dp=[0]*(B+1)
        for k, weights in vals.items():
            for v in sorted(weights,reverse=True)[:B//k]:
                for j in range(B,k-1,-1):
                    dp[j]=max(dp[j],dp[j-k]+v)
        z=[F(total-dp[b],scale) for b in budgets]
        assert min(z)>0
        return tuple(up(10**9/(1+v+v*v/2)) for v in z)

    out=ceilings(groups[0],(30,49,58,60))+ceilings(groups[1],(19,28))
    assert out==(800656703,803457356,804668132,804946364,799099133,800504868)
    print("terminal anchor independent odd sieve", lower, out)


def q4_checks():
    a,g,n=25,4,6
    assert 25*864*5==864*125
    # Project to e on the shared modulus, retaining the additional 5-adic digit.
    pairs=set()
    for b in range(125):
        if b%5==0:
            continue
        for e in range(5):
            c=(a*e-n)*pow(b,-1,125)%125
            x=((g*g*(a*a+b*b)+c*c+e*e-48)*4)%5
            if x*(x+24)%5==0:
                pairs.add((b,c))
    assert len(pairs)==300 and (1,119) in pairs and (1,44) not in pairs
    inv=pow(a,-1,864)
    counts=[]
    for phase in (73,181):
        ct=0
        for b in range(864):
            for c in range((g*b)%2,864,2):
                # Enumerate c in the original parity class, fixing e by det.
                d=(n+b*c)*inv%864
                ct+=d%2==(g*a)%2 and (g*g*(a*a+b*b)+c*c+d*d-48)%864==4*phase
        counts.append(ct)
    assert counts==[6912,6912] and 6912*len(pairs)==2073600
    beta,k=F(1,2000),F(3,20)
    r=F(13,6000)
    bulk=-F(1,4)+F(3,2)*29*beta+F(3,2)*k+r/2
    assert bulk==-r and 1-29*beta-k>F(2,3)
    assert bulk-r/2+F(1,250)==F(3,4000)
    assert F(1,6)+F(4,3)*(F(1,2)-k)==F(19,30)
    assert (1+F(153,200))/2-F(11,50)==F(53,80)
    assert 1-2*F(11,50)==F(14,25)
    assert F(2,3)-F(53,80)==F(1,240)
    assert (1-F(11,50)-F(2,3))/29==F(17,4350)
    print("native full-modulus local pairs, balanced smooth band, and terminal-width domain")


if __name__=="__main__":
    native_checks()
    q4_checks()
    terminal_anchor()
