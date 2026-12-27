"""W4-R04-S3 (REF-DARITH), independent bounded arithmetic certificates.
Run with python3 -IS W4-R04-S3-verify.py [path/to/frozen/fibrekit.py].
Tests use only the standard library. All acceptance comparisons are exact.
"""
from fractions import Fraction as F, Fraction
from hashlib import sha256
from itertools import combinations
from math import factorial, gcd, isqrt, prod
from pathlib import Path
from time import perf_counter, process_time
import importlib.util
import math
import sys

def ln_interval(x, n=72):
    x = F(x)
    assert 1 <= x <= 11
    y = (x-1)/(x+1)
    v = sum(2*y**(2*i+1)/(2*i+1) for i in range(n))
    return v, v+2*y**(2*n+1)/((2*n+1)*(1-y*y))

def exp_interval(x, n=24):
    x=F(x)
    assert 0 <= x <= 2
    partial=sum(x**i/factorial(i) for i in range(n+1))
    return partial,partial+x**(n+1)/factorial(n+1)/(1-x/(n+2))

def native_head():
    old=8
    quotients=[]
    for k in range(1,10):
        H=3**k
        new=gcd(9**H-1,25**H-1)
        q,r=divmod(new,old)
        assert not r
        quotients.append(q)
        old=new
    assert quotients==[7,19,109,163,487,1459,1,1,39367]
    print('Q_1..Q_9',quotients)
    # A prime q=2*3^a+1 through a=30 can be excluded by a single
    # Fermat witness, or certified by an element of exact order 3^a
    # modulo every prime divisor. No search outside the frozen prefix.
    admissible=[0]
    for a in range(1,31):
        h=3**a
        q=2*h+1
        if pow(2,q-1,q)!=1:
            continue
        witnesses=[t for t in (9,25) if pow(t,h,q)==1 and gcd(pow(t,h//3,q)-1,q)==1]
        assert witnesses and (h+1)**2>q
        admissible.append(a)
    assert admissible==[0,1,2,4,5,6,9,16,17,30]
    for a in range(31,61):
        if a%4!=3 and a%6!=1:
            p=2*3**a+1
            e=(8*a-1)//9
            assert pow(9,3**e,p)!=1 and pow(25,3**e,p)!=1 and e+1>=27
    print('generator exponents through 30',admissible)
    return admissible

def head_windows(aa):
    gen=[1+2*3**a for a in aa if a<=9]
    semi=[]; single=[]; mixed=[]; pair=[]; full=[]
    for k in range(5,10):
        H=3**k
        D=103859419 if k<=8 else 2094938071
        lo=(10**7-1)//(2*H); hi=(D-1)//(2*H)
        # Strip the seven permitted prime factors from consecutive odd m.
        # Only the three archived semigroup windows need this enumeration.
        if k>=7:
            fits=0
            for m in range(lo+1+(lo%2),hi+1,2):
                n=m
                for q in gen:
                    while n%q==0: n//=q
                fits+=n==1
            semi.append(fits)
        def power_count(bases,minimum):
            count=0
            for q in bases:
                n=q**minimum
                while n<=hi:
                    count+=n>lo
                    n*=q
            return count
        single.append(power_count(gen[1:],1))
        full.append(power_count((3,5,7,11),k))
        pair.append(sum(lo<a*b<=hi and gcd(1+2*H*a*b,35)==1
                        for a,b in combinations(gen,2)))
        mixed.append(sum(lo<1+2*3**a*5**b<=hi and (a-b)%6!=1 and
                         gcd(1+2*H*(1+2*3**a*5**b),35)==1
                         for a in range(1,11) for b in range(1,8)))
    assert semi==[44,32,89] and single==[4,4,3,3,9] and pair==[3,1,5,2,7]
    assert mixed==[8,8,0,6,13] and full==[5,3,2,1,1]
    print('archived windows: semigroup, power, two factors, mixed, k-full',
          semi,single,pair,mixed,full)

def middle_budget(aa):
    # Binary multiplicities: any v>=0 has one binary expansion.
    # Replace each unrestricted geometric factor by (1+z^w)(1+z^(2w))...
    # For each binary choice use a 0/1 descending update.
    N=5099
    weights=[5]
    weights.extend(5*a+3 for a in range(1,(N-3)//5+1)
                   if (a in aa if a<=30 else a%12 in (0,2,4,5,6,8,9,10)))
    C=[1]+[0]*N
    for w in weights:
        z=w
        while z<=N:
            for j in range(N,z-1,-1):
                C[j]+=C[j-z]
            z*=2
    assert C[-1]==9165099093088248042663
    # Two prefix sums give S(B)=sum_{j<B}(B-j)c_j.
    S=[0]; n=0
    for x in C:
        n+=x
        S.append(S[-1]+n)
    total=F()
    for k in range(10,61):
        b=k*(3*k-10)//2
        alpha=F(1) if k==10 else F(2,3)
        total+=(5*alpha+F(S[b],3**k))/(5*k+b)
    assert F(23402469,10**8)<total<F(23402470,10**8)
    print('degrees, weights, last coefficient, middle sum',len(C),len(weights),C[-1],total)
    return total

def analytic_margins(middle):
    l2,L2=ln_interval(2); l3,L3=ln_interval(3); l5,L5=ln_interval(5)
    el,eu=exp_interval(1)
    assert (F(8,3)<el<eu<F(27183,10000) and F(10986,10000)<l3<L3<F(11,10))
    assert 7*ln_interval(10)[0]>16
    r=F(43,50)
    assert exp_interval(F(17,18)+F(63,20000))[1]<3*r
    tail=r**61*(61/(1-r)+r/(1-r)**2)/7
    assert tail<F(7,1000)
    A=F(29,200)+F(47,200)+F(5,61**2)+F(10,183)+F(7,1000)
    assert eu**4<61 and l5>F(3,2)
    extra=6*L3*(F(1,61*62500)+F(2,3)/(2000*F(5,2)))
    assert extra<F(9,10000)
    assert F(4,9)-A-F(9,10000)==F(4,9)-(F(4945081,11163000)+F(9,10000))>0
    print('rounded cap before E fee; remaining certified margin', A, F(4,9)-A-F(9,10000))
    # theta range from the factorial weights, no prime count at 2^24.
    good=[n for n in range(30) if n-n//2-n//3-n//5+n//30==1]
    assert good==[1,2,3,4,5,7,8,9,11,13,14,17,19,23,29]
    t=2**24; lt=24*L2
    loA=(14*l2+9*l3+5*l5)/30
    hiA=(14*L2+9*L3+5*L5)/30
    lower=loA-5*(1+lt)/t-F(21,10)*(F(1,2**12)+F(22,2**16))
    upper=F(6,5)*hiA+5*(1+lt)**2/t
    assert F(92,100)<lower<upper<F(1106,1000)
    for M,n,A0,C in [(8,26,F(17,2),38006),(6,38,F(13,2),5000000)]:
        assert (l3-(A0+F(1,2000))/M)/2-C*n*L2/2**n>F(1,256)
    assert (l3-(F(109,20)+F(1,2000))/5)/2-F(1,4096)>F(1,256)
    # Actual integer radii in the ambiguous comparison in Section 4.6.
    H=3**11; j=H.bit_length()-1; L=1+j.bit_length()
    assert (j,L)==(17,6) and 32*L**2*4**3<=2**j<32*L**2*5**3
    assert ln_interval(11)[0]>2 and ln_interval(11)[1]<3
    assert l3>1 and 2*L2<F(3,2)
    # 12 < s*t^2 < 25 entails R_real in (1,2), quoted real ratio > 1/64.
    assert 2048*25<H<2048*12*8 and 36>25
    print('radius k=11 lambda=1: R=1, U=4. Real-radius comparison only.')

def odd_factors(n):
    assert n&1
    d=3
    fs=[]
    while d*d<=n:
        e=0
        while n%d==0:
            n//=d
            e+=1
        if e:
            fs.append((d,e))
        d+=2
    if n>1: fs.append((n,1))
    return fs

def stripped(t):
    for d in (2,3,5):
        while t%d==0: t//=d
    return t

def odd_candidates():
    # This toy census has M=4, k<=5. No primality test of P=1+2Hm.
    # Classify real primitive possibilities by the independently computed Q_k.
    for k in range(1,6):
        H=3**k; bound=isqrt(H**3)
        old=gcd(9**(H//3)-1,25**(H//3)-1)
        Qk=gcd(9**H-1,25**H-1)//old
        n=0; plain=0; native=[]; empty=0
        for m in range(1,bound+1,2):
            fs=odd_factors(m)
            coarse=[q for q,v in fs if 16*q>k*k]
            r=prod(q for q in coarse if stripped(q-1)**2>k)
            if r*r<=H:
                n+=1
                empty+=r==1
                plain+=prod(coarse)**2<=H
                P=1+2*H*m
                if Qk%P==0:
                    # In this control the Q_k themselves are 7,19,109,163,487.
                    assert P==Qk and all(P%d for d in range(2,isqrt(P)+1))
                    native.append(m)
        print('toy: k,U,N,plain,empty bad radical,actual inert cofactor',k,bound,n,plain,empty,native)
        assert len(native)==int(k!=3)
        assert plain<=n and n>len(native)

def series_constants():
    # 0<=x<2, positive Taylor terms, geometric bound for the remaining terms.
    def eup(x):
        x=F(x)
        return sum(x**i/factorial(i) for i in range(25))+x**25/factorial(25)/(1-x/26)
    def powersum(r,n): return r**n/(1-r)
    r=F(347,500)
    assert r**3>F(1,3)
    assert F(38,6561)<F(1,100)
    assert (F(1,100)-F(38,6561))**3>F(8,3)**3*F(10,3**20)
    assert (F(1,180)-F(1,243))**3>F(14,15)**3*F(10,3**20)
    assert F(377,252)**3<F(7,8)**3*5
    assert F(15,11*3**8)<F(1,16)**3
    joint=F(1090,19683)+F(7,8)*(r/27+(1+r+r*r)/(81*(1-r**4)))+F(1,2*3**9)+F(1,950)
    assert joint==F(41619917597887349,379926382189068000)<F(11,100)
    assert F(328,19683)+F(63,100)*r/(27*(1-r))<F(7,100)
    L=sum(F(1,3**k) for k in (16,17,30))
    A=F(53,2187)+F(19,2916)*(F(26,15)+F(7,5)*F(20,13))+L+F(30,3**27)+F(1,3000)
    assert A==F(133549431106208179,2676584717230437000)<F(1,20)
    fhead=F(508,19683); main=F(2,3)*sum(F(1,k) for k in (10,11,12))+F(1,3)*(F(1,10)-F(1,13))
    assert fhead+main+F(3,52)*powersum(F(4,5),10)==F(1359523532866,5497400390625)<F(1,4)
    # Exponential tails. Threshold 1/4 in the k-full bound.
    assert F(10986,10000)/3-1/(8*F(10986,10000))>F(1,4)
    assert eup(F(1,4))<F(4,3)
    assert F(2,3)*(1+F(1,4)+F(1,9)+F(1,16)+F(1,25)+F(1,5))<F(10,9)
    # Endpoint Laplace, two prime bands, tilt and trial division constants.
    c=F(1,10**6)
    assert 2*35+4*(5+2)<128
    assert F(91,100)-F(111,200)>F(1,10)
    assert 8*(F(91,800)-F(111,1600))**2>F(1,10)**2
    assert F(1,1280)-4*3*3*c>F(1,2000)
    u=200
    assert F(201,200)**2*2<3
    assert 64000**2*u**7<2**(u//2)
    assert 380*8000*u**3*(1+u)<2**(u//2)
    assert 6*u**2<c*2**(u//4)
    assert F(3,32000)<F(1,8000)
    # Test the boundary conditions of the abstract-group relation,
    # including odd and even k; its proof for every k is analytic.
    mod=3; v=1
    for level in range(2,15):
        roots=[v+b*mod for b in range(3) if ((v+b*mod)**2+2)%(3*mod)==0]
        assert len(roots)==1
        mod*=3;v=roots[0]
        if level<=9:
            boxes=isqrt((mod-1)//3)
            for b in range(1,boxes+1):
                s=b*v%mod
                assert min(s,mod-s)>boxes
    print('bounded rational and formal-order checks PASS')

def first_true(test):
    low, high = 0, 1
    while not test(high):
        low, high = high, 2 * high
    while low + 1 < high:
        mid = (low + high) // 2
        if test(mid):
            high = mid
        else:
            low = mid
    return high


def floor_sum(n, modulus, slope, offset):
    """Sum floor((slope*t+offset)/modulus), t=0,...,n-1."""
    total = 0
    while True:
        a, slope = divmod(slope, modulus)
        b, offset = divmod(offset, modulus)
        total += a * (n * (n - 1) // 2) + b * n
        last = slope * n + offset
        if last < modulus:
            return total
        n, offset = divmod(last, modulus)
        slope, modulus = modulus, slope


def positive_columns(H, d, r):
    """Relations A+dB=0 mod H with |A|<=r, 1<=B<=r."""
    return floor_sum(r, H, d, d + r) - floor_sum(r, H, d, d - r - 1)


def audit_floors():
    for n in range(9):
        for m in range(1, 9):
            for a in range(-3, 7):
                for b in range(-9, 10, 3):
                    assert floor_sum(n, m, a, b) == sum((a*i+b)//m for i in range(n))


def log3_order(base, p, k):
    for j in range(k+1):
        if pow(base, 3**j, p) == 1:
            return j
    raise ValueError('order does not divide H')


def full_generator_log(p, g, t, k):
    residue, place = 0, 1
    for i in range(k):
        # Enumerate all three lifts, using shrinking exponents.
        e = 3**(k-i-1)
        lifts = [r for r in (residue, residue+place, residue+2*place)
                 if pow(g, e*r, p) == pow(t, e, p)]
        assert len(lifts) == 1
        residue, place = lifts[0], place*3
    return residue


def j(n):
    return n.bit_length()-1


def c(k):
    jH = j(3**k)
    return (jH+1)*(1+jH.bit_length())**2


def entry_tests(p, k, small_k, rho):
    H, b = 3**k, 3**small_k
    z = j(H)
    y = max(3, math.isqrt(z+1))
    assert 5 <= y < 7
    # m=1, J=1 and K=0, so R_y=1 and no Q-test.
    def rough(lam):
        T = lam*c(k)
        P = math.prod(1+(T-1)//j(q) for q in (3,5))
        return lam*(z+1)**2*P > 2**z
    checks = [
        lambda lam: lam*c(k) > H,
        lambda lam: b*lam*c(small_k) > H*j(p),
        rough,
        lambda lam: 32*lam*(1+z.bit_length())**2*rho**3 > 2**z,
        lambda lam: max(9,lam) >= k,
    ]
    assert 2*5**9+1 <= 10**7 < 2*5**10+1
    return [first_true(fn) for fn in checks]


def main(reference=None):
    audit_floors()
    pairs, moduli, rows = [], set(), []
    for k in range(1,31):
        H = 3**k
        for m in range(1,math.isqrt(math.isqrt(math.isqrt(H)))+1,2):
            p = 2*H*m+1
            if p <= 10**7:
                continue
            pairs.append((k,m))
            moduli.add(p)
            if pow(9,H,p) != 1 or pow(25,H,p) != 1:
                continue
            l3, l5 = (log3_order(base,p,k) for base in (9,25))
            if max(l3,l5)!=k:
                continue
            assert m == 1
            g,t = (9,25) if l3==k else (25,9)
            # Every prime factor l has ord_l(g)=H, so l>=H+1.
            assert math.gcd(pow(g,H//3,p)-1,p) == 1 and (H+1)**2 > p
            assert p%4==3 and pow(9,(3**l3+1)//2,p)==p-3
            d = full_generator_log(p,g,t,k)
            rho = first_true(lambda r: positive_columns(H,d,r)>0)
            assert rho < H//2
            col_counts = [positive_columns(H,d,r) for r in (rho-1,rho)]
            checks = entry_tests(p,k,min(l3,l5),rho)
            certificates = {
                16: (24_212_572, 4_450, (2737,-4450), [45_991,1,1,1,16]),
                17: (104_564_853, 7_596, (3773,7596), [132_861,1,1,1,17]),
                30: (84_686_327_651_192, 13_959_020, (387559,-13959020),
                     [87_538_746_639,1,29,1,30]),
            }
            pinned_d, pinned_rho, (x,y), pinned_checks = certificates[k]
            assert (d,rho,checks)==(pinned_d,pinned_rho,pinned_checks)
            assert col_counts==[0,1] and gcd(x,y)==1
            assert pow(9,x,p)*pow(25,y,p)%p==1
            assert max(abs(x),abs(y))==rho and rho*(abs(x)+abs(y))<H
            assert j(3**min(l3,l5))=={16:25,17:23,30:47}[k]
            rows.append((p,k))
            print('p,k,logs,m,d,rho,columns(before/at),tests,T/lambda,weight:',
                  p,k,(l3,l5),m,d,rho,col_counts,checks,c(k),Fraction(1,H))
    assert (len(pairs),len(moduli),rows)==(217,154,[(86093443,16),(258280327,17),(411782264189299,30)])
    print('pairs,distinct moduli,primitive primes:',len(pairs),len(moduli),len(rows))
    print('unit endpoints:',3**32//c(32), 'growth endpoints:', 3**31//(21*c(31)))
    assert (2*3**31+1)%5 == 0
    assert 3**32//c(32)==741504677411 and 3**31//(21*c(31))==12005313824
    assert 63**8<=3**31<84**8
    allowed = [k for k in range(32,44) if math.gcd(2*3**k+1,35)==1]
    tail = sum(Fraction(1,3**k) for k in allowed)/(1-Fraction(1,3**12))
    assert tail == Fraction(21529,27354695810095066140)
    mass = sum(Fraction(1,3**k) for _,k in rows)
    print('tail first exponents,upper width,three-hit mass:',allowed,tail,mass)
    if reference is not None:
        file_path=Path(reference)
        assert sha256(file_path.read_bytes()).hexdigest()==(
            'ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674')
        spec=importlib.util.spec_from_file_location('fibrekit',file_path)
        kit=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(kit)
        kit._np = None  # force exact integer fibre_counts
        for p, k, k3, k5 in ((86093443,16,16,16), (258280327,17,15,17),
                               (411782264189299,30,30,30)):
            assert kit.is_inert(p) and kit.top_prime(p)==3
            assert kit.periods(p)==(3**k3,3**k5)
            assert (p-1)//(2*3**k)==1
        for p in (7,19,163,487):
            h,t=kit.periods(p)
            counts=kit.fibre_counts(p,(1,0))
            assert counts[0]==max(counts)==min(h,t)
            for parity in kit.CLASSES:
                counts=kit.fibre_counts(p,parity)
                assert sum(counts)==h*t and max(counts)<=min(h,t)
            print('small torus, orders, zero mass:',p,(h,t),Fraction(1,max(h,t)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    if len(sys.argv) > 2:
        raise SystemExit('Expected optional path to frozen fibrekit.py')
    wall, cpu = perf_counter(), process_time()
    a = native_head()
    head_windows(a)
    mid = middle_budget(a)
    analytic_margins(mid)
    odd_candidates()
    series_constants()
    main(sys.argv[1] if len(sys.argv) == 2 else None)
    print('PASS combined wall_seconds', perf_counter()-wall,
          'process_seconds', process_time()-cpu)
