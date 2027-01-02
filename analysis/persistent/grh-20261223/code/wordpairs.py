"""TMPDIR="$PWD/.work" python3 -I -B -S code/wordpairs.py | cmp - code/receipts/wordpairs.txt"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial, gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk


def constants():
    # Productsieve uses j >= 2**(2**72). Check endpoint inequalities on log scales.
    e = F(1, 2**18)
    eta = e/10000
    alpha = e/200
    delta = eta**2/10**6
    log_j = 2**72
    assert 1/eta < 2**32 and 1/delta < 2**100
    assert 100+72 < log_j and 200*2**18+10*18+100 < 2**71
    assert 2/(e/100) + 73 < log_j-30 and (e/100)/2 > F(1, 2**30)
    assert e/4-16*alpha >= eta**2 and 40*delta < eta**2
    assert 80*delta < e/16 and 100*delta < e/100
    c = F(1, 4) + e
    d = F(1, 2)-c-e/16
    poly = lambda r: sum(F((-1)**i, 2*4**i*factorial(i)) for i in range(r+1))
    gamma_lo, gamma_hi = poly(13), poly(12)
    assert F(".38940039") < gamma_lo < gamma_hi < F(".38940040")
    assert F(".2499959") < d < F(".25") < c < F(".251")
    assert F(".389") < gamma_lo+e < gamma_hi+e < F(".389405") < 2*d
    xi = e/8
    assert F(".389405")+xi < F(".4") and xi < F(".008")
    assert 1-c-xi-4*delta > F(".749")
    # Log(1+x) <= x; log(1+y) >= y-y^2/2, 0<y<1.
    y = (e-eta)/gamma_hi
    cost = F(1, 4) + e/8 - y + y*y/2
    assert cost <= F(1, 4)-F("2.43")*e
    assert (1+10*eta)*(1+eta)/(F(1, 4)-e/8)*cost < 1-8*e
    assert F("8.05")*16*3*(2*eta**2)/(6*F(".389")**2) < eta
    assert F(".75")-3*e/2-2*delta > F(".749")
    assert F(".75")-3*e/2-delta-F(".389405") > F(".359")
    assert F(".359")/2 > F(".17")
    assert 2*24*2 == 96 and 4*24**2 == 2304 and 5*2*2*2 == 40
    assert 4*(F(11, 10)*4+F(1, 10)) < 24 and 4*F(11, 10) < 5
    assert 2304+40 == 2344 and F(4, 3)*4*2344 < 13000
    assert F(".25")-F("1.04")*e-10*delta > F(".249")
    assert F(".48")*e-10*delta > e/4
    beta, B, rho = e/128, 10**6, eta**2/10000
    x = F(".68")*log_j
    assert 300*24 <= rho*x*x
    assert 20*rho < min(eta**2,beta,e/16-beta)
    assert 8*2000*100 < B*B*e
    assert 4*(B//2) < 2000**2
    assert F("8.05")*9*2000*(2*eta**2)/F(".389")**2 < eta
    assert F(4,3)*4*16*2384 < 210000
    print("parameters and endpoints OK", "c", c, "d*", d,
          "(3768) upper times 1e12 rounded up", -((-cost*(1+10*eta)*(1+eta)*10**12)//(F(1, 4)-e/8)))
    print("quarter-power case", "beta", beta, "B", B, "rho", rho, "OK")


def tau_div(n):
    return prod(e+1 for e in fk.factorize(n).values())


def sieve_classes():
    # Exact CRT count through the surviving units and all odd v in a full progression.
    count = hits = 0
    for w in (15,105,1155):
        ps = fk.factorize(w)
        c = prod(1-F(1,p-1) for p in ps)
        phi = prod(p-1 for p in ps)
        A = {a for a in range(w) if gcd(a*(a+1),w)==1}
        assert len(A)==c*phi
        K = 13*17
        for t in (1,19,23,19*23):
            assert gcd(t,2*K*w)==1
            # 2K ell z s v is tested mod w and t. Use ell,z,s units.
            b = 2*K*29*31*37
            residues = Counter(b*v % w for v in range(1,2*w*t,2)
                               if b*v % w in A and (b*v+1)%t == 0)
            assert residues == Counter(A)
            assert F(len(A),w)*F(2*K*w,phi*prod(p-1 for p in fk.factorize(K))) == \
                F(2*K,prod(p-1 for p in fk.factorize(K)))*c
            count += 1
            hits += len(residues)
    print("CRT and sieve normalizations", count, "boxes", hits, "unit classes OK")


def sample():
    X = 2**15
    points = []
    full = 0
    for p in fk.inert_primes(X+1, 2*X):
        h,g = fk.periods(p)
        D = lcm(h,g)
        M = (p-1)//2
        C = M//D
        for ell in (7,11,13,17,19):
            if M % ell or (M//ell) % ell == 0 or C % ell == 0:
                continue
            fs = fk.factorize(M//ell)
            if not fs or max(fs) <= C or fs[max(fs)] != 1:
                continue
            a = ell*pow(ell,-1,(p-1)//ell)
            assert a % 2 == 1 and a % ell == 0 and (a-1) % ((p-1)//ell) == 0
            u,v = pow(3,a,p),pow(5,a,p)
            assert pow(3,M,p)==pow(u,M,p) and pow(5,M,p)==pow(v,M,p)
            new_D = lcm(fk.order(u*u % p,p),fk.order(v*v % p,p))
            assert new_D*ell == D and M//new_D == C*ell
            assert max(fk.factorize(new_D)) == max(fs)
            if h % ell == 0 and g % ell == 0:
                assert fk.order(u*u % p,p)*ell == h and fk.order(v*v % p,p)*ell == g
                full += 1
            points.append((p,ell,new_D))
            break
    count = Counter(ell for _,ell,_ in points)
    order = {(p,ell):fk.order(p % ell,ell) for p,_,_ in points for ell in count}
    n = same = 0
    for p,ell,D in points:
        mass = 0
        weighted = F(0)
        group = Counter()
        for p2,r,D2 in points:
            if p == p2:
                continue
            d = gcd(D,D2)
            n += 1
            same += D==D2
            assert (p2-1) % (2*d*r) == 0 and gcd(d,ell) == 1 and ell*d <= X
            mass += d
            weighted += F(d,order[(p2,ell)])
            group[r] += d
        assert mass <= X*tau_div(D)
        assert all(r*s <= X*tau_div(D) for r,s in group.items())
        assert weighted*ell <= 2*X*tau_div(D)*tau_div(ell-1)
    print("toy inert (2^15,2^16] changes", len(points), "groups", sorted(count.items()))
    print("both old orders divisible by ell",full,"individual divisions OK")
    print("ordered distinct pairs", n, "same modified D", same, "gcd and order sums OK")
    kcases=0
    for K in (3,5,15):
        for p,ell,D in points:
            if D % K or (p-1)//2 != D*ell:
                continue
            mass = 0
            weighted = F(0)
            group = Counter()
            for p2,r,D2 in points:
                if p == p2:
                    continue
                d = 1 if D2 % K else gcd(D,D2)
                mass += d
                weighted += F(d,order[(p2,ell)])
                if D2 % K == 0:
                    assert d==K*gcd(D//K,D2//K)
                    group[r] += d
            tn = tau_div(D//K)
            assert mass <= 2*X*tn
            assert all(r*s <= X*tn for r,s in group.items())
            assert weighted*ell <= 4*X*tn*tau_div(ell-1)
            assert tau_div(D) <= 2**len(fk.factorize(K))*tn
            kcases += 1
    assert kcases
    print("quarter-power case: small K and true C=1, weighted row checks",kcases,"OK")


def coefficients(word,p,r):
    a=b=0
    A=B=F(0)
    for x in word:
        if x=='G':
            a-=1
        if x=='H':
            b-=1
        v = F(p)**a*F(r)**b
        if x in "gG":
            A += v if x=='g' else -v
        else:
            B += v if x=='h' else -v
        if x=='g':
            a+=1
        if x=='h':
            b+=1
    n = len(word)
    assert A*(1-p)+B*(1-r) == 1-F(p)**a*F(r)**b
    for c in (A,B):
        assert (c*(p*r)**n).denominator == 1 and abs(c) <= n*(2*max(p,r))**n
    return a,b,A,B


def residue(c,l):
    return c.numerator*pow(c.denominator,-1,l) % l


def affine(word,p,r,v,w,l):
    x,y=0,1
    for z in word:
        u,c=(v,p) if z.lower()=='g' else (w,r)
        if z.isupper():
            c = pow(c,-1,l)
            u = -c*u
        x,y = (x+y*u) % l, y*c % l
    return x,y


@lru_cache(maxsize=None)
def orbits(l,p):
    # The two representatives use the same conjugator (translation y and multiplier c).
    new = 0 if p % l == 1 else 1
    return Counter(((c+(1-p)*y) % l,(c*new+(1-p)*y) % l)
                   for y in range(l) for c in range(1,l))


@lru_cache(maxsize=None)
def class_means(l,p,r,A,B,C):
    # Trace on the zero-sum subspace of the permutation action, multiplied by l-1.
    # This is a quotient model for a nonzero linear projection of the translation.
    def trace(x):
        if C != 1:
            return 0
        return l-1 if x % l == 0 else -1
    sums=[0]*4
    raw=False
    for (x0,x1),i in orbits(l,p).items():
        for (y0,y1),j in orbits(l,r).items():
            values=[trace(A*x+B*y) for x in (x0,x1) for y in (y0,y1)]
            for k,v in enumerate(values):
                sums[k]+=i*j*v
            raw |= values[3]!=values[0]
    if any(sums):
        assert A*(1-p) % l == B*(1-r) % l == 0
    if raw:
        assert C == 1
    return sums[3]!=sums[0], sums[3]-sums[2]-sums[1]+sums[0]!=0,raw


def words():
    wordset = [''.join(w) for n in range(1,6) for w in product("gGhH",repeat=n)]
    wordset += ["ghGHhgHG","ghGHghGH","ghGHghHG","ghGHhg","gGhHhHgG",
                "ghGHghghGHGH","ghGHhhgGH"]
    cases=[(7,29,43),(7,29,13),(7,17,43),(7,17,23),(11,23,67),(11,23,31)]
    ncases=balanced=gone=mixed=raw_hits=nonzero=0
    for l,p,r in cases:
        assert fk.is_prime(p) and fk.is_prime(r) and p != r
        for w in wordset:
            a,b,A,B=coefficients(w,p,r)
            v,y=residue(A,l),residue(B,l)
            C=residue(F(p)**a*F(r)**b,l)
            for i,j in [(0,1),(1,0),(2,3)]:
                assert affine(w,p,r,i,j,l)==((i*v+j*y)%l,C)
            change,dd,raw=class_means(l,p,r,v,y,C)
            ncases+=1
            if A==B==0:
                assert not (change or dd or raw)
                gone+=1
            if change and a==b==0:
                balanced+=1
            if dd:
                assert p % l == r % l == 1
                mixed+=1
            if raw:
                raw_hits+=1
            if a*b:
                num=p**max(0,a)*r**max(0,b)-p**max(0,-a)*r**max(0,-b)
                assert num and abs(num) <= max(p,r)**len(w)
                if raw:
                    assert num % l == 0
                    if p % l==1:
                        assert b % fk.order(r % l,l)==0
                    if r % l==1:
                        assert a % fk.order(p % l,l)==0
                    nonzero+=1
    assert balanced and mixed and gone and nonzero
    print("affine word cases", ncases, "A=B=0", gone, "balanced mean changes", balanced)
    print("mixed mean changes", mixed, "raw changes", raw_hits,
          "raw changes with ab!=0", nonzero)


if __name__=="__main__":
    constants()
    sieve_classes()
    sample()
    words()
