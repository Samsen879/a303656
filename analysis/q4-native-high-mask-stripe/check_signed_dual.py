"""Exact signed native dual kernel on the full shared completion lattice."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
seed = here/"check_endpoints.py"
source = seed.read_text()
suffix = "native.verify = verify\nnative.main()\n"
assert source.endswith(suffix)
pinned = {"__file__": str(seed)}
exec(compile(source[:-len(suffix)],str(seed),"exec"),pinned)
native = pinned["native"]
previous = pinned["verify"]
crt = pinned["crt"]
enclose_sqrt = pinned["enclose_sqrt"]

PRIMES = (6659452801,25305920641,31965373441,35961045121,45284279041)
assert all(all(p%d for d in range(3,isqrt(p)+1,2)) for p in PRIMES)


def merge(components):
    value,modulus = 0,1
    for x,n in components:
        value = crt(value,modulus,x,n)
        modulus *= n
    return value


def verify(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    e,f,jb = (3,2,1) if extended else (2,1,0)
    residue = {73:(3128,40857),181:(223,180673)}[phase][extended]
    m = mm[0]
    V = tuple(b-a for a,b in zip(m,mm[1]))
    delta = m[0]*V[1]-m[1]*V[0]
    C = 2*angles[0]%M
    T = root(X**4,5)
    N = root(X,2)
    P = root(X**3,16)*isqrt(T)
    W = T//root(X,4)
    target = 59*int(F(C*(m[1]+V[1]*T),59*m[1]))+2*59+jb
    r = ((target-F(1,2)-C)*m[1]/(C*V[1])).__ceil__()
    d59 = 59**(e+1)
    r += (residue-r)%d59
    def shifted(s):
        return tuple(a+b*s for a,b in zip(m,V))
    while gcd(*shifted(r))!=59**f:
        r += d59
    Q = shifted(r)
    d = d59*M
    assert all(gcd(q,M)==1 for q in Q)
    p = next(p for p in PRIMES if gcd(p,M*59*V[0]*V[1]*delta*Q[0]*Q[1])==1)
    shift = -pow(p,-1,M)%M
    while shift%p==0:
        shift += M
    shift *= p
    y0 = M*P+(crt(1,M,p*p,p**3)-M*P)%(M*p**3)
    while gcd(y0,shift//p*Q[0]*d*V[0])>1 or gcd(2*y0+shift,Q[1]*d*V[1])>1:
        y0 += M*p**3
    n = y0,2*y0+shift
    assert gcd(*n)==p and n[0]%p**2==0 and n[0]%p**3 and n[1]%p==0 and n[1]%p**2
    private = n[0]//p**2,n[1]//p
    S = p*p*private[0]*private[1]
    assert S==n[0]*n[1]//p and S>T*root(X,4)
    x = tuple(a//3+(1-a//3)%M for a in m)
    k = tuple((a-y)//M for a,y in zip(x,n))
    assert tuple(a-M*t for a,t in zip(x,k))==n
    assert N<P and abs(F(k[1],k[0])-2)<F(1,100)

    D = tuple(d*v for v in V)
    def q_at(z):
        return tuple(q+a*z for q,a in zip(Q,D))

    def value(z):
        return sum((1-2*i)*4*(S//n[i])*pow(M*q,-1,n[i])
                   for i,q in enumerate(q_at(z)))%S

    def private_inverse(v,i):
        mod = private[i]
        if gcd(v,mod)!=1:
            return None
        a = (1-2*i)*4*(S//n[i])*pow(M,-1,mod)
        return (a*pow(v,-1,mod)-Q[i])*pow(D[i],-1,mod)%mod

    a = 4*(S//n[0])*pow(M,-1,p*p)
    b = -4*(S//n[1]//p)*pow(M,-1,p)
    def at_shared(z):
        qp,qm = q_at(z)
        return (a*pow(qp,-1,p*p)+p*b*pow(qm,-1,p))%(p*p)

    def shared_inverse(v):
        if v%p==0:
            return None
        z = (a*pow(v,-1,p)-Q[0])*pow(D[0],-1,p)%p
        qp,qm = q_at(z)
        if qm%p==0:
            return None
        deriv = -a*D[0]*pow(qp,-2,p)%p
        delta_phase = v-at_shared(z)
        assert delta_phase%p==0
        z += p*((delta_phase//p)*pow(deriv,-1,p)%p)
        assert at_shared(z)==v%(p*p)
        return z

    def inverse(v):
        zs = [private_inverse(v,i) for i in range(2)]+[shared_inverse(v)]
        if None in zs:
            return None
        return merge(zip(zs,private+(p*p,)))

    z0_time = 0
    z1_time = p*p
    while (gcd(z1_time,private[0]*private[1])>1
           or any(gcd(q,y)>1 for q,y in zip(q_at(z1_time),n))):
        z1_time += p*p
    for zz in (z0_time,z1_time):
        rr = r+d*zz
        q = q_at(zz)
        assert T<=rr<2*T and round(F(C*q[1],m[1]))==target
        assert all(qi%59**s==0 and qi%59**(s+1) and gcd(qi,M)==1
                   for qi,s in zip(q,(e,f)))
        assert all(gcd(qi,ni)==1 for qi,ni in zip(q,n))
    v0,v1 = value(z0_time),value(z1_time)
    assert v0!=v1 and v0%(p*p)==v1%(p*p)
    assert inverse(v0)==z0_time and inverse(v1)==z1_time and inverse(0) is None
    zbad = -Q[1]*pow(D[1],-1,p)%p
    q_bad = q_at(zbad)
    assert q_bad[1]%p==0 and q_bad[0]%p!=0
    vbad = a*pow(q_bad[0],-1,p)%p
    veto = merge(((v0,private[0]),(v0,private[1]),(vbad,p*p)))
    assert gcd(veto,private[0]*private[1])==1 and inverse(veto) is None

    mixed = {}
    for i in (0,1):
        for j in (0,1):
            vi = merge((((v0,v1)[i],private[0]),((v0,v1)[j],private[1]),(v0,p*p)))
            mixed[i,j] = inverse(vi)
            assert mixed[i,j] is not None and value(mixed[i,j])==vi
    assert mixed[0,0]==0 and mixed[1,1]==z1_time
    # Actual stationary t intervals for the largest positive reciprocal corner.
    B0 = F(-k[0]*W,2*V[0])
    scale = d*B0/T**2
    assert F(P,N)>100 and S*scale>10**8
    for edge in (-F(1,root(X,40)),F(1,root(X,40))):
        carrier = d*(F(53,77)-edge)
        assert 2*d*abs(edge)>100*scale
        t = round(S*(carrier-F(3,2)*scale))
        while gcd(t,private[0]*private[1])!=1:
            t += 1
        for tt in (t,t+1):
            assert F(7,5)<(carrier-F(tt,S))/scale<F(8,5)
        assert (t*z0_time+(t+1)*z1_time)%S != (t*z1_time+(t+1)*z0_time)%S
        exp = {ij:t*zz%S for ij,zz in mixed.items()}
        # Exact CRT factorization of both private finite differences.
        assert (exp[0,0]+exp[1,1]-exp[0,1]-exp[1,0])%S==0
        assert exp[0,0]!=exp[0,1] and exp[0,0]!=exp[1,0]
        assert exp[1,1]!=exp[0,1] and exp[1,1]!=exp[1,0]
        assert Counter((exp[0,0],exp[1,1]))!=Counter((exp[0,1],exp[1,0]))

    # Two actual original h values carry distinct literal vertical phases.
    ell = angles[0]
    q_phys, physical = rows(0)
    while any(gcd(a,b)**20>=X for (a,*_),b in zip(physical,(ell,C-ell))):
        ell += M
    pair = ell,C-ell
    L = 864*65
    base = 9*q_phys-12+F(4,q_phys)
    prec = 1<<(2*X.bit_length())
    for hh in (h,h+M):
        assert 0<hh and hh%L==0 and X<(2*(hh//L))**5<32*X
        assert all((-4*hh*ell_i-1)%77**2==0 for ell_i in pair)
        for Z in (z0-H,z1-H,z0,z1,F(z0)-F(1,3)):
            for (aa,*_),ell_i in zip(physical,pair):
                for Y in (Z,Z+H):
                    _,hi,gl = slopes(aa,isqrt(qL-aa*aa),Y)
                    low,_,gr = slopes(aa,isqrt(qR-aa*aa),Y)
                    assert abs(ell_i)-hh*(hi+gl)>guard
                    assert hh*(low-gr)-abs(ell_i)>guard
            a_lo,a_hi = enclose_sqrt(4*(Z-base)/q_phys,prec)
            b_lo,b_hi = enclose_sqrt(4*(Z+H-base)/q_phys,prec)
            assert 0<a_lo<a_hi<b_lo<b_hi
            assert 0<F(hh,L)*(b_hi-a_lo)<1
    print(phase,(e,f),"exact shared dual inversion, off-zero mixed columns,"
          " both stationary carrier minors and two literal endpoint frequencies")


native.verify = verify
native.main()
