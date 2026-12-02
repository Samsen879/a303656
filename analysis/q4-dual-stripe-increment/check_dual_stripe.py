"""Native factored-alias and exact hard dual-completion controls."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path

SEED = Path(__file__).resolve().parent.parent / "q4-high-mask-increment" / "check_high_mask.py"


def check_budget():
    P, T, m = F(47, 80), F(4, 5), F(11, 40)
    D, m3 = 2*P-T, 2*P-2*m
    assert (D, m3, D-m) == (F(3, 8), F(5, 8), F(1, 10))
    assert min(2*(D-m), D-m, D-m3/2)/4 == F(1, 64)
    assert 2*m+F(1, 100) < P < 3*m
    assert T-F(7, 80) == F(57, 80) > P


def is_prime(n):
    return n > 1 and all(n%d for d in range(2, isqrt(n)+1))


def forced_aliases(X, root, P, M, p, Q, V, step, hL, hR, x, crt):
    shift = -pow(p, -1, M)%M
    while shift%p == 0:
        shift += M
    C, delta = p*shift, M*p**3
    avoid = p*M*step*hL*hR*prod(Q)*prod(V)*C*delta*(C+2*delta)*(C-2*delta)
    want = root(X**11, 40)
    prime = 20000

    def next_prime():
        nonlocal prime
        prime += 1
        while not is_prime(prime) or avoid%prime == 0:
            prime += 1
        return prime

    factors = []
    for _ in range(2):
        block, known = 1, []
        while block < want:
            q = next_prime()
            block *= q
            known.append(q)
        assert want <= block < 10**6*want
        assert len(set(known)) == len(known) and block == prod(known)
        factors.append(block)
    m1, m2 = factors
    ell0 = next_prime()
    forced = m1*m2*ell0
    stride = M*p**3*forced
    assert gcd(M*p**3, forced) == 1 and stride*1000 < P
    residue = crt(crt(1, M, p*p, p**3), M*p**3, 0, forced)
    first = M*P+(residue-M*P)%stride
    for i in range(256):
        y = first+i*stride
        assert M*P <= y < M*P+P//3
        ns = (y, 2*y+C), (y+delta, 2*y+C+2*delta)
        ps = tuple((a//p**2, b//p) for a,b in ns)
        if gcd(ps[0][0]//forced, forced) > 1:
            continue
        assert ps[0][0] % forced == 0
        if gcd(prod(ps[0]), prod(ps[1])) > 1:
            continue
        if any(gcd(*pair) != p for pair in ns):
            continue
        if any(gcd(ni, qi) != 1 or gcd(mod, M*hL*hR*step*v) != 1
               for pair, mods in zip(ns,ps)
               for ni,qi,mod,v in zip(pair,Q,mods,V)):
            continue
        break
    else:
        raise AssertionError("native forced alias search did not find a genuine lift")
    assert all(a%p**3 and b%p**2 for a,b in ns)
    ks = tuple(tuple((xx-ni)//M for xx,ni in zip(x,pair)) for pair in ns)
    assert all(tuple(xx-M*k for xx,k in zip(x,kk)) == pair for kk,pair in zip(ks, ns))
    assert tuple(b-a for a,b in zip(*ks)) == (-p**3,-2*p**3)
    q1, q2 = map(prod, ps)
    m3 = q1//(m1*m2)
    assert q1 == m1*m2*m3 and m3%ell0 == 0 and m3%ell0**2 != 0
    assert all(gcd(a,b) == 1 for a,b in ((m1,m2),(m1,m3),(m2,m3),(q1,q2)))
    return ns, ps, ks, (m1,m2,m3), ell0


def small_zero_and_cut():
    p = 17
    exact = Counter((u+0*pow(u,-1,p))%p for u in range(1,p))
    assert exact == Counter(range(1,p))
    exact[0] += 1
    assert exact == Counter(range(p))  # at a=0 the complete sum is -1
    modulus, start, length, c, alpha = 3*5*7, 19, 8, 2, F(53,77)
    lhs, completed = Counter(), Counter()
    for x in range(start,start+length):
        if gcd(x,modulus) == 1:
            lhs[(F(c*pow(x,-1,modulus),modulus)+alpha*x)%1] += 1
        for u in range(modulus):
            if gcd(u,modulus) == 1 and (u-x)%modulus == 0:
                completed[(F(c*pow(u,-1,modulus),modulus)+alpha*x)%1] += 1
    assert lhs == completed and lhs


def check_native(phase,e,f,X,T,P,A,M,p,step,L,D,hk,jmax,Q,V,x,crt,merge,
                 r0,root,nonzero_shared,nearest_in_class):
    hL, hR = L*(hk-D*jmax), L*(hk+D*(jmax+1))
    ns,ps,ks,parts,ell0 = forced_aliases(X,root,P,M,p,Q,V,step,hL,hR,x,crt)
    m1,m2,m3 = parts
    q1,q2 = map(prod,ps)
    total,s = q1*q2,p*p
    S1,S2 = s*q1,s*q2
    E = q2*pow(q2,-1,q1)
    invs = pow(s,-1,total)
    shifts, coeffs = [], []
    for pair,mods,period in zip(ns,ps,(S1,S2)):
        shifts.append(merge((Q[i]*pow(step*V[i],-1,mods[i]),mods[i]) for i in range(2)))
        coeffs.append(merge(((1-2*i)*4*(period//pair[i])*pow(M*step*V[i],-1,mods[i]),
                             mods[i]) for i in range(2)))
    beta = crt(shifts[0],q1,shifts[1],q2)
    c = crt(q2*invs*hL*coeffs[0],q1,-q1*invs*hR*coeffs[1],q2)
    c1 = pow(q2,-1,q1)*c % q1
    assert gcd(c*beta,total) == 1
    tau = next(a for a in range(s) if nonzero_shared(a,hL,S1,p,ns[0],Q,V,step,M))
    taub = next(a for a in range(s) if nonzero_shared(a,hR,S2,p,ns[1],Q,V,step,M))
    i1,i2 = pow(q1,-1,s),pow(q2,-1,s)
    W = T//isqrt(isqrt(X))
    scales = [step*F(-kk[0]*W,2*V[0]*T*T) for kk in ks]
    radius = 100*(sum(scales)+F(step,T))
    R = T//16
    J = min((F(T,100)/A).__floor__(), (1/(100*radius)).__floor__())
    assert J**80 > X**47 and R+J < min(q1,q2)
    zlo,zhi = -((r0-T)//step),(2*T-r0)//step
    assert r0+step*(zlo-1) < T <= r0+step*zlo
    assert r0+step*zhi <= 2*T < r0+step*(zhi+1)

    def shared_good(w):
        return all(gcd(q+step*v*w,s) == 1 for q,v in zip(Q,V))

    for edge in (-F(1,root(X,40)),F(1,root(X,40))):
        carrier = step*(F(53,77)-edge)
        t = nearest_in_class(S1*(carrier-F(3,2)*scales[0]),tau,s)
        tp = nearest_in_class(F(S2*t,S1),taub,s)
        for tt,period,scale in zip((t,tp),(S1,S2),scales):
            assert F(7,5) < (carrier-F(tt,period))/scale < F(8,5)
        B = q2*t-q1*tp
        assert 0 < abs(F(B,s*total)) < F(1,100*T)
        mu = invs*B%total
        for z in (zlo,zhi):
            r = next(a for a in range(R//2,R//2+2048)
                     if gcd(shifts[1]+z-a,q2) == 1 and shared_good(z-a))
            for start_j in (1,J-2047):
                j = next(a for a in range(start_j,start_j+2048)
                         if a%s and gcd(shifts[0]+z-r-a,q1) == 1 and shared_good(z-r-a))
                assert 1 <= r <= R and 1 <= j <= J
                v, le = r+j,(r+j*E)%total
                assert (le%q1,le%q2) == (v,r)
                assert abs((le+total//2)%total-total//2)**20 > X**23
                wL,wR = z-v,z-r
                assert wL%s != wR%s
                u,uR = shifts[0]+wL,shifts[1]+wR
                right_c = pow(q1,-1,q2)*c
                fl = F(c1*pow(u,-1,q1),q1)-F(v*t,S1)-F(i1*tau*wL,s)
                fr = F(right_c*pow(uR,-1,q2),q2)+F(r*tp,S2)+F(i2*taub*wR,s)
                native = F(c*pow(beta+z-le,-1,total)-mu*le,total)-F((i1*tau-i2*taub)*z,s)
                assert (native-fl-fr).denominator == 1

                # Actual left linear phase, with a test selector frequency 53/77.
                theta = F(53,77)
                alpha = F(t,S1)-F(i1*tau,s)-theta
                core = (-alpha*q1).__floor__()
                D0 = q1//T
                for a in (core, core-D0-1, core+D0+1, 0):
                    full = F(c1*pow(u,-1,q1)-a*u,q1)
                    local = sum(F(pow(q1//m,-1,m)*(c1*pow(u,-1,m)-a*u),m) for m in parts)
                    assert (full-local).denominator == 1
                    assert (full+(alpha+F(a,q1))*u-F(c1*pow(u,-1,q1),q1)-alpha*u).denominator == 1
                # Two exact hard endpoints under x=shift+z-v.
                b, end = shifts[0]+z-(R+J),shifts[0]+z-2
                assert b <= u <= end
                for x0,included in ((b-1,False),(b,True),(end,True),(end+1,False)):
                    assert (2 <= shifts[0]+z-x0 <= R+J) == included

    for h,k in ((1,1),(1,(m1*pow(m2,-1,ell0))%ell0),
                (1,(-m1*pow(m2,-1,ell0))%ell0),(ell0,1)):
        d1,d2 = (h*m1)%ell0,(k*m2)%ell0
        parity = Counter((0,d1,d2,(d1+d2)%ell0))
        assert any(n%2 for n in parity.values()) == bool((h*k)%ell0)
    print(phase,(e,f),"factored native aliases, full-stripe ends, both dual annuli, exact CRT and collision signs passed")


if __name__ == "__main__":
    check_budget()
    small_zero_and_cut()
    source = SEED.read_text()
    marker = "    hL,hR = L*(hk-D*jmax),L*(hk+D*(jmax+1))\n"
    hook = (
        "    check_native(phase,e,f,X,T,P,A,M,p,step,L,D,hk,jmax,Q,V,x,crt,merge,\n"
        "                 r0,root,nonzero_shared,nearest_in_class)\n"
    )
    assert source.count(marker) == 1
    exec(compile(source.replace(marker, hook+marker), str(SEED), "exec"),
         {"__file__":str(SEED),"check_native":check_native})
