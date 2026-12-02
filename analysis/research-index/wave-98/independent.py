from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from io import StringIO
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

def source(pr, filename="verify.py"):
    with redirect_stdout(StringIO()):
        return run_path(str(Path("sources") / f"pr-{pr}" / filename))

def power(n, q, d, a, b):
    # Left-to-right exponentiation of the companion matrix.
    u, v = 1, 0
    for bit in bin(n)[2:]:
        u, v = (u*u+d*v*v)%q, (2*u*v)%q
        if bit == "1":
            u, v = (a*u+d*b*v)%q, (b*u+a*v)%q
    return u, v

def p250(n, q):
    return power(n, q, 250, 39480499, 2496966)

def p10(n, q):
    return power(n, q, 10, 39480499, 12484830)

def primes_up_to(limit):
    prime = bytearray(b"\1") * (limit+1)
    prime[:2] = b"\0\0"
    for n in range(2, isqrt(limit)+1):
        if prime[n]:
            prime[n*n::n] = b"\0" * (1+(limit-n*n)//n)
    return prime

def check_first48(R, M):
    v = source(1436)
    K,T,K0,A = (v[k] for k in ("K","T","K0","A"))
    rows = v["rows"]
    parent = 75688829
    assert (v["R"],v["M"]) == (R,M)
    assert len(rows)==48 and [r[0] for r in rows]==list(range(1,49))
    assert (K-K0)%A == 0 and K0%parent == 18 and A%parent == T%parent == 0
    primality = primes_up_to(17923)

    def check_class(start, step, rows):
        bans = {}
        for j,p,c in rows:
            q = p*p
            assert primality[p] and p%4==3
            def form(z2):
                return ((10*j-4)*z2+j*j+j-1)%q
            _,z = p250(2*(R+M*K),q)
            real,_ = p10(4*(R+M*K),q)
            inv = pow(500,-1,q)
            assert z*z%q == (real-1)*inv%q
            assert form(z*z)==p*c and 0<c<p
            assert p10(4*M*T,q)==(1,0)
            real,w = p10(4*(R+M*start),q)
            a,b = p10(4*M*step,q)
            assert (a%p,b%p)==(1,0)
            const = form((real-1)*inv%q)
            assert const%p==0
            # Multiply by (1+pB)^u, keeping the real coefficient of pB.
            slope = (10*j-4)*inv*((real*(a-1)+10*w*b)//p)%p
            for digit in (0,1,2,p-1):
                raw,_ = p10(4*(R+M*(start+step*digit)),q)
                assert form((raw-1)*inv%q) == (const+p*slope*digit)%q
            if slope:
                assert p not in bans and step%p
                bans[p] = -(const//p)*pow(slope,-1,p)%p
            else:
                assert const!=0
        return bans
    bans = check_class(K0,A,rows)
    prefix = check_class(18,325991786503,rows[:8])
    assert bans==v["bans"] and len(bans)==22
    assert all(((K-K0)//A)%p!=digit for p,digit in bans.items())
    assert set(prefix)=={2243,439} and all(prefix.values())
    prefix_density = prod(F(p-1,p) for p in prefix)/325991786503
    assert prefix_density==F(228,74529049073233)
    density = prod(F(p-1,p) for p in bans)/A
    assert F(2887472,10**53) < density < F(2887473,10**53)
    q = 4259**2
    assert p250(2*M,q)==(1,0)
    _,z = p250(2*R,q)
    assert (2*(500*z**4+180*z*z)+73)%q == 17108403 == 4259*4017
    # Coefficients in the height margin at the smallest possible trace.
    assert (2*10*99-36,99**2-5) == (1944,9796)
    assert (32**2-972)*64**2 > 4898 and 10*64-32 >= F(19,2)*64
    assert 3*19**2*64**4 > 8*(100*64**4+36*64**2+5)
    print("1436 original e73, 48 rows and 22 bans")
    print("1436 exact density", density, "prefix bans", sorted(prefix.items()),
          "prefix density", prefix_density)

@cache
def factors(n):
    old, ps = n, []
    for p in range(2, isqrt(old)+1):
        if p*p>n:
            break
        if n%p==0:
            ps.append(p)
            while n%p==0:
                n//=p
    if n>1:
        ps.append(n)
    return ps

def gen_panel(R, M):
    def W(k, mod):
        # Work with the real part of the doubled Pell orbit.
        r,_ = p10(4*(R+M*k),mod)
        u = r-1
        return (u*u+180*u+12500)%mod
    panel = [p for p,isprime in enumerate(primes_up_to(65000)) if isprime and p%4==3]
    rows = {}
    for p in panel:
        leg = pow(10,(p-1)//2,p)
        assert leg in (1,p-1)
        T = p-1 if leg==1 else p+1
        for ell in factors(T):
            while T%ell==0 and p10(2*M*(T//ell),p)==(1,0):
                T//=ell
        assert p10(2*M*T,p)==(1,0)
        assert all(p10(2*M*(T//ell),p)!=(1,0) for ell in factors(T))
        a,b = p10(4*M,p)
        u,v = p10(4*R,p)
        roots = []
        for s in range(T):
            w = u-1
            if (w*w+180*w+12500)%p==0:
                roots.append(s)
            u,v = (a*u+10*b*v)%p,(b*u+a*v)%p
        if not roots:
            continue
        digits = []
        q = p*p
        for s in roots:
            f,df = W(s,q), (W(s+T,q)-W(s,q))%q
            assert f%p==df%p==0 and df
            digit = -(f//p)*pow(df//p,-1,p)%p
            k = s+T*digit
            assert W(k,q)==0
            digits.append(k%p)
            if p in (839,25799):
                # Follow the unique branch twice more with discrete carry.
                for e in (2,3):
                    step,base = T*p**(e-1),p**e
                    value = W(k,p*base)
                    delta = (W(k+step,p*base)-value)%(p*base)
                    assert value%base==delta%base==0 and delta
                    k += step*(-(value//base)*pow(delta//base,-1,p)%p)
                    assert W(k,p*base)==0
        rows[p] = T,roots,digits
    return panel,rows

def panel_average(panel, rows):
    assert (len(panel),len(rows),sum(len(s) for _,s,_ in rows.values()))==(3257,103,221)
    assert sha256(repr(sorted(rows.items())).encode()).hexdigest() == (
        "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a")
    period = lcm(*(t for t,_,_ in rows.values()))
    shared = {p for p in rows if period%p==0}
    assert shared=={839,25799} and all(period%(p*p) for p in shared)
    assert len(set().union(*(factors(t) for t,_,_ in rows.values())))==102
    moduli = {p:t*(p if p in shared else 1) for p,(t,_,_) in rows.items()}
    components = []
    remain = set(rows)
    while remain:
        c = {min(remain)}
        while True:
            enlarged = c | {q for q in remain if any(gcd(moduli[p],moduli[q])>1 for p in c)}
            if c==enlarged:
                break
            c = enlarged
        remain -= c
        components.append(c)
    averages = {}
    sizes = []
    for c in components:
        options = []
        sizes.append(lcm(*(moduli[p] for p in c)))
        for p in sorted(c):
            t,roots,digits = rows[p]
            beta = F(p,p+1)
            row = [((),F(1))]
            for s,h in zip(roots,digits):
                row.append((((s,t),), -1 if p in shared else -beta))
                if p in shared:
                    row.append((((s,t),(h,p)),beta))
            options.append(row)
        total = F(0)
        # Direct inclusion-exclusion, with no progressive CRT contraction.
        for choice in product(*options):
            constraints = sum((r for r,_ in choice),())
            if all((a-b)%gcd(m,n)==0 for (a,m),(b,n) in combinations(constraints,2)):
                total += prod(w for _,w in choice)/lcm(*(m for _,m in constraints))
        averages[tuple(sorted(c))] = total
    assert len(averages)==92 and (sum(sizes),max(sizes))==(379283430,332781301)
    for pair in ((839,45307),(25799,51599)):
        marginals = []
        for p in pair:
            t, roots, _ = rows[p]
            marginals.append(1-F(p*len(roots), (p+1)*t))
        assert averages[pair] != prod(marginals)
    assert averages[(839,45307)]==F(1660459213783,1672400060940)
    assert averages[(25799,51599)]==F(2860809947697,2861919188600)
    exact = prod(averages.values())
    assert len(str(exact.numerator))==len(str(exact.denominator))==639
    assert sha256(str(exact).encode()).hexdigest()==(
        "6eeef50ff9767ee43d0ac9e911db802ef0e0e5654505314015ccd7198b25274f")
    print("1434 all 3257 inert primes, 103 active, 221 root/lift addresses, 92 components")
    print("1434 two shared-prime components", [(c,str(averages[c])) for c in ((839,45307),(25799,51599))])
    print("1434 exact density", exact)

def main():
    original = source(213,"verify_nine.py")
    R,M = original["R"],original["M"]
    check_first48(R,M)
    panel_average(*gen_panel(R,M))

if __name__ == "__main__":
    main()
