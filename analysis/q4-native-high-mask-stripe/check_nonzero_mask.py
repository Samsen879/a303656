"""Exact nonzero-mask CRT phases, hard polygon geometry and exponents."""
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
seed = here/"check_trace_correlation.py"
source = seed.read_text()
anchor = '\nsmall_exact_transform()\nres = here/"check_resonant_cell.py"'
assert source.count(anchor)==1
ns = {"__file__":str(seed)}
exec(compile(source.split(anchor)[0],str(seed),"exec"),ns)
previous = ns["check_correlation"]
close_aliases = ns["close_aliases"]
nonzero_shared = ns["nonzero_shared"]
nearest_in_class = ns["nearest_in_class"]
ns["small_exact_transform"]()


def overlap(I,Ip,d):
    return max(0,min(I[1],Ip[1]+d)-max(I[0],Ip[0]+d))


def polygon(I,Ip,near):
    d = sorted({-near,near} |
               {a-b for a in I for b in Ip if -near<a-b<near})
    ends,slopes = {},{}
    area = F(0)
    for a,b in zip(d,d[1:]):
        la,lb = overlap(I,Ip,a),overlap(I,Ip,b)
        slope = (lb-la)/(b-a)
        assert abs(slope)<=1
        for w in (F(1,4),F(1,2),F(3,4)):
            assert overlap(I,Ip,a+w*(b-a))==la+slope*w*(b-a)
        # First-order endpoint terms, and the second-order slope
        # differences after exact integration of each affine segment.
        ends[a] = ends.get(a,0)+la
        ends[b] = ends.get(b,0)-lb
        slopes[a] = slopes.get(a,0)+slope
        slopes[b] = slopes.get(b,0)-slope
        area += (la+lb)*(b-a)/2
    assert all(ends[i]==0 for i in d[1:-1]) and sum(slopes.values())==0
    assert ends[-near]==overlap(I,Ip,-near)
    assert ends[near]==-overlap(I,Ip,near)
    assert area>0
    return area


def check_nonzero_mask(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,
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
    s = p*p
    S1,S2 = s*q1,s*q2
    total = q1*q2
    assert gcd(q1,q2)==1 and gcd(s,total)==1
    alpha = pow(s,-1,total)
    b = []
    coeffs = []
    for pair,mods,period in zip(aliases,privates,(S1,S2)):
        b.append(merge((Q[i]*pow(step*V[i],-1,mods[i]),mods[i]) for i in (0,1)))
        coeffs.append(merge(((1-2*i)*4*(period//pair[i])*pow(M*step*V[i],-1,mods[i]),
                             mods[i]) for i in (0,1)))
    beta = crt(b[0],q1,b[1],q2)
    c = crt(q2*alpha*hL*coeffs[0],q1,-q1*alpha*hR*coeffs[1],q2)
    assert gcd(beta*c,total)==1
    tau = next(t for t in range(s) if nonzero_shared(t,hL,S1,p,aliases[0],Q,V,step,M))
    taub = next(t for t in range(s)
                if (q2*tau-q1*t)%s and nonzero_shared(t,hR,S2,p,aliases[1],Q,V,step,M))
    B0 = (q2*tau-q1*taub)%s
    assert B0

    def physical(z):
        return tuple(q+step*v*z for q,v in zip(Q,V))

    def allowed(z):
        return all(gcd(ni,qi)==1 for nn in aliases for ni,qi in zip(nn,physical(z)))

    def actual(j,z):
        period = (S1,S2)[j]
        return sum((1-2*i)*4*(period//ni)*pow(M*qi,-1,ni)
                   for i,(ni,qi) in enumerate(zip(aliases[j],physical(z))))%period

    z = 0
    assert T<=r0+step*z<=2*T and allowed(z)
    # Nonzero frequencies with shifted-time gates, in each scale regime.
    high = T*root(X,10)
    assert high**20<X**19 and high>2*T
    harmonics = [next(l for l in range(start,start+4096) if gcd(l,s)==1 and allowed(z-l))
                 for start in (1,T//2,high)]
    harmonics += [-next(l for l in range(start,start+4096) if gcd(l,s)==1 and allowed(z+l))
                  for start in (1,T//2,high)]
    assert all(l and abs(l)**20<X**19 and gcd(beta+z-l,total)==1 for l in harmonics)
    veto = (beta+z)%privates[0][0]
    assert veto and gcd(beta+z-veto,total)>1

    W = T//isqrt(isqrt(X))
    scales = [step*F(-kk[0]*W,2*V[0]*T*T) for kk in ks]
    radius = 100*(sum(scales)+F(step,T))
    near = F(1,100*T)
    shared_coeff = (pow(q1,-1,s)*tau-pow(q2,-1,s)*taub)%s
    for edge in (-F(1,root(X,40)),F(1,root(X,40))):
        carrier = step*(F(53,77)-edge)
        t = nearest_in_class(S1*(carrier-F(3,2)*scales[0]),tau,s)
        tp = nearest_in_class(F(S2*t,S1),taub,s)
        assert F(7,5)<(carrier-F(t,S1))/scales[0]<F(8,5)
        assert F(7,5)<(carrier-F(tp,S2))/scales[1]<F(8,5)
        B = q2*t-q1*tp
        assert B%s==B0 and 0<abs(F(B,s*total))<near
        u = (B-B0)//s
        for l in harmonics:
            assert (F(-l*u,total)-F(-l*B,s*total)-F(l*B0,s*total)).denominator==1
            assert (F(-alpha*B0*l,total)+F(B0*l,s*total)
                    -F(shared_coeff*l,s)).denominator==1
            assert (shared_coeff*l)%s!=0
            dt = z-l
            assert (F(alpha*B0*dt,total)-F(dt*B0,s*total)
                    +F(shared_coeff*dt,s)).denominator==1
            # Check the shared and private phases at the same shifted
            # arithmetic time, keeping the physical weight at z=0.
            fa,fb = actual(0,dt),actual(1,dt)
            signed_full = F(hL*fa,S1)-F(hR*fb,S2)
            private_phase = F(c*pow(beta+dt,-1,total),total)
            shared_phase = F(pow(q1,-1,s)*hL*fa-pow(q2,-1,s)*hR*fb,s)
            assert (signed_full-private_phase-shared_phase).denominator==1

        intervals = []
        for period in (S1,S2):
            a = (period*(carrier-radius)).__ceil__()
            b1 = (period*(carrier+radius)).__floor__()+1
            intervals.append((F(a,period),F(b1,period)))
        I,Ip = intervals
        assert I[0]<=F(t,S1)<I[1] and Ip[0]<=F(tp,S2)<Ip[1]
        area = S1*S2*polygon(I,Ip,near)
        lengths = S1*(I[1]-I[0])+S2*(Ip[1]-Ip[0])
        assert area>lengths
        assert length_ratio(area,lengths,T,S1,S2)<1000

    tex,pex,bex = F(4,5),F(47,80),F(19,20)
    save = (tex-pex)/4
    assert save==F(17,320) and 2*bex-tex-2*pex==-F(3,40)<-save
    assert tex-2*pex-save==-F(137,320)
    print(phase,(e,f),"low and high nonzero mask harmonics, exact z-ell shared"
          " phases and both hard overlap polygons passed")


def length_ratio(area,lengths,T,S1,S2):
    return lengths*min(S1,S2)/(T*area)


res = here/"check_resonant_cell.py"
body = res.read_text()
marker = '    print(phase,(e,f),"fixed-angle original h interval and literal endpoint,"'
assert body.count(marker)==1
call = ("    check_nonzero_mask(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,\n"
        "                       gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,\n"
        "                       time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,\n"
        "                       x,ell,m,crt,merge,r0)\n")
exec(compile(body.replace(marker,call+marker),str(res),"exec"),
     {"__file__":str(res),"check_nonzero_mask":check_nonzero_mask})
