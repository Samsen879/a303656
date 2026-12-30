"""TMPDIR="$PWD/.work" python3 -I -B -S code/commonprime.py | cmp - code/receipts/commonprime.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

cp = run_path(str(Path(__file__).resolve().with_name("commonpair.py")))
fk, Label, line = cp["fk"], cp["Label"], cp["line"]
factors, divisors, JI = cp["factors"], cp["divisors"], cp["JI"]
I, gamma_s, exp_bounds = cp["I"], cp["gamma_s"], cp["exp_bounds"]


def constants():
    lo = lambda x: exp_bounds(x)[0]
    hi = lambda x: exp_bounds(x)[1]
    L = F(".69")
    H = 5600
    assert L * 8191 > H and hi(L) < 2
    assert lo(".694") > 2 and lo("1.792") > 6
    assert lo("2.080") > 8 and lo(".917") > F(5, 2)
    assert lo(".811") > F(9, 4) and hi(1) < F("2.72")
    assert 2**24 * L > 10**7 and hi(8)**2 < 10**7
    assert F(".21") * 10**7 > 2**20 and F(".2") * 10**7 > 10**6
    assert hi(2) < 19 * L and F("2.758") * 4 / (2*L) < 16
    assert hi(4) < 64 and hi(6) < 2**9 and hi(2) < 8
    assert 18*(7*16+32) < 2**12
    assert 25*18*(7*16+32) == 64800 < 2**16
    assert sum(F(1,2**b) for b in (64,64,75,63,70,100,70,100)) < F(1,2**60)

    assert 12 < 20 * L
    assert F(2,3)**100 * 3 < F(3,4)**100
    assert F(3,2)**100 < F(3,4)**100 * 5**49
    assert 3 + 8*hi(4) + 8*3 < 480 < 700*L
    assert F(2,3)*15+4*8+1 == 43
    assert (H+15)/F(H) + 4*16+1 < 67
    assert 43 < 65*L and 67 < 114*L
    assert 16+2 == 18 and 32+2 == 34
    assert F("8.05")*32/(2*F(".2")**2) < 2**12
    assert F(8,7)**4 * F(2**24+1,2**24)**20 < 2
    assert 20*16*6 < 2**24
    rows = [(20,208,0,50),(20,208,0,50),(700,896,0,140),
            (70,256,18,85),(120,304,34,115),(120,304,34,115)]
    margins = []
    for c,rho,eta,mu in rows:
        assert 72 < 2**(rho-c-17-156)
        assert F(mu,1000)*H > 10+eta
        m = 8191*mu - 1000*(rho+23+13*(10+eta))
        assert m > 0
        margins.append(m)
    assert 2**12 * 2 * 2 == 2**14
    assert 14 + 6 + 3 == 23 and 5 + 2 + 2 + 1 == 10
    assert 13+7==20 and 6*F("3.1")**2<128
    assert F(1,H)+2/L < F("3.1") and F(1,H)+1/L < 2
    assert 3*35+3==108 and all(2*(j+1)**2 >= (j+2)**2 for j in range(2,128))
    assert all((1+n)**2<=3*2**n for n in range(128))
    assert 15*L + 5*13 + F("3.02") * H < 8*H*L
    assert 1920-1792 == 128 and 1920-694 == 1226
    assert 1920-(1792+694)//2 == 677
    assert F(1,3)-F(".035")-F(".288") > 0
    assert 3000-115-30-811 == 2044
    assert (2+4*H)**5 < H**6
    assert 2044-F(1200,32) > 2000

    assert 177 + 5*13 < 8191*F(".592")
    assert 171 + 5*13 < 8191*F(".029")
    assert 64*2 < 2**8
    assert 6*1+H+3*H+H*(H+1) < F(".48")*2**H/H
    assert F(".74")*2-1 == F(".48")
    assert F(".74") * 2**H/(64*H) > 1+H and 2**H > (1+H)*H**2
    assert 2*6**6 < 2**17 and 36*8*2**17 < 2**26
    assert 64*hi(6)*8 < 2**18
    assert 27+6+6+180 < 220
    assert 220+6+6*13 < 8191
    assert 28*F(".694")+9+2*3 < 8*8*L
    assert 156 + 18 + 26 == 200 and 156+26+11 == 193
    assert 2**6 * hi(2) * 8 / 2 < 2**11 and hi(8) < H < lo(5)**2
    assert hi(1)*F("3.4")/64 < F(".145")
    assert 2*F(".694")+21*14/F(2**20) < F("1.5")
    assert 3**5 > F(3,2)**8 and F(2,3)-F(1,3*H) > F(5,8)
    assert 3*H-18*F(".694") >= F("2.95")*H
    assert F(9)/(F(".95")*F("2.95")) + F(".1") < F("3.4")
    assert 30*H < F(".1")*2**(H//25)
    assert F(".05")*F("2.95")/3 > F(1,25)
    assert F(1,10)*(F(1,3)+F(1,3*H)) < F(".034")
    assert 2*H < F(".001")*2**H/H
    assert F(".02")*2**H/H > 5+4*H and lo(5)>60
    assert 40-240+35+145 == -20
    assert 12+1+8+1==22 and 20+1388+694+1000==3102
    assert 178+5*13<8191*F(".098")
    assert 156+26+18+12<213
    print("constants (4500)-(4542) OK; (4528) base log2 margins x1000",margins)


def small_power(s):
    return isqrt(s-1)+1


def row_data(v, y, h):
    small, big = 1, 1
    omega, Omega = 0, 0
    R = 1
    for s,e in factors(v):
        if s<=y:
            omega += 1
            R *= small_power(s)**(e-1)
            small *= s**e
        else:
            Omega += e
            big *= s**e
    if v==1:
        return {0:F(1)}
    if big==1:
        return {(1 if v <= y*y else 2):F(R)}
    if small==1:
        return {4:F(16**Omega)}
    return {3:F(2,3)**omega*R*8**Omega,5:F(1,h)**omega*R*16**Omega}


def jordan_tests():
    steps = 0
    for s in (3,5,7,11,13,29,31,37,41,97,997):
        u = small_power(s)
        assert u*u>=s and 3*u<=2*s and 4**100 * u**100 <= 3**100 * s**99
        g = gamma_s(s)
        w = F(1,u)
        alpha = [g,1-g/s]+[1-F(1,s)]*29
        for a in (F(1),F(2,3),F(1,8),F(1,5600)):
            prev = None
            for b in range(1,31):
                U = sum(alpha[i]/(a*u**(b-i-1)) for i in range(b))+alpha[b]
                if b>=2:
                    assert U==w*prev+alpha[b]+(1/a-w)*alpha[b-1]
                assert U<=1+2/a
                prev=U
                steps+=1
    rows = Counter()
    nt = 0
    for y in (5,13,29):
        h = 8
        for r in range(1,4096,2):
            ns = sum(t<=y for t,e in factors(r))
            nl = len(factors(r))-ns
            T = Counter()
            for d in divisors(r):
                for i,W in row_data(r//d,y,h).items():
                    rows[i]+=1
                    T[i] += JI(d)/(d*W)
            upper=[I(r),6**ns*2**nl,6**ns*2**nl,8**ns*F(5,2)**nl,
                   2**ns*F(9,4)**nl,(2+4*h)**ns*F(9,4)**nl]
            assert all(I(r)**2*T[i] <= upper[i] for i in range(6))
            nt+=1
    assert len(rows)==6
    print("(4525)-(4526) local prime powers",steps,"odd r and cutoff pairs",nt,
          "incidences by row",[rows[i] for i in range(6)])


@lru_cache(None)
def ray(P,d):
    return line(P,d)


def actual_points():
    points=[]
    signs=0
    powers=other_max=0
    for p in fk.inert_primes(7,2**17-1):
        h,g=fk.periods(p)
        D=lcm(h,g)
        if D>=1200:
            continue
        P=Label(p)
        points.append(P)
        full=ray(P,D)
        assert P.r*P.Q==D and P.q==fk.top_prime(p)
        assert P.Q==P.q**fk.factorize(D)[P.q]
        assert P.Q<=fk.top_prime_power(p)
        other_max+=P.Q!=fk.top_prime_power(p)
        for d in divisors(P.r)+(P.Q,):
            assert ray(P,d)=={(u%d,v%d) for u,v in full}
        for c1,c2 in product((0,1),repeat=2):
            active=pow(3**c1*5**c2,(p-1)//2,p)==p-1
            fibre=fk.fibre(p,(c1,c2),0)
            lifted={((2*u+c1)%D,(2*v+c2)%D) for a,b in fibre
                    for u in range(a,D,h) for v in range(b,D,g)}
            assert lifted==(full if active else set())
            signs+=1
        qpart=gcd(P.Q,D//gcd(h,g))
        if qpart>1:
            assert all(i%qpart==0 or l%qpart==0 for i,l in full)
            assert (all(i%qpart==0 for i,l in full) or
                    all(l%qpart==0 for i,l in full))
            powers+=1
    print("(4507),(4531) true p<2^17 D<1200",len(points),"parities",signs,
          "q|k",powers,"prime C",sum(fk.is_prime(p.C) for p in points),
          "Q differs from largest prime power",other_max)
    return points


def schur(points):
    keys=defaultdict(list)
    for p in points:
        for d in divisors(p.r):
            keys[p.q,p.a,d,ray(p,d)].append(p)
    # Tests use positive rational B and weights with sum theta(v)/v < 1.
    B={p:F(1+(p.p%31),7) for p in points}
    w={p:p.C//max([t for t,_ in factors(p.C)] or [1]) for p in points}
    psi={p:min(w[p],w[p].bit_length()**2) for p in points}
    products=Counter()
    hits=Counter()
    groups=0
    for i in range(7):
        T=Counter()
        weights={}
        for p in points:
            for d in divisors(p.r):
                ch=row_data(p.r//d,3,8)
                if i==6:
                    ch={6:F(1)}
                if i not in ch:
                    continue
                weights[p,d]=ch[i]
                T[p]+=JI(d)/(d*ch[i])
        budget=F()
        for (q,a,d,xi),ps in keys.items():
            spent=F(); raw=F(); coef=F()
            for p in ps:
                if (p,d) not in weights:
                    continue
                W=weights[p,d]
                b=B[p]/p.D*JI(d)/(d*W*T[p])
                multiplier=psi[p] if i!=6 else 1
                G=multiplier*a*a*p.kappa*I(p.r)**2*T[p]/B[p]
                assert G*W*d/(p.D*multiplier)==a*a*p.kappa*JI(d)*I(p.r)**2/(p.D**2*b)
                spent+=b
                raw+=I(p.r)/p.D
                coef+=G*W*d/(p.D*multiplier)
                hits[i]+=1
            if spent:
                assert a*a*ps[0].kappa*JI(d)*raw**2<=coef*spent
                groups+=1
            budget+=spent
        assert budget==sum(B[p]/p.D for p in points if T[p])
    print("(4521) scaled Schur keys",groups,"w>1",sum(k>1 for k in w.values()),
          "incidences by row",
          [hits[i] for i in range(7)])

    for p in points:
        for t in points:
            if p.q!=t.q:
                continue
            e=gcd(p.r,t.r)
            b=len(ray(p,e)&ray(t,e))
            assert b==max(f for f in divisors(e) if ray(p,f)==ray(t,f))
            coef=sum(JI(f) for f in divisors(e) if ray(p,f)==ray(t,f))
            assert b/I(e)<=coef
            products['pairs']+=1
            products['different a']+=int(p.a!=t.a)
    assert products['different a']>0
    print("(4513) true ordered pairs",products['pairs'],"different top exponents",
          products['different a'])


def union_stages(points,name):
    points=sorted(points,key=lambda p:(p.r,p.j%3,-p.p))
    # A deletion sequence is chosen first. Relative to it, every suffix
    # bound is tested using an independent direct top union computation.
    keys=defaultdict(list)
    merged=defaultdict(set)
    y={}
    for p in reversed(points):
        S=merged[p.D,ray(p,p.r)]
        top=ray(p,p.Q)
        y[p]=F(len(top-S),p.Q)
        S.update(top)
        assert 0<=y[p]<=1
    for p in points:
        for d in divisors(p.r):
            keys[p.q,p.a,d,ray(p,d)].append(p)
    N=Counter()
    for (q,a,d,xi),ps in keys.items():
        Q=q**a
        mass=defaultdict(set)
        suff=Counter()
        vmap={}
        left=Counter(); paid=Counter()
        for p in reversed(ps):
            r=p.r; D=p.D; v=r//d
            z=I(r)/D
            eta=ray(p,r)
            top=ray(p,Q)
            S=mass[D,eta]
            if S and top-S:
                N['shared']+=1
            S.update(top)
            assert len(S)<=Q*Q
            if a==1:
                seen={ray(t,Q) for t in ps[ps.index(p):] if t.D==D and ray(t,r)==eta}
                assert len(S)==1+(q-1)*len(seen)
            if d==r:
                for i in range(1,a+1):
                    low={ray(t,q**i) for t in ps[ps.index(p):] if t.D==D and ray(t,r)==eta}
                    assert F(len(S),Q*Q)<=F(len(low),q**i)
                    N['levels']+=1
            m=F(sum(len(s) for (D1,_),s in mass.items() if D1==D),Q)
            suff[D]+=y[p]
            assert m==suff[D]
            S_A=sum(I(D1//Q)*len(s)/(D1*Q) for (D1,_),s in mass.items())
            assert S_A==sum(I(D1//Q)*count/D1 for D1,count in suff.items())
            lifts=len([1 for D1,eta1 in mass if D1==D])
            assert lifts<=v*cp["J0"](v)
            theta=F(7,8)*(v==1)+F(1,16*v)
            vmap[v]=theta/v
            first=m/theta
            second=S_A*d*Q/I(r)
            for branch in (0,1):
                local=(first,second)[branch]
                val=a*a*p.kappa*I(r)**2/Q*JI(d)/d*local
                equiv=(v*z*z*m/theta,z*S_A)[branch]
                assert val/D==a*a*p.kappa*JI(d)*equiv
            chosen=int(second<first)
            N['first' if not chosen else 'second']+=1
            left[chosen]+=y[p]*z
            paid[chosen]+=2*y[p]*(v*z*z*m/theta,z*S_A)[chosen]
            N['inc']+=1
        assert sum(vmap.values())<1
        assert all(left[b]**2<=paid[b] for b in (0,1))
        for t in ps:
            if d==t.r:
                assert sum(y[u] for u in ps if u.D==t.D)==F(len(mass[t.D,xi]),Q)
    print("(4508)-(4513),(4532)",name,"p",len(points),"keys",len(keys),
          "incidences",N['inc'],"shared occurrences",N['shared'],
          "shadowed fractions",sum(v<1 for v in y.values()),"top levels",N['levels'],
          "min branches",N["first"],N["second"])
    return N


def local_count(s,e,c,i,w):
    phi=1 if c==0 else s**(c-1)*(s-1)
    if not i:
        return phi*(1+(c<e))
    if w!=min(i,e-c):
        return 0
    return phi if w==i else s**(e-i)


def local_lines(s,e):
    m=s**e
    yield from ((1,u) for u in range(m))
    yield from ((v,1) for v in range(0,m,s))


def ray_count_tests(points):
    cases=powers=lines=0
    for s in (3,5,7,11,29,37,43,97):
        e=1
        while s**e<=1024:
            powers+=1
            rays=list(local_lines(s,e))
            lines+=len(rays)
            for i in range(e+1):
                m=s**i
                proj=Counter()
                for u,v in rays:
                    c=e-max(dict(factors(gcd(j,s**e))).get(s,0) for j in (u,v))
                    proj[u%m,v%m,c]+=1
                for u,v in (local_lines(s,i) if i else [(0,0)]):
                    w=max(dict(factors(gcd(j,m))).get(s,0) for j in (u,v))
                    for c in range(e+1):
                        L=local_count(s,e,c,i,w)
                        assert L==proj[u,v,c]
                        assert L<=s**min(c,e-i)*(1+(i==0 and c<e))
                        cases+=1
            e+=1

    actual=0
    same_D=defaultdict(list)
    for p in points:
        same_D[p.D].append(p)
    for p in points:
        D=p.D
        n=gcd(p.h,p.g)
        for d in divisors(p.r):
            xi=ray(p,d)
            u,v=next((u,v) for u,v in xi if gcd(gcd(u,v),d)==1)
            val=0
            for f in divisors(D):
                if f>n:
                    continue
                coef=1
                for s,e in factors(D):
                    i=dict(factors(d)).get(s,0)
                    c=dict(factors(f)).get(s,0)
                    w=max(dict(factors(gcd(j,s**i))).get(s,0) for j in (u,v))
                    coef*=local_count(s,e,c,i,w)
                val+=coef
            target={ray(t,D) for t in same_D[D]
                    if gcd(t.h,t.g)<=n and ray(t,d)==xi}
            assert 0<len(target)<=val<=2**len(factors(D))*len(divisors(D))*n
            actual+=1
    print("(4539)-(4540) prime powers",powers,"primitive lines",lines,
          "local counts including zero",cases,"real projections",actual)


if __name__=="__main__":
    constants()
    jordan_tests()
    P=actual_points()
    schur(P)
    N=union_stages(P,"all")
    assert N['shared']>0 and N['first']>0 and N['second']>0
    union_stages([p for p in P if fk.is_prime(p.C)],"prime C")
    union_stages([p for p in P if pow(3,(p.p-1)//2,p.p)==p.p-1],"active 10")
    ray_count_tests(P)
