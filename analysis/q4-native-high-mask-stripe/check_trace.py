"""Exact native nonzero modes in the two stationary frequency subintervals."""
from bisect import bisect_left
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path

here = Path(__file__).resolve().parent
seed = here/"check_endpoints.py"
source = seed.read_text()
suffix = "native.verify = verify\nnative.main()\n"
assert source.endswith(suffix)
source = source[:-len(suffix)]
pinned = {"__file__": str(seed)}
exec(compile(source,str(seed),"exec"),pinned)
native = pinned["native"]
previous = pinned["verify"]

BASES = (6659452801,25305920641,31965373441,35961045121,45284279041,
         51943731841,69258309121,71922090241,74585871361,90568558081,
         95896120321)
assert all(p%2 and all(p%d for d in range(3,isqrt(p)+1,2)) for p in BASES)


def powers(p, cap):
    seq = [1,p]
    while seq[-1]<cap:
        seq.append(seq[-1]*p)
    return seq


def nearest_square(target, fixed, primes):
    limit = isqrt(target//fixed)
    out = []
    for p,q in combinations(primes,2):
        candidates = []
        qp = powers(q,limit)
        for ap,pa in enumerate(powers(p,limit)[1:],1):
            v = bisect_left(qp,limit//pa,1)
            for aq in (max(1,v-1), min(v,len(qp)-1)):
                n = fixed*(pa*qp[aq])**2
                candidates.append((abs(F(n,target)-1),n,((p,2*ap),(q,2*aq))))
        out.append(min(candidates))
    return out


def choose_pair(P,M,primes,p0):
    shared = (p0*p0,p0) if p0 else (1,1)
    plus = nearest_square(M*P,shared[0],primes)
    minus = nearest_square(2*M*P,shared[1],primes)
    _,a,b = min((max(a[0],b[0]),a,b) for a in plus for b in minus
                if not ({p for p,_ in a[2]} & {p for p,_ in b[2]}))
    assert max(a[0],b[0])<F(1,50)
    return (a[1],b[1]),(a[2],b[2])


def square_root_mod_prime(n,p):
    """Tonelli--Shanks on a certified odd prime."""
    n %= p
    if not n:
        return 0
    if pow(n,(p-1)//2,p)!=1:
        return None
    q = p-1
    m = 0
    while q%2==0:
        q //= 2
        m += 1
    z = next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    c = pow(z,q,p)
    t = pow(n,q,p)
    r = pow(n,(q+1)//2,p)
    while t!=1:
        i = next(i for i in range(1,m) if pow(t,1<<i,p)==1)
        b = pow(c,1<<(m-i-1),p)
        r,t,c,m = r*b%p,t*b*b%p,b*b%p,i
    assert r*r%p==n
    return r


def lifted_root(n,p,a):
    r = square_root_mod_prime(n,p)
    if r is None:
        return None
    assert r
    inv = pow(2*r,-1,p)
    mod = p
    for _ in range(a-1):
        r += mod*(((n-r*r)//mod*inv)%p)
        mod *= p
    assert (r*r-n)%mod==0
    return r


def closes_small_arc(z,m):
    r = z%m
    return 3*min(r,m-r)<=m


def shared_survival(t,S,n,Q,V,d,M,h,p):
    q = p*p
    t0 = t*pow(S//q,-1,q)%q
    if t0%p==0:
        return False
    a = 4*h*pow(M*(n[0]//q),-1,q)%q
    b = -4*h*pow(M*(n[1]//p),-1,p)%p
    z = square_root_mod_prime(a*d*V[0]*pow(t0,-1,p),p)
    if z is None:
        return False
    assert z
    phases = []
    for signed in (z,-z):
        u = (signed-Q[0])*pow(d*V[0],-1,p)%p
        qp,qm = (Q[i]+d*V[i]*u for i in range(2))
        assert (t0-a*d*V[0]*pow(qp,-2,p))%p==0
        if qm%p:
            phases.append((t0*u+a*pow(qp,-1,q)+p*b*pow(qm,-1,p))%q)
    assert phases
    return len(phases)==1 or closes_small_arc(phases[0]-phases[1],q)


def verify(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    e,f,jb = (3,2,1) if extended else (2,1,0)
    residue = {73:(3128,40857),181:(223,180673)}[phase][extended]
    m = mm[0]
    V = tuple(b-a for a,b in zip(m,mm[1]))
    T = root(X**4,5)
    P = root(X**3,16)*isqrt(T)
    N = root(X,2)
    W = T//root(X,4)
    C = 2*angles[0]%M
    target = 59*int(F(C*(m[1]+V[1]*T),59*m[1]))+2*59+jb
    low = (target-F(1,2)-C)*m[1]/(C*V[1])
    r = low.__ceil__()
    d59 = 59**(e+1)
    r += (residue-r)%d59
    def shifted(s):
        return tuple(a+v*s for a,v in zip(m,V))
    while gcd(*shifted(r))!=59**f:
        r += d59
    Q = shifted(r)
    assert T<=r<2*T and round(F(C*Q[1],m[1]))==target
    assert all(z%59**s==0 and z%59**(s+1) and gcd(z,M)==1 for z,s in zip(Q,(e,f)))
    d = d59*M  # exact allowed M class of the native 59-adic fiber
    x = tuple(a//3+(1-a//3)%M for a in m)
    primes = [p for p in BASES if p%M==1 and gcd(p,d*h*prod(V)*prod(Q))==1]
    assert len(primes)>=6
    for p0 in (0,primes[0]):
        n,factors = choose_pair(P,M,[p for p in primes if p!=p0],p0)
        assert gcd(*n)==(p0 or 1) and all(gcd(y,Z)==1 for y,Z in zip(n,Q))
        S = n[0]*n[1]//(p0 or 1)
        assert S>T*root(X,4) and all(gcd(y,d*v)==1 for y,v in zip(n,V))
        if p0:
            assert n[0]%p0**2==n[1]%p0==0 and n[0]%p0**3 and n[1]%p0**2
        k = tuple((a-y)//M for a,y in zip(x,n))
        assert all(a-M*t==y and 2*abs(t)<Z for a,t,y,Z in zip(x,k,n,Q))
        assert abs(F(k[0],P)+1)<F(1,25) and abs(F(k[1],P)+2)<F(1,20)
        c = F(-k[0]*W,2*V[0])
        betas = [(-k[0]*bp,k[1]*bm) for bp in (-F(W,2),F(W,2))
                 for bm in (-F(W,2),F(W,2))]
        ordered = sorted(betas,key=lambda b: sum(F(z,v) for z,v in zip(b,V)))
        for beta in ordered[:-1]:
            leading = sum(F(z,v) for z,v in zip(beta,V))
            assert leading < F(23,20)*c
        a = ordered[-1]
        def negative_derivative(rat):
            mod = shifted(rat*T)
            return sum(b*v/(z*z) for b,v,z in zip(a,V,mod))*T*T/c
        assert negative_derivative(F(4,3))>F(8,5)
        assert negative_derivative(F(3,2))<F(7,5)
        scale = d*c/(T*T)
        for edge in (-F(1,root(X,40)),F(1,root(X,40))):
            carrier = d*(F(53,77)-edge)
            assert scale<F(1,10000)
            assert 2*d*abs(edge)<F(1,4) and 2*d*abs(edge)>100*scale
            near = round(S*(carrier-F(3,2)*scale))
            assert S*scale>10**8
            good = veto = None
            for raw_t in range(near,near+16384):
                t = raw_t%S
                lead = (carrier-F(raw_t,S))/scale
                assert F(7,5)<lead<F(8,5)
                ok = True
                for i,powers_i in enumerate(factors):
                    for p,exponent in powers_i:
                        q = p**exponent
                        alpha = t*pow((S//q)*d*V[i],-1,q)%q
                        b = (1-2*i)*4*h*pow(M*(n[i]//q),-1,q)%q
                        if not alpha%p:
                            ok = False
                            break
                        s = lifted_root(alpha*b%q,p,exponent)
                        if s is None:
                            veto = t
                            ok = False
                            break
                        if not closes_small_arc(4*s,q):
                            ok = False
                            break
                    if not ok:
                        break
                if ok and (not p0 or shared_survival(t,S,n,Q,V,d,M,h,p0)):
                    good = t
                if good is not None and veto is not None:
                    break
            assert good is not None and veto is not None and good!=veto
        print(phase,(e,f),"shared (2,1)" if p0 else "coprime",
              "stationary local nonzero and veto at both actual carrier edges")


native.verify = verify
native.main()
