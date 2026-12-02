"""Exact determinant transform and native crossed-harmonic phase controls."""
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
transport = here/"check_transport.py"
source = transport.read_text()
anchor = '\nres = here/"check_resonant_cell.py"'
assert source.count(anchor)==1
native = {"__file__":str(transport)}
exec(compile(source.split(anchor)[0],str(transport),"exec"),native)
previous = native["check_transport"]
close_aliases = native["close_aliases"]
nonzero_shared = native["ns"]["nonzero_shared"]


def divide(poly,divisor):
    """Exact long division by a monic integral polynomial."""
    work = poly[:]
    quotient = [0]*max(0,len(work)-len(divisor)+1)
    for j in range(len(quotient)-1,-1,-1):
        c = work[j+len(divisor)-1]
        quotient[j] = c
        for i,v in enumerate(divisor,j):
            work[i] -= c*v
    return quotient,work[:len(divisor)-1]


def small_exact_transform():
    q,s,b0,beta,c = 35,9,4,13,11
    alpha = pow(s,-1,q)
    poly = [-1]+[0]*(q-1)+[1]
    for f in ([-1,1],[1]*5,[1]*7):
        poly,rem = divide(poly,f)
        assert not any(rem)
    units = [x for x in range(q) if gcd(x,q)==1]
    for m in range(q):
        coeffs = [0]*q
        for u in range(q):
            for x in units:
                phase = (u+alpha*b0)*(x-beta)+c*pow(x,-1,q)-m*u
                coeffs[phase%q] += 1
        if gcd(beta+m,q)==1:
            phase = alpha*b0*m+c*pow(beta+m,-1,q)
            coeffs[phase%q] -= q
        _,rem = divide(coeffs,poly)
        assert not any(rem)
    print("compound determinant Fourier support and signed phases passed")


def nearest_in_class(x,residue,modulus):
    return residue+modulus*round((x-residue)/modulus)


def check_correlation(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,
                      gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,
                      time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,
                      x,ell,m,crt,merge,r0):
    previous(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,
             gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,
             time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,
             x,ell,m,crt,merge)
    hL,hR = L*(hk-D*jmax),L*(hk+D*(jmax+1))
    assert hR-hL==M*(2*jmax+1)
    aliases,privates,ks = close_aliases(P,M,p,Q,V,step,hL,hR,x,crt)
    q1,q2 = (a*b for a,b in privates)
    s = p*p
    SD1,SD2 = s*q1,s*q2
    big = q1*q2
    assert gcd(q1,q2)==1 and gcd(SD1,SD2)==s
    alpha = pow(s,-1,big)
    shifts,coefficients = [],[]
    for pair,priv,period in zip(aliases,privates,(SD1,SD2)):
        b = tuple(Q[i]*pow(step*V[i],-1,priv[i])%priv[i] for i in (0,1))
        coeff = tuple((1-2*i)*4*(period//pair[i])*pow(M*step*V[i],-1,priv[i])%priv[i]
                      for i in (0,1))
        shifts.append(merge(zip(b,priv)))
        coefficients.append(merge(zip(coeff,priv)))
    beta = crt(shifts[0],q1,shifts[1],q2)
    c = crt(q2*alpha*hL*coefficients[0],q1,-q1*alpha*hR*coefficients[1],q2)
    assert gcd(c*beta,big)==1

    def at_time(z):
        return tuple(q+step*v*z for q,v in zip(Q,V))

    def full_F(j,z):
        period = (SD1,SD2)[j]
        return sum((1-2*i)*4*(period//ni)*pow(M*q,-1,ni)
                   for i,(ni,q) in enumerate(zip(aliases[j],at_time(z))))%period

    for jj,(alias,period,hh) in enumerate(zip(aliases,(SD1,SD2),(hL,hR))):
        assert all(gcd(ni,Q[i])==1 for i,ni in enumerate(alias))
    tau = next(t for t in range(s) if nonzero_shared(t,hL,SD1,p,aliases[0],Q,V,step,M))
    taub = next(t for t in range(s) if nonzero_shared(t,hR,SD2,p,aliases[1],Q,V,step,M))
    B0 = (q2*tau-q1*taub)%s
    assert (s*alpha-1)%big==0
    S1ratio,S2ratio = pow(q1,-1,s),pow(q2,-1,s)
    allowed_times = []
    for z in range(2048):
        if T<=r0+step*z<2*T and all(
            gcd(ni,qi)==1 for pair in aliases for ni,qi in zip(pair,at_time(z))
        ):
            allowed_times.append(z)
            if len(allowed_times)==2:
                break
    assert allowed_times[0]==0 and len(allowed_times)==2
    assert all(gcd(beta+z,big)==1 for z in allowed_times)
    veto = (allowed_times[0]+beta)%privates[0][0]
    assert veto and gcd(beta+allowed_times[0]-veto,big)>1

    W = T//isqrt(isqrt(X))
    scales = tuple(step*F(-kk[0]*W,2*V[0]*T*T) for kk in ks)
    for edge in (-F(1,root(X,40)),F(1,root(X,40))):
        carrier = step*(F(53,77)-edge)
        t = nearest_in_class(SD1*(carrier-F(3,2)*scales[0]),tau,s)
        tp = nearest_in_class(F(SD2*t,SD1),taub,s)
        assert F(7,5)<(carrier-F(t,SD1))/scales[0]<F(8,5)
        assert F(7,5)<(carrier-F(tp,SD2))/scales[1]<F(8,5)
        B = q2*t-q1*tp
        assert B%s==B0 and 0<abs(B)*T<F(s*big,100)
        assert F(t,SD1)-F(tp,SD2)==F(B,s*big)
        u = (B-B0)//s
        assert (alpha*B-(u+alpha*B0))%big==0
        assert (t-B*pow(q2,-1,q1))%q1==(tp+B*pow(q1,-1,q2))%q2==0

        for z,w in ((allowed_times[0],allowed_times[1]),
                    (allowed_times[1],allowed_times[0])):
            fa,fb = full_F(0,z),full_F(1,w)
            assert fa%q1==coefficients[0]*pow(z+shifts[0],-1,q1)%q1
            assert fb%q2==coefficients[1]*pow(w+shifts[1],-1,q2)%q2
            uroot = crt((z+shifts[0])%q1,q1,(w+shifts[1])%q2,q2)
            assert gcd(uroot,big)==1
            private = F(pow(s,-1,q1)*(t*z+hL*fa),q1)-F(pow(s,-1,q2)*(tp*w+hR*fb),q2)
            merged = F((u+alpha*B0)*(uroot-beta)+c*pow(uroot,-1,big),big)
            assert (private-merged).denominator==1

        for z in allowed_times:
            # At the actual hard-time dual mode m=z, the signed private
            # phase reappears and the full shared Fourier phase is exact.
            fa,fb = full_F(0,z),full_F(1,z)
            dual_private = F(c*pow(beta+z,-1,big),big)
            raw_private = F(pow(s,-1,q1)*hL*fa,q1)-F(pow(s,-1,q2)*hR*fb,q2)
            assert (dual_private-raw_private).denominator==1
            shared_twist = -F((S1ratio*tau-S2ratio*taub)*z,s)
            assert (F(alpha*B0*z,big)-F(B0*z,s*big)-shared_twist).denominator==1
            shared_original = F(S1ratio*hL*fa-S2ratio*hR*fb,s)
            assert (dual_private+shared_original-F(hL*fa,SD1)+F(hR*fb,SD2)).denominator==1
    print(phase,(e,f),"native crossed Kloosterman signs, actual full shared factors,"
          " determinant dual unit and veto checked in both neighborhoods")


small_exact_transform()
res = here/"check_resonant_cell.py"
body = res.read_text()
marker = '    print(phase,(e,f),"fixed-angle original h interval and literal endpoint,"'
assert body.count(marker)==1
call = ("    check_correlation(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,\n"
        "                      gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,\n"
        "                      time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,\n"
        "                      x,ell,m,crt,merge,r0)\n")
exec(compile(body.replace(marker,call+marker),str(res),"exec"),
     {"__file__":str(res),"check_correlation":check_correlation})
