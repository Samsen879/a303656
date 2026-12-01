from ast import Assign, Name, literal_eval, parse
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from sys import argv


def primes(n):
    sieve = bytearray(b"\1") * (n+1)
    sieve[0:2] = bytes(2)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if sieve[p]]


def exact_sieve():
    # Occupancy on one arithmetic progression, with one omitted prime,
    # one collision prime, and fractional endpoints.
    labels, modulus, residue = (0, 11, 38), 216*7**2, 71
    P = [11,19,23,31]
    assert gcd(modulus, prod(P)) == 1
    g = {p: F(len({s%p for s in labels}),p) for p in P}
    R = 220
    subsets = {prod(qs): qs for j in range(len(P)+1)
               for qs in combinations(P,j)}
    support = sorted(d for d in subsets if d <= R)
    h = {d: prod(g[p]/(1-g[p]) for p in subsets[d]) for d in support}
    J = sum(h.values())
    rho = {d: (-1)**len(subsets[d]) * sum(h[m] for m in support if m%d == 0)
           / (J*prod(g[p] for p in subsets[d])) for d in support}
    assert rho[1] == 1 and max(map(abs,rho.values())) == 1
    assert sum(rho[d]*rho[e]*prod(g[p] for p in subsets[lcm(d,e)])
               for d,e in product(support,repeat=2)) == 1/J
    lo, hi = F(1,3), F(33333,7)
    counts = {m:0 for m in subsets}
    squared, surviving = F(0), 0
    for i in range(int(lo)+1,int(hi)+1):
        n = modulus*i+residue
        bad = prod(p for p in P if any((n-s)%p == 0 for s in labels))
        squared += sum(rho[d] for d in support if bad%d == 0)**2
        surviving += bad == 1
        for m in counts:
            counts[m] += bad%m == 0
    err = {m: abs(F(count)-(hi-lo)*prod(g[p] for p in subsets[m]))
           for m,count in counts.items()}
    assert all(err[m] <= prod(len({s%p for s in labels}) for p in subsets[m])
               for m in counts)
    assert surviving <= squared <= (hi-lo)/J + sum(
        abs(rho[d]*rho[e])*err[lcm(d,e)] for d,e in product(support,repeat=2))
    print("Selberg exact progression:", J, surviving)


def segmented_inert(first, size):
    remainder = [first+216*i for i in range(size)]
    valid, root = [True]*size, [1]*size
    for p in primes(isqrt(remainder[-1])):
        if p in (2,3):
            assert all(n%p for n in remainder)
            continue
        index = -first * pow(216,-1,p) % p
        for i in range(index,size,p):
            exp = 0
            while remainder[i]%p == 0:
                remainder[i] //= p
                exp += 1
            if p%4 == 3:
                valid[i] &= exp%2 == 0
                root[i] *= p**(exp//2)
    return [d if ok and n%4 != 3 else 0 for d,ok,n in zip(root,valid,remainder)]


def boolean_controls():
    exact_sieve()
    s,t = 3**8+5**8,3**16+5**8
    for left, expected in [(61900000,(479,-745)),(65200000,(-673,1193))]:
        first = left+1+(71-left-1)%216
        N = 1+(left+100000-first)//216
        aa,bb = [segmented_inert(first-q,N) for q in (s,t)]
        output = []
        for cap in (10**9,3):
            a,b = [[int(0<v<=cap) for v in row] for row in (aa,bb)]
            output.append(sum((a[i]-a[j])*(b[i]-b[j])
                              for i,j in combinations(range(N),2)))
        assert tuple(output)==expected
        print("signed segmented physical slice:", N, *output)
    t = 3**16+5**80
    # Construct the witnesses by differences of squares, and find them
    # by searching the native congruences on the second coordinate.
    for r in (71,179):
        b = 648
        for y in range(1,2000):
            x = (t-s)//4-b*y
            a1,a2 = (x+1)**2+(y+b)**2,(x-1)**2+(y-b)**2
            if s+a1==t+a2 and (s+a1)%216==r and a1%49==0 and a2%7==5:
                print("cross-slice witness:",r,y)
                break
        else:
            raise AssertionError(r)


def pell_controls():
    defs={}
    for node in parse(Path("sources/1885/check.py").read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            name=node.targets[0].id
            if name in {"E","S","BASE"}:
                defs[name]=literal_eval(node.value)
    E,S,(a,b) = (defs[q] for q in ("E","S","BASE"))
    def state(e,m):
        def mul(x,y):
            return tuple(sum(x[i+k]*y[2*k+j] for k in range(2))%m
                         for i in (0,2) for j in (0,1))
        base = (a,b*250,b,a)
        reg = (1,0,0,1)
        for bit in bin(e)[2:]:
            reg = mul(reg,reg)
            if bit=="1":
                reg = mul(reg,base)
        return reg[0],reg[2]
    def w(z):
        return (10*z*z+2)**2-4*z*z+1
    for z in range(2,81,2):
        T=50*z*z+9
        rep=sum(isqrt(w(z)-x*x)**2==w(z)-x*x
                for x in range(1,isqrt(w(z))+1,2))
        count=0
        for D in range(T//11+1+((2-(T//11+1))%5),T//2+1,5):
            q = (11*D-T)*D-1
            j = isqrt(q)
            if j%5==0 and j*j==q:
                assert j>0 and (198*D-9*T)>60*j
                count+=1
        assert count==rep,(z,count,rep)
    rows=[(6829,683,23306531460,3,772),(7793,433,197,1,6585),
          (9421,673,22,1,8742)]
    moduli=[period*p**e for p,period,_,e,_ in rows]
    M=prod(moduli)
    A=sum(b0*(M//m)*pow(M//m,-1,m)
          for (_,_,b0,_,_),m in zip(rows,moduli))%M
    assert (A,M)==(3296195876931712757232533829,4653681776289980415107051899)
    Q=set(primes(10000))
    for (p,period,b0,e,u),m in zip(rows,moduli):
        assert p in Q and period in Q and p%4==1
        assert state(S,p)!=(1,0) and state(S*period,p)==(1,0)
        assert state(S*m,p**(e+1))==(1,0)
        assert state(S*(m//p),p**(e+1))!=(1,0)
        for k in (-1,0,1):
            assert w(state(E+S*(A+k*M),p**(e+1))[1])%p**(e+1)==u*p**e
    p,period=6829,683
    tick,state_at=648,lambda n,m: w(state(E+S*n,m)[1])%m
    slope=(state_at(tick+period,p*p)-state_at(tick,p*p))//p%p
    assert state_at(tick,p)==0 and slope==5508
    for e in range(1,8):
        old=state_at(tick,p**(e+1))
        stride=period*p**(e-1)
        assert old%p**e==0
        for digit in (0,1,p-1):
            assert state_at(tick+digit*stride,p**(e+1))==(old+digit*slope*p**e)%p**(e+1)
        nz_digit=(1-old//p**e)*pow(slope,-1,p)%p
        zero_digit=(-old//p**e)*pow(slope,-1,p)%p
        assert state_at(tick+nz_digit*stride,p**(e+1))==p**e
        tick += zero_digit*stride
    for b0,e,u in ((205,1,276),(1010400,2,757)):
        p=1439
        m=719*p**e
        assert state(S*719,p)==(1,0) and state(S,p)!=(1,0)
        graft=A+M*((b0-A)*pow(M,-1,m)%m)
        assert w(state(E+S*graft,p**(e+1))[1])%p**(e+1)==u*p**e
    p=4259
    z=state(E,p*p)[1]
    assert (2*(5*w(z)-25)+73)%(p*p)==4017*p
    print("40 even Z counts; exact CRT periods, grafts, e73; verified lifting depths 1–7")


def ideal_controls():
    C,num = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
    assert num==0 and C%2==1
    s=isqrt(C)+452
    P=s*s-C
    assert P.bit_length()==426 and P>4*s and gcd(C,s)==1
    def cases(p):
        A=isqrt(p//3)
        ks=[k for k in range(1,A.bit_length()) if 4*(2**(3*k))>=p]
        # Newton with inverse derivative doubles 2-adic precision.
        precision,r = 1,0
        c=(p+1)//4
        while precision < 3*ks[-1]:
            precision*=2
            q=2**precision
            r=(r-(r*r-r+c)*pow(2*r-1,-1,q))%q
        def shortest(exp):
            a=2**exp
            u=r%a
            # Use the conjugate root, then Lagrange reduction of the
            # metric Gram matrix with scale 2.
            b=2*u-1
            A,B,C=2*a,b,2*((u*u-u+c)//a)
            assert A*C-B*B==p
            while True:
                if A>C:
                    A,B,C=C,-B,A
                if 2*abs(B)<=A:
                    assert A%2==0
                    return A//2
                k=(2*B+A)//(2*A)
                B,C=B-k*A,C-2*k*B+k*k*A
        return ks,[k for k in ks if shortest(k)>1 and shortest(3*k)==1],min(shortest(3*k) for k in ks)
    ks, hits, smallest = cases(P)
    assert ks==list(range(142,213)) and not hits
    assert (isqrt(P//3).bit_length(),isqrt(4*isqrt(P//3)**3//P).bit_length())==(213,107)
    controls = ((31,1,113,1,1,7,-3,(1201,4),(7,8)),
                (367,3,929,41,1,4,9,(12431,1328),(20,23)))
    for p,k,c,x0,y0,u,v,witness,coords in controls:
        assert cases(p)[1]==[k]
        a=2**k
        r3=(-((x0-y0)//2)*pow(y0,-1,a**3))%a**3
        assert (r3*r3-r3+(p+1)//4)%a**3==0
        r=r3%a
        def mul(z,w):
            return (z[0]*w[0]-p*z[1]*w[1], z[0]*w[1]+z[1]*w[0])
        beta=a*u+F(1-2*r,2)*v,F(v,2)
        assert beta[0]**2+p*beta[1]**2==a*c
        quotient=mul(mul(mul(beta,beta),beta),(F(x0,2),F(-y0,2)))
        assert tuple(abs(q/a**3) for q in quotient)==witness
        x,y=witness
        assert x*x+p*y*y==c**3 and gcd(y,c)==1
        # Check the exact source shift and Gaussian congruence via s^2=C+P.
        shift=isqrt(c+p)
        assert shift*shift==c+p
        t=x*pow(shift*y,-1,c)%c
        assert t*t%c==c-1 and coords[0]**2+coords[1]**2==c
        assert any((u*t-v)%c==0 for u,v in (coords,coords[::-1],(coords[0],-coords[1]),(coords[1],-coords[0])))
    print("71 independent reduced cube ideals; minimum leading coefficient",smallest)


{"1917": boolean_controls,"1919": pell_controls,"1918": ideal_controls}[argv[1]]()
