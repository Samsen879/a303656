"""Exact native interval-count certificate for the signed resonant cell."""
from fractions import Fraction as F
from math import gcd,isqrt,prod
from pathlib import Path

here = Path(__file__).resolve().parent

def load_seed(name):
    p = here/name
    s = p.read_text()
    suffix = "native.verify = verify\nnative.main()\n"
    assert s.endswith(suffix)
    out = {"__file__":str(p)}
    exec(compile(s[:-len(suffix)],str(p),"exec"),out)
    return out

source = load_seed("check_signed_dual.py")
trace = load_seed("check_trace.py")
native,previous = source["native"],source["verify"]
crt,merge = source["crt"],source["merge"]
enclose_sqrt = source["enclose_sqrt"]
BASES,nearest_square = trace["BASES"],trace["nearest_square"]


def fixed_prime(residue,M,avoid):
    assert gcd(residue,M)==1
    n = M+residue
    while gcd(n,avoid)>1 or any(n%d==0 for d in range(3,isqrt(n)+1,2)):
        n += M
    assert n%2 and n%M==residue and gcd(n,avoid)==1
    return n


def private_pair(P,M,p,Q,V):
    cplus = fixed_prime(pow(p,-2,M),M,p*Q[0]*V[0])
    cminus = fixed_prime(pow(p,-1,M),M,p*cplus*Q[1]*V[1])
    primes = [b for b in BASES if gcd(b,p*cplus*cminus*prod(Q)*prod(V))==1]
    sizes = (M*P,2*M*P)
    fixed = (p*p*cplus,p*cminus)
    aa,bb = (nearest_square(t,c,primes) for t,c in zip(sizes,fixed))
    error,x,y = min((max(x[0],y[0]),x,y) for x in aa for y in bb
                    if not ({r for r,_ in x[2]} & {r for r,_ in y[2]}))
    assert error<F(1,50)
    return (x[1],y[1]),(x[2]+((cplus,1),),y[2]+((cminus,1),))


def ceil_sqrt(x):
    r = isqrt(x)
    return r+(r*r<x)


def verify(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    # A fixed dyadic multiple remains in the same T asymptotic. It gives
    # slack for explicit constants in the finite discrepancy certificate.
    T = 2**48*root(X**4,5)
    P = root(X**3,16)*isqrt(T)
    K = root(X,5)
    N = root(X,2)
    A = F(P,N)
    L = 864*65
    D = M//L
    m = mm[0]
    V = tuple(b-a for a,b in zip(m,mm[1]))
    assert all(all(v%p==0 for p in (2,3,5,7,11,13)) for v in V)
    e,f,jb = (3,2,1) if extended else (2,1,0)
    residue = {73:(3128,40857),181:(223,180673)}[phase][extended]
    step = 59**(e+1)
    C = 2*angles[0]%M
    target = 59*int(F(C*(m[1]+V[1]*T),59*m[1]))+2*59+jb
    start = ((target-F(1,2)-C)*m[1]/(C*V[1])).__ceil__()
    p = next(p for p in (17,19,23,29,31,37,41,43,47) if gcd(p,M*step*prod(V))==1)

    def shifted(r):
        return tuple(a+b*r for a,b in zip(m,V))

    good = next(j for j in range(p) if all(z%p for z in shifted(j)))
    r0 = start+(crt(residue,step,good,p)-start)%(step*p)
    while gcd(*shifted(r0))!=59**f:
        r0 += step*p
    Q = shifted(r0)
    assert T<=r0<2*T<X and round(F(C*Q[1],m[1]))==target
    assert all(q%59**a==0 and q%59**(a+1) and gcd(q,M)==1
               for q,a in zip(Q,(e,f)))
    n,factors = private_pair(P,M,p,Q,V)
    private = n[0]//p**2,n[1]//p
    assert gcd(*n)==p and n[0]%p**3 and n[1]%p**2
    assert all(prod(q**a for q,a in fs)==z for z,fs in zip(private,factors))
    assert all(gcd(a,q*v*step)==1 for a,q,v in zip(n,Q,V))
    B = prod(private)
    S = p*p*B
    assert S==n[0]*n[1]//p
    x = tuple(a//3+(1-a//3)%M for a in m)
    k = tuple((a-y)//M for a,y in zip(x,n))
    assert tuple(a-M*t for a,t in zip(x,k))==n
    assert abs(F(k[0],P)+1)<F(1,25) and abs(F(k[1],P)+2)<F(1,20)

    def gamma_i(q,i):
        return (F(4*pow(x[i],-1,M)*pow(m[i],-1,M),M)-F(4,M*x[i]*m[i])
                +F(4,M*q)*(F(1,x[i])-F(1,n[i])))

    def gamma(q):
        return gamma_i(q[0],0)-gamma_i(q[1],1)

    for i in range(2):
        q = Q[i]
        original = (-F(4,M*x[i])*(F(1,m[i])-F(1,q))
                    +F(4*pow(x[i],-1,M)*(pow(m[i],-1,M)-pow(q,-1,M)),M)
                    -F(4*pow(M*n[i],-1,q),q))
        assert (original-gamma_i(q,i)-F(4*pow(M*q,-1,n[i]),n[i])).denominator==1
    gamma0 = gamma(Q)
    # The only r dependence is a sum of two signed reciprocals.
    for i in range(2):
        qmin = shifted(T)[i]
        qmax = shifted(2*T)[i]
        bound_i = abs(F(4,M)*(F(1,x[i])-F(1,n[i]))*(F(1,qmin)-F(1,qmax)))
        assert L*bound_i*K<F(1,1024)

    physq,physical = rows(0)
    aa = angles[0]
    while any(gcd(a,b)**20>=X for (a,*_),b in zip(physical,(aa,C-aa))):
        aa += M
    ell = aa,C-aa
    # Same angles on a literal interval in the original h residue class.
    hk = h//L
    jmax = K//(10000*D)
    assert jmax>=1
    for kk in (hk-D*jmax,hk+D*jmax):
        hh = L*kk
        assert X<(2*kk)**5<32*X and hh%M==h%M
        assert all((-4*hh*el-1)%77**2==0 for el in ell)
        for Z in (z0-H,z1-H,z0,z1,F(z0)-F(1,3)):
            for (a,*_),el in zip(physical,ell):
                for Y in (Z,Z+H):
                    _,hi,gl = slopes(a,isqrt(qL-a*a),Y)
                    lo,_,gr = slopes(a,isqrt(qR-a*a),Y)
                    assert abs(el)-hh*(hi+gl)>guard and hh*(lo-gr)-abs(el)>guard

    Z = F(z0)-F(1,3)
    base = 9*physq-12+F(4,physq)
    precision = 1<<(2*X.bit_length())
    lo0,hi0 = enclose_sqrt(4*(Z-base)/physq,precision)
    lo1,hi1 = enclose_sqrt(4*(Z+H-base)/physq,precision)
    siglo,sighi = lo0+lo1,hi0+hi1
    assert 0<lo0<hi0<lo1<hi1 and K*(sighi-siglo)<F(1,1024)
    assert K*(hi1-lo0)<F(1,4)
    vref = sum((1-2*i)*4*(S//n[i])*pow(M*q,-1,n[i])
               for i,q in enumerate(Q))%S
    vshared = vref%(p*p)
    # Normalize to the original k=h'/L grid. Multiplication by L is
    # a unit on B; v=vshared+p^2 j then has j coefficient L/B.
    assert gcd(L,B)==1
    center = -(siglo+sighi)/2-L*gamma0-F(L*vshared,S)
    half_arc = F(1,64*K)
    lo_j = (B*(center-half_arc)).__ceil__()
    hi_j = (B*(center+half_arc)).__floor__()
    arc_count = hi_j-lo_j+1
    lo_time = ((F(5*T,4)-r0)/(step*p*p)).__ceil__()
    hi_time = ((F(7*T,4)-r0)/(step*p*p)).__floor__()
    time_count = hi_time-lo_time+1
    assert 1<arc_count<B and 1<time_count<B
    all_primes = [q for fs in factors for q,_ in fs]
    phi = B
    for q in all_primes:
        phi = phi//q*(q-1)
    divisor_sum_bound = prod(F(isqrt(q),isqrt(q)-1) for q in all_primes)
    assert divisor_sum_bound<2 and len(all_primes)==len(set(all_primes))
    bits = B.bit_length()+1
    err = (1<<len(all_primes))*ceil_sqrt(B)*(2*bits*bits+4*bits)
    main = F(time_count*arc_count*phi,B*B)
    assert main>2*err
    # An interval of four successive candidates is enough to avoid all
    # three private prime factors. The same increments work for any v.
    mods = private
    far = []
    for mod in mods:
        lam = pow(S//mod,-1,mod)
        prior = M*lam*vref%mod
        ideal = prior+mod//4
        admissible = next(u for u in range(ideal,ideal+4) if gcd(u,mod)==1)
        far.append(admissible*pow(M*lam,-1,mod)%mod)
    for i,j in ((1,0),(0,1),(1,1)):
        vv = merge(((far[0] if i else vref,mods[0]),
                    (far[1] if j else vref,mods[1]),(vshared,p*p)))
        move = F(M*(vv-vref),S)%1
        assert F(1,5)<move<F(4,5)
        assert gcd(vv,B)==1 and vv%(p*p)==vshared
    for edge in (-F(1,root(X,40)),F(1,root(X,40))):
        sep = 2*step*abs(edge)
        assert F(1,4)>sep>1000*A/T
    assert T/(16*A)>100
    print(phase,(e,f),"fixed-angle original h interval and literal endpoint,"
          " exact inverse rectangle lower certificate, two private far moves")


native.verify = verify
native.main()
