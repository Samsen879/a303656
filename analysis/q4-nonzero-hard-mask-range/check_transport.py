"""Exact native transport veto and cross-alias near-frequency controls."""
from fractions import Fraction as F
from math import gcd,isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
seed = here/"check_order_zero.py"
source = seed.read_text()
last = '\nseed = here/"check_resonant_cell.py"'
assert source.count(last)==1
ns = {"__file__":str(seed)}
exec(compile(source.split(last)[0],str(seed),"exec"),ns)
previous = ns["check_order_zero"]


def dist(x):
    return abs(x-round(x))


def close_aliases(P,M,p,Q,V,step,Hleft,Hright,x,crt):
    shift = -pow(p,-1,M)%M
    while shift%p==0:
        shift += M
    C = p*shift
    delta = M*p**3
    y = M*P+(crt(1,M,p*p,p**3)-M*P)%(M*p**3)
    while True:
        ns = (y,2*y+C),(y+delta,2*y+C+2*delta)
        ps = tuple((a//(p*p),b//p) for a,b in ns)
        good = all(
            gcd(qa,qb)==1
            and all(gcd(q,Hleft*Hright*M*v*step)==1 for q,v in zip((qa,qb),V))
            and all(gcd(ni,qi)==1 for ni,qi in zip(pair,Q))
            for pair,(qa,qb) in zip(ns,ps)
        )
        if good and gcd(ps[0][0]*ps[0][1],ps[1][0]*ps[1][1])==1:
            break
        y += M*p**3
    ks = tuple(tuple((xx-ni)//M for xx,ni in zip(x,pair)) for pair in ns)
    for pair,ks0 in zip(ns,ks):
        assert tuple(xx-M*ki for xx,ki in zip(x,ks0))==pair
        assert gcd(*pair)==p and pair[0]%p**3 and pair[1]%p**2
        assert abs(F(ks0[0],P)+1)<F(1,100) and abs(F(ks0[1],P)+2)<F(1,100)
    return ns,ps,ks


def check_transport(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,
                    gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,
                    time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,
                    x,ell,m,crt,merge):
    previous(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,
             gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,
             time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace)
    Hleft = L*(hk-D*jmax)
    Hright = L*(hk+D*(jmax+1))
    assert Hright-Hleft==M*(2*jmax+1)
    pairs,privates,ks = close_aliases(P,M,p,Q,V,step,Hleft,Hright,x,crt)
    q_products = tuple(a*b for a,b in privates)
    times = tuple(p*p*q for q in q_products)
    assert gcd(*times)==p*p and min(times)>T
    k0,k1 = ks
    changes = tuple(b-a for a,b in zip(k0,k1))
    assert changes==(-p**3,-2*p**3)
    R = root(X,40)
    edges = (-F(1,R),F(1,R))
    carriers = tuple(step*(F(53,77)-edge) for edge in edges)
    W = T//isqrt(isqrt(X))
    scales = tuple(step*F(-k_i[0]*W,2*V[0]*T*T) for k_i in ks)
    radius = 100*(sum(scales)+F(step,T))
    assert p*p*(Hleft+Hright)*radius<F(1,4*R)
    assert (Hright-Hleft)*step*53%77==0
    for i,ci in enumerate(carriers):
        assert dist(p*p*ci)>p*p*radius
        for cj in carriers:
            separation = dist(p*p*(Hleft*cj-Hright*ci))
            assert separation>=F(1,R)
            assert separation>p*p*(Hleft+Hright)*radius

    # Exact changes of both integer leg corner phases at the true affine
    # masks. The shared tag and hard difference carriers are untouched.
    slopes = tuple(F(a,b) for a,b in zip(ell,m))
    for time in (T,2*T):
        qrow = shifted(time)
        for q,ell_s,dk in zip(qrow,slopes,changes):
            center = ell_s*q
            ends = ((center-F(W,2)).__ceil__(),(center+F(W,2)).__floor__()+1)
            for end in ends:
                delta_phase = F(-dk*end,q)+dk*ell_s
                assert abs(delta_phase)<=F(abs(dk),q)*(F(W,2)+1)
                assert abs(delta_phase)<F(1,10000)
        cdelta = sum((1-2*i)*F(4*L,M*qrow[i])*(F(1,pairs[0][i])-F(1,pairs[1][i]))
                     for i in (0,1))
        assert abs(cdelta)*max(Hleft,Hright)<F(1,10000)

    full = times[0]
    qpriv = q_products[0]
    qparts = privates[0]
    ni = pairs[0]
    lam = pow(p*p,-1,qpriv)
    bvec = tuple(Q[i]*pow(step*V[i],-1,qparts[i])%qparts[i] for i in (0,1))
    b = merge(zip(bvec,qparts))
    Bvec = tuple((1-2*i)*4*(full//ni[i])*pow(M*step*V[i],-1,qparts[i])%qparts[i]
                 for i in (0,1))
    B = merge(zip(Bvec,qparts))
    dilation = Hright*pow(Hleft,-1,qpriv)%qpriv
    assert gcd(B*dilation,qpriv)==1
    def whole_F(z):
        return sum((1-2*i)*4*(full//ni[i])*pow(M*(Q[i]+step*V[i]*z),-1,ni[i])
                   for i in (0,1))%full

    for carrier in carriers:
        t = round(full*(carrier-F(3,2)*scales[0]))
        tnear = round(F(times[1]*t,full))
        assert F(7,5)<(carrier-F(t,full))/scales[0]<F(8,5)
        assert F(7,5)<(carrier-F(tnear,times[1]))/scales[1]<F(8,5)
        gap = abs(F(tnear,times[1])-F(t,full))
        assert 0<gap<=F(1,2*times[1]) and gap*T<F(1,100)
        assert times[1]//T>10**8
        lifted = crt(dilation*t%qpriv,qpriv,t%(p*p),p*p)
        assert (Hleft*lifted-Hright*t)%qpriv==0
        assert all(dist(F(lifted,full)-c)>radius for c in carriers)

        # zeta=a(w+b)-b on the private grid, with the shared time
        # residue kept as the original w. Check both phase components.
        checked = 0
        for w in range(2048):
            qw = tuple(q+step*v*w for q,v in zip(Q,V))
            if any(gcd(q,nn)>1 for q,nn in zip(qw,ni)):
                continue
            z = crt((dilation*(w+b)-b)%qpriv,qpriv,w%(p*p),p*p)
            fw,fz = whole_F(w),whole_F(z)
            assert fw%qpriv==B*pow(w+b,-1,qpriv)%qpriv
            assert (dilation*fz-fw)%qpriv==0
            raw_difference = t*z+Hright*fz-lifted*w-Hleft*fw
            assert (raw_difference-(lifted-t)*b)%qpriv==0
            assert raw_difference%(p*p)==((Hright-Hleft)*fw)%(p*p)
            crt_phase = F(lam*((lifted-t)*b),qpriv)+F(
                pow(qpriv,-1,p*p)*(Hright-Hleft)*fw,p*p)
            assert (F(raw_difference,full)-crt_phase).denominator==1
            checked += 1
            if checked==2:
                break
        assert checked==2
    print(phase,(e,f),"exact private dilation veto, retained full shared phase,"
          " close native aliases and near modes in both genuine windows passed")


res = here/"check_resonant_cell.py"
src = res.read_text()
marker = '    print(phase,(e,f),"fixed-angle original h interval and literal endpoint,"'
assert src.count(marker)==1
call = ("    check_transport(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,p,step,\n"
        "                    gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref,\n"
        "                    time_count,phi,err,all_primes,n,factors,Q,V,k,root,trace,\n"
        "                    x,ell,m,crt,merge)\n")
exec(compile(src.replace(marker,call+marker),str(res),"exec"),
     {"__file__":str(res),"check_transport":check_transport})
