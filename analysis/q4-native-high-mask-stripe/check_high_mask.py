"""Exact high-frequency CRT packet and signed splitting on native masks."""
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
seed = here/"check_nonzero_mask.py"
source = seed.read_text()
anchor = '\nres = here/"check_resonant_cell.py"'
assert source.count(anchor)==1
ns = {"__file__":str(seed)}
exec(compile(source.split(anchor)[0],str(seed),"exec"),ns)
previous = ns["check_nonzero_mask"]
close_aliases = ns["close_aliases"]
nonzero_shared = ns["nonzero_shared"]
nearest_in_class = ns["nearest_in_class"]


def centered(x,q):
    return (x+q//2)%q-q//2


def check_high_mask(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,
                    gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,
                    time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,
                    x,ell,m,crt,merge,r0):
    previous(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,
             gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,
             time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,
             x,ell,m,crt,merge,r0)
    hL,hR = L*(hk-D*jmax),L*(hk+D*(jmax+1))
    aliases,privates,ks = close_aliases(P,M,p,Q,V,step,hL,hR,x,crt)
    q1,q2 = (a*b for a,b in privates)
    total,s = q1*q2,p*p
    S1,S2 = s*q1,s*q2
    assert gcd(q1,q2)==gcd(s,total)==1
    alpha = pow(s,-1,total)
    iq2,iq1 = pow(q2,-1,q1),pow(q1,-1,q2)
    E = q2*iq2
    assert E%q1==1 and E%q2==0
    shifts,coeffs = [],[]
    for pair,mods,period in zip(aliases,privates,(S1,S2)):
        shifts.append(merge((Q[i]*pow(step*V[i],-1,mods[i]),mods[i])
                            for i in (0,1)))
        coeffs.append(merge(((1-2*i)*4*(period//pair[i])*pow(M*step*V[i],-1,mods[i]),
                             mods[i]) for i in (0,1)))
    beta = crt(shifts[0],q1,shifts[1],q2)
    c = crt(q2*alpha*hL*coeffs[0],q1,-q1*alpha*hR*coeffs[1],q2)
    assert gcd(c*beta,total)==1
    tau = next(t for t in range(s) if nonzero_shared(t,hL,S1,p,aliases[0],Q,V,step,M))
    taub = next(t for t in range(s)
                if (q2*tau-q1*t)%s and nonzero_shared(t,hR,S2,p,aliases[1],Q,V,step,M))
    B0 = (q2*tau-q1*taub)%s
    d0 = (q2*tau-q1*taub-B0)//s

    W = T//isqrt(isqrt(X))
    scales = [step*F(-kk[0]*W,2*V[0]*T*T) for kk in ks]
    radius = 100*(sum(scales)+F(step,T))
    RR = T//16
    JJ = min((F(T,100)/A).__floor__(),(1/(100*radius)).__floor__())
    narrow = root(X**2,5)
    assert 1<narrow<JJ//2 and RR+JJ<min(q1,q2)
    assert (q2-RR)**20>X**23
    def physical_at(time):
        return tuple(q+step*v*time for q,v in zip(Q,V))

    def shared_good(time):
        return all(gcd(q,s)==1 for q in physical_at(time))

    def native_exponent(side,time):
        period = (S1,S2)[side]
        return sum((1-2*i)*4*(period//ni)*pow(M*qi,-1,ni)
                   for i,(ni,qi) in enumerate(zip(aliases[side],physical_at(time))))

    z = 0
    assert T<=r0+step*z<=2*T
    r = next(i for i in range(RR//2,RR//2+4096)
             if gcd(shifts[1]+z-i,q2)==1 and shared_good(z-i))
    jtests = [next(j for j in range(start,start+4096)
                   if j%s and gcd(shifts[0]+z-r-j,q1)==1 and shared_good(z-r-j))
              for start in (1,narrow//2,JJ//2)]
    assert r<=RR and jtests[0]<=narrow and jtests[1]<=narrow<jtests[2]<=JJ
    shared_veto_j = next(j for j in range(1,4096)
                         if gcd(shifts[0]+z-r-j,q1)==1 and not shared_good(z-r-j))
    shared_veto = (r+shared_veto_j*E)%total
    assert shared_veto_j<=JJ and gcd(beta+z-shared_veto,total)==1
    assert abs(centered(shared_veto,total))>=q2-RR
    veto = crt((shifts[0]+z)%q1,q1,r,q2)
    if veto%q1==r:
        vr = r+1
        veto = crt((shifts[0]+z)%q1,q1,vr,q2)
        assert veto%q1!=vr
    assert abs(centered(veto,total))**20>X**23 and gcd(beta+z-veto,total)>1

    for edge in (-F(1,root(X,40)),F(1,root(X,40))):
        carrier = step*(F(53,77)-edge)
        t0 = nearest_in_class(S1*(carrier-F(3,2)*scales[0]),tau,s)
        tp0 = nearest_in_class(F(S2*t0,S1),taub,s)
        # A second actual pair in the same shared classes and within the
        # exact near stripe, distinct from the reference pair.
        h = (S1*scales[0]/(100*s)).__floor__()
        assert h>0
        t1 = t0+s*h
        tp1 = nearest_in_class(F(S2*t1,S1),taub,s)
        lifted = []
        for t,tp in ((t0,tp0),(t1,tp1)):
            assert F(7,5)<(carrier-F(t,S1))/scales[0]<F(8,5)
            assert F(7,5)<(carrier-F(tp,S2))/scales[1]<F(8,5)
            B = q2*t-q1*tp
            assert B%s==B0 and 0<abs(F(B,s*total))<F(1,100*T)
            u = (B-B0)//s
            mm = (t-tau)//s
            mm1 = (tp-taub)//s
            assert u==d0+q2*mm-q1*mm1
            lifted.append((t,tp,B,u,mm))
        _,_,_,ustar,mstar = lifted[0]

        for j in jtests:
            le = (r+j*E)%total
            assert le%q1==r+j and le%q2==r
            assert abs(centered(le,total))>=q2-RR
            assert gcd(beta+z-le,total)==1
            time_left,time_right = z-r-j,z-r
            assert time_left%s!=time_right%s
            fa,fb = native_exponent(0,time_left),native_exponent(1,time_right)
            private_phase = F(c*pow(beta+z-le,-1,total),total)
            shared_phase = F(pow(q1,-1,s)*hL*fa-pow(q2,-1,s)*hR*fb,s)
            assert (F(hL*fa,S1)-F(hR*fb,S2)-private_phase-shared_phase).denominator==1
            for t,tp,B,u,mm in lifted:
                common = -F(r*ustar,total)-F(j*(mstar+iq2*d0),q1)
                fluct = -F(r*(u-ustar),total)-F(j*(mm-mstar),q1)
                assert (F(-le*u,total)-common-fluct).denominator==1
                assert abs(fluct)<F(1,12)

                mu = u+alpha*B0
                signed_mask = F(-le*mu,total)
                physical_mask = -r*(F(t,S1)-F(tp,S2))-F(j*t,S1)
                common_phase = pow(q1,-1,s)*tau-pow(q2,-1,s)*taub
                shared_mask = F(r*common_phase+j*pow(q1,-1,s)*tau,s)
                assert (signed_mask-physical_mask-shared_mask).denominator==1
                shared_inversion = F(-pow(q1,-1,s)*tau*time_left
                                     +pow(q2,-1,s)*taub*time_right,s)
                assert (shared_inversion-shared_mask+F(common_phase*z,s)).denominator==1

                inv = pow(beta+z-le,-1,total)
                v = r+j
                x1 = pow(shifts[0]+z-v,-1,q1)
                x2 = pow(shifts[1]+z-r,-1,q2)
                signed_unsplit = F(c*inv-mu*le,total)
                signed_split = F(iq2*(c*x1-mu*v),q1)+F(iq1*(c*x2-mu*r),q2)
                assert (signed_unsplit-signed_split).denominator==1

    pexp,tex,aexp = F(47,80),F(4,5),F(7,80)
    assert tex-aexp==F(57,80)>F(2,5)
    assert 2*tex-2*pexp-aexp==F(27,80)
    assert -F(27,80)+F(3,320)==-F(21,64)
    assert tex+F(2,5)-2*pexp-F(17,320)==-F(9,320)
    print(phase,(e,f),"native high CRT modes, exact endpoint carrier phase,"
          " split-time full shared phase, both vetoes and signed splitting passed")


res = here/"check_resonant_cell.py"
body = res.read_text()
marker = '    print(phase,(e,f),"fixed-angle original h interval and literal endpoint,"'
assert body.count(marker)==1
call = ("    check_high_mask(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,\n"
        "                    gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,\n"
        "                    time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,\n"
        "                    x,ell,m,crt,merge,r0)\n")
exec(compile(body.replace(marker,call+marker),str(res),"exec"),
     {"__file__":str(res),"check_high_mask":check_high_mask})
