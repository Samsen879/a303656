"""Exact native controls for simultaneous period shifts in the hard CRT stripe."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path

SEED = Path(__file__).resolve().parent.parent / "q4-high-mask-increment" / "check_high_mask.py"


def check_budget():
    P, T, A, m = F(47,80), F(4,5), F(7,80), F(3,8)
    n, B = 2*P-m, T-A
    assert n == T and B == F(57,80) and (T+m)/2 == P
    assert (2*m,m+n/2,n) == (F(3,4), F(31,40), F(4,5))
    assert 2*P-T-B/2 == F(3,160)
    assert 2*(P-m)+F(1,100) < P < 3*(P-m)


def finite_shift_average():
    m, mp, cap, band = 3,5,33,12
    I, J = range(6,42),range(2,23)
    shifts = [(h,k) for h in range(cap//m+1) for k in range(cap//mp+1)
              if abs(h*m-k*mp)<=band]
    domain = {(r+j,r) for r in I for j in J}

    def phase(v,r):
        periodic = F(v%m,m)-F(r%mp,mp)
        rest = F(v*v,37)+F(r*r+r,41)
        return (periodic+rest)%1

    original = Counter(phase(v,r) for v,r in domain)
    for h,k in shifts:
        shifted = {(v-h*m,r-k*mp) for v,r in domain}
        phases = Counter()
        for v,r in shifted:
            unshifted = (F(v%m,m)-F(r%mp,mp)
                         +F((v+h*m)**2,37)
                         +F((r+k*mp)**2+r+k*mp,41))
            phases[unshifted%1] += 1
        assert phases == original
    differences = Counter((h-u,k-v) for h,k in shifts for u,v in shifts)
    assert differences[0,0] == len(shifts)
    assert max(differences.values()) <= len(shifts)
    for h,k in differences:
        rv = {r for r in I if r+k*mp in I}
        jv = {j for j in J if j+h*m-k*mp in J}
        intersection = {(v,r) for v,r in domain if (v+h*m,r+k*mp) in domain}
        assert intersection == {(r+j,r) for r in rv for j in jv}


def is_prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def forced_aliases(X,root,P,M,p,Q,V,step,hL,hR,x,crt):
    c = -pow(p,-1,M)%M
    while c%p == 0:
        c += M
    C,delta = p*c,M*p**3
    avoid = M*p*step*hL*hR*prod(Q)*prod(V)*C*delta*(C+2*delta)*(C-2*delta)
    want, next_value = root(X**17,80), 20000
    forced = []
    for _ in range(2):
        value, primes = 1,[]
        while value < want:
            next_value += 1
            while not is_prime(next_value) or avoid%next_value == 0:
                next_value += 1
            primes.append(next_value)
            value *= next_value
        assert value == prod(primes) and len(primes)==len(set(primes))
        assert want <= value < 10**6*want
        forced.append((value,primes[0]))
    (a,pa),(b,pb) = forced
    assert gcd(a,b)==1
    stride = M*p**3*a*b
    residue = crt(crt(1,M,p*p,p**3),M*p**3,0,a)
    residue = crt(residue,M*p**3*a,-delta,b)
    first = M*P+(residue-M*P)%stride
    assert stride*1000 < P
    for k in range(256):
        y = first+k*stride
        assert M*P <= y < M*P+P//3
        ns = (y,2*y+C),(y+delta,2*y+C+2*delta)
        ps = tuple((u//p**2,v//p) for u,v in ns)
        assert y%a == (y+delta)%b == 0
        assert ps[0][0]%a == ps[1][0]%b == 0
        if gcd(ps[0][0]//a,a)>1 or gcd(ps[1][0]//b,b)>1:
            continue
        if gcd(prod(ps[0]),prod(ps[1]))>1 or any(gcd(*pair)!=p for pair in ns):
            continue
        if any(gcd(ni,qi)!=1 or gcd(mod,M*hL*hR*step*v)!=1
               for pair,mods in zip(ns,ps)
               for ni,qi,mod,v in zip(pair,Q,mods,V)):
            continue
        break
    else:
        raise AssertionError("no genuine forced alias found in the exact replay")
    assert all(u%p**3 and v%p**2 for u,v in ns)
    ks = tuple(tuple((u-ni)//M for u,ni in zip(x,pair)) for pair in ns)
    assert all(tuple(u-M*k for u,k in zip(x,kk)) == pair for kk,pair in zip(ks,ns))
    assert tuple(v-u for u,v in zip(*ks)) == (-p**3,-2*p**3)
    splits = (ps[0][0]//a,a*ps[0][1]),(ps[1][0]//b,b*ps[1][1])
    assert all(gcd(*pair)==1 and prod(pair)==prod(mods)
               for pair,mods in zip(splits,ps))
    assert splits[0][1]%pa == splits[1][1]%pb == 0
    return ns,ps,ks,splits,(pa,pb)


def check_native(phase,e,f,X,T,P,A,M,p,step,L,D,hk,jmax,Q,V,x,crt,merge,
                 r0,root,nonzero_shared,nearest_in_class):
    hL,hR = L*(hk-D*jmax),L*(hk+D*(jmax+1))
    ns,ps,ks,splits,local_primes = forced_aliases(X,root,P,M,p,Q,V,step,hL,hR,x,crt)
    (m,n),(mp,np) = splits
    q1,q2 = map(prod,ps)
    s,total = p*p,q1*q2
    S1,S2 = s*q1,s*q2
    E = q2*pow(q2,-1,q1)
    alpha = pow(s,-1,total)
    iq1,iq2 = pow(q1,-1,s),pow(q2,-1,s)
    shifts, coefficients = [],[]
    for pair,mods,period in zip(ns,ps,(S1,S2)):
        shifts.append(merge((Q[i]*pow(step*V[i],-1,mods[i]),mods[i]) for i in range(2)))
        coefficients.append(merge(((1-2*i)*4*(period//pair[i])*pow(M*step*V[i],-1,mods[i]),
                                   mods[i]) for i in range(2)))
    beta = crt(shifts[0],q1,shifts[1],q2)
    c = crt(q2*alpha*hL*coefficients[0],q1,-q1*alpha*hR*coefficients[1],q2)
    cp,cm = pow(q2,-1,q1)*c,pow(q1,-1,q2)*c
    assert gcd(beta*c,total)==1
    tau = next(a for a in range(s) if nonzero_shared(a,hL,S1,p,ns[0],Q,V,step,M))
    taub = next(a for a in range(s) if nonzero_shared(a,hR,S2,p,ns[1],Q,V,step,M))
    W = T//isqrt(isqrt(X))
    scales = [step*F(-kk[0]*W,2*V[0]*T*T) for kk in ks]
    radius = 100*(sum(scales)+F(step,T))
    R = T//16
    J = min((F(T,100)/A).__floor__(), (1/(100*radius)).__floor__())
    assert J**80>X**47 and R+J<min(q1,q2)
    assert J>100*(m+mp)*max(local_primes)
    zlo,zhi = -((r0-T)//step),(2*T-r0)//step
    assert r0+step*(zlo-1)<T<=r0+step*zlo
    assert r0+step*zhi<=2*T<r0+step*(zhi+1)

    def unit(w, side):
        return gcd(shifts[side]+w,(q1,q2)[side])==1

    def at(w, side, index):
        divisor,other = splits[side][index],splits[side][1-index]
        return F((cp,cm)[side]*pow(other,-1,divisor)*pow(shifts[side]+w,-1,divisor),divisor)

    large_h = T//(128*m)
    large_k = (large_h*m+mp//2)//mp
    moves = [(0,0),(1,0),(0,1),(1,1),(-1,1),(local_primes[0],1),
             (1,local_primes[1]),(large_h,large_k)]
    for h,k in moves:
        dr,dj = k*mp,h*m-k*mp
        assert max(abs(h*m),abs(dr)) <= T//32 and abs(dj)<=J//32
        rlo,rhi = max(1,1-dr),min(R,R-dr)
        jlo,jhi = max(1,1-dj),min(J,J-dj)
        assert rlo<=rhi and jlo<=jhi
        for r,ok in ((rlo-1,False),(rlo,True),(rhi,True),(rhi+1,False)):
            assert (1<=r<=R and 1<=r+dr<=R)==ok
        for j,ok in ((jlo-1,False),(jlo,True),(jhi,True),(jhi+1,False)):
            assert (1<=j<=J and 1<=j+dj<=J)==ok
        for edge in (-F(1,root(X,40)),F(1,root(X,40))):
            carrier = step*(F(53,77)-edge)
            t = nearest_in_class(S1*(carrier-F(3,2)*scales[0]),tau,s)
            tp = nearest_in_class(F(S2*t,S1),taub,s)
            for tt,period,scale in zip((t,tp),(S1,S2),scales):
                assert F(7,5)<(carrier-F(tt,period))/scale<F(8,5)
            B = q2*t-q1*tp
            assert 0<abs(F(B,s*total))<F(1,100*T)
            mu = alpha*B%total
            for z in (zlo,zhi):
                r = next(r for r in range(R//2,R//2+2048)
                         if unit(z-r,1) and unit(z-r-dr,1))
                j = next(j for j in range(J//2,J//2+2048)
                         if j%s and unit(z-r-j,0) and unit(z-r-j-h*m,0))
                assert rlo<=r<=rhi and jlo<=j<=jhi
                v = r+j
                l1,l2 = z-v,z-v-h*m
                r1,r2 = z-r,z-r-dr
                assert l1%s!=r1%s
                assert at(l2,0,0)==at(l1,0,0) and at(r2,1,0)==at(r1,1,0)
                for rr,jj,wl,wr in ((r,j,l1,r1),(r+dr,j+dj,l2,r2)):
                    vv = rr+jj
                    ell = (rr+jj*E)%total
                    assert (ell%q1,ell%q2)==(vv,rr)
                    assert abs((ell+total//2)%total-total//2)**20>X**23
                    ph = F(c*pow(beta+z-ell,-1,total)-mu*ell,total)-F((iq1*tau-iq2*taub)*z,s)
                    split = (at(wl,0,0)+at(wl,0,1)+at(wr,1,0)+at(wr,1,1)
                             -F(vv*t,S1)+F(rr*tp,S2)-F(iq1*tau*wl,s)+F(iq2*taub*wr,s))
                    assert (ph-split).denominator==1
                for side,ww1,ww2,shift_amt,prime in ((0,l1,l2,h*m,local_primes[0]),
                                                     (1,r1,r2,dr,local_primes[1])):
                    x1,x2 = shifts[side]+ww1,shifts[side]+ww2
                    assert x2==x1-shift_amt
                    difference = (pow(x2,-1,prime)-pow(x1,-1,prime))%prime
                    assert difference == shift_amt*pow(x1*x2,-1,prime)%prime
                    assert bool(difference) == bool(shift_amt%prime)
    print(phase,(e,f),"native unbalanced splits, both windows and hard ends, axes, gcd collisions and shared phases passed")


if __name__ == "__main__":
    check_budget()
    finite_shift_average()
    source = SEED.read_text()
    marker = "    hL,hR = L*(hk-D*jmax),L*(hk+D*(jmax+1))\n"
    hook = (
        "    check_native(phase,e,f,X,T,P,A,M,p,step,L,D,hk,jmax,Q,V,x,crt,merge,\n"
        "                 r0,root,nonzero_shared,nearest_in_class)\n"
    )
    assert source.count(marker)==1
    exec(compile(source.replace(marker,hook+marker),str(SEED),"exec"),
         {"__file__":str(SEED),"check_native":check_native})
