"""Exact order-zero anti-phase, harmonic and shared-lattice controls."""
from collections import Counter
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
boundary = here/"check_boundary.py"
source = boundary.read_text()
anchor = 'seed = here/"check_resonant_cell.py"'
assert source.count(anchor)==1
helpers = {"__file__":str(boundary)}
exec(compile(source.split(anchor)[0],str(boundary),"exec"),helpers)
far_edge_bracket = helpers["far_edge_bracket"]
check_boundary = helpers["check_boundary"]


def nonzero_shared(t,H,S,p,n,Q,V,d,M):
    """Full p^2 Fourier factor, using its exact stationary residue lift."""
    pp = p*p
    t0 = t*pow(S//pp,-1,pp)%pp
    a = 4*H*pow(M*(n[0]//pp),-1,pp)%pp
    b = -4*H*pow(M*(n[1]//p),-1,p)%p
    exponents = Counter()
    for u in range(p):
        qp = Q[0]+d*V[0]*u
        qm = Q[1]+d*V[1]*u
        if qp%p and qm%p and (t0-a*d*V[0]*pow(qp,-2,p))%p==0:
            exponents[(t0*u+a*pow(qp,-1,pp)+p*b*pow(qm,-1,p))%pp] += p
    # Phi_(p^2)=1+X^p+...+X^((p-1)p). Vanishing is equality
    # of the counts in every p-spaced progression.
    return any(exponents[j]!=exponents[j+i*p] for j in range(p) for i in range(1,p))


def check_order_zero(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,
                     gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,
                     time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace):
    check_boundary(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,step,
                   gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref)
    B = private[0]*private[1]
    Bh = 2*jmax+1
    k0 = hk-D*jmax
    klast = hk+D*jmax
    kR = klast+D
    assert kR-k0==D*Bh
    delta_lo,delta_hi = far_edge_bracket(X)
    m = (2*delta_lo*Bh).__floor__()
    alpha = F(2*m+1,2*Bh)
    half = F(1,64*Bh)
    assert F(3,2)*delta_hi<alpha-2*half<alpha+2*half<F(5,2)*delta_lo
    assert abs(Bh*alpha-(m+F(1,2)))==0
    assert 2*Bh*half<F(1,8)  # actual forward-right phase is in the negative cone
    radial_mid = (siglo+sighi)/2
    vshared = vref%(p*p)
    center = alpha-D*radial_mid-M*gamma0-F(M*vshared,S)
    lo = (B*(center-half)).__ceil__()
    hi = (B*(center+half)).__floor__()
    arc_count = hi-lo+1
    sig_error = D*(sighi-siglo)
    qmin,qmax = shifted(T),shifted(2*T)
    gamma_error = M*sum(abs(gamma_i(qmax[i],i)-gamma_i(qmin[i],i)) for i in (0,1))
    assert sig_error+gamma_error<half
    assert 1<arc_count<B and gcd(M,B)==1
    assert F(time_count*arc_count*phi,B*B)>2*err

    # CRT increments are independent of the witnessing inverse row.
    # Check the constructive residue rule and its phase on a native row.
    changed = []
    for modulus in private:
        coeff = M*pow(S//modulus,-1,modulus)%modulus
        ideal = coeff*vref%modulus+modulus//4
        good = next(j for j in range(ideal,ideal+4) if gcd(j,modulus)==1)
        moved = good*pow(coeff,-1,modulus)%modulus
        increment = F(coeff*(moved-vref),modulus)%1
        assert abs(increment-F(1,4))<=F(4,modulus)
        assert gcd(moved,modulus)==1
        changed.append(increment)
    for d in (changed[0],changed[1],sum(changed)):
        assert F(1,8)<alpha-2*half+d<alpha+2*half+d<F(7,8)

    Hleft,Hright = L*k0,L*kR
    assert Hright-Hleft==M*Bh<S//2
    for H in (Hleft,Hright):
        assert 0<H<min(private) and all(H%q for q in private)
    assert (Hleft-Hright)*pow(M,-1,S)%S==S-Bh
    assert (Hright-Hleft)*pow(M,-1,S)%S==Bh
    U = isqrt(isqrt(X))*T
    sqrtA_hi = isqrt((P+N-1)//N)+1
    assert sqrtA_hi*(F(1,S)/delta_lo+F(1,Bh)/delta_lo+F(K,U))<F(1,100)
    assert 1-2*delta_hi-F(2,S)>F(1,2)

    # On each genuine stationary carrier interval, check an exact
    # nonzero completed mode for each of the two endpoint harmonics.
    W = T//isqrt(isqrt(X))
    B0 = F(-k[0]*W,2*V[0])
    scale = step*B0/T**2
    for rscale,lower in ((F(4,3),True),(F(3,2),False)):
        qs = shifted(rscale*T)
        deriv = (F(W,2)*sum((-ki)*vi/(qi*qi) for ki,vi,qi in zip(k,V,qs))
                 *T*T/B0)
        assert (deriv>F(8,5)) if lower else (deriv<F(7,5))
    assert S*scale>10**8
    for edge in (-F(1,root(X,40)),F(1,root(X,40))):
        carrier = step*(F(53,77)-edge)
        assert 2*step*abs(edge)>100*scale
        near = round(S*(carrier-F(3,2)*scale))
        for H in (Hleft,Hright):
            witness = None
            for raw_t in range(near,near+32768):
                assert F(7,5)<(carrier-F(raw_t,S))/scale<F(8,5)
                t = raw_t%S
                if not nonzero_shared(t,H,S,p,n,Q,V,step,M):
                    continue
                ok = True
                for i,fs in enumerate(factors):
                    for prime,exponent in fs:
                        q = prime**exponent
                        # A prime-modulus Kloosterman sum is nonzero:
                        # a full p-term root-of-unity cancellation would
                        # require equal counts, whereas there are p-1 units.
                        if exponent==1:
                            assert prime in all_primes
                            continue
                        assert exponent%2==0
                        aa = t*pow((S//q)*step*V[i],-1,q)%q
                        bb = (1-2*i)*4*H*pow(M*(n[i]//q),-1,q)%q
                        if not aa%prime or not bb%prime:
                            ok = False
                            break
                        s = trace["lifted_root"]((aa*bb)%q,prime,exponent)
                        if s is None or not trace["closes_small_arc"](4*s,q):
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    witness = t
                    break
            assert witness is not None
    print(phase,(e,f),"order-zero anti-phase count, exact private rectangle,"
          " both endpoint harmonics on both native neighborhoods passed")


seed = here/"check_resonant_cell.py"
source = seed.read_text()
marker = '    print(phase,(e,f),"fixed-angle original h interval and literal endpoint,"'
assert source.count(marker)==1
call = ("    check_order_zero(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,\n"
        "                     gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,\n"
        "                     time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace)\n")
scope = {"__file__":str(seed),"check_order_zero":check_order_zero}
exec(compile(source.replace(marker,call+marker),str(seed),"exec"),scope)
