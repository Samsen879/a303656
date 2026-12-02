"""Native periodic and long-period alias pairs at the balance scale."""
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd,isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
spec = spec_from_file_location("check_low_core", here/"check_low_core.py")
native = module_from_spec(spec)
spec.loader.exec_module(native)
previous = native.verify


def verify(phase, rows, M, mm, h, X, root, angles, extended,
           H,z0,z1,qL,qR,slopes,guard):
    previous(phase,rows,M,mm,h,X,root,angles,extended,H,z0,z1,qL,qR,slopes,guard)
    p = 59
    e,f,jb = (3,2,1) if extended else (2,1,0)
    rc = {73:(3128,40857),181:(223,180673)}[phase][extended]
    m = mm[0]
    V = [b-a for a,b in zip(m,mm[1])]
    C = 2*angles[0]%M
    ep = angles[0]
    while any(gcd(a,l)**20>=X for (a,*_),l in zip(rows(0)[1],(ep,C-ep))):
        ep += M
    ell = ep,C-ep
    T = root(X**4,5)
    J = p*int(F(C*(m[1]+V[1]*T),p*m[1]))+2*p+jb
    lo = (J-F(1,2)-C)*m[1]/(C*V[1])
    r = -((-lo)//1)
    step = p**(e+1)
    r += (rc-r)%step

    def shifted(t):
        return tuple(a+t*b for a,b in zip(m,V))

    while gcd(*shifted(r))!=p**f:
        r += step
    q = shifted(r)
    assert T<=r<2*T<=X and round(F(C*q[1],m[1]))==J
    assert all(Q%p**s==0 and Q%p**(s+1) for Q,s in zip(q,(e,f)))

    P = root(X**3,16)*isqrt(T)
    y = M*P+1
    while (gcd(y,h*V[0]*V[1]*q[0]*q[1])>1
           or gcd(y+M,h*V[1]*q[1])>1):
        y += M
    assert gcd(y*(y+M),M)==1 and gcd(y,y+M)==1
    assert y*(y+M)>T*root(X,4)
    x = tuple(z//3+(1-z//3)%M for z in m)
    theta = F(1,q[0]*q[1])
    for ys in ((y,y),(y,y+M)):
        for i,(Y,Q) in enumerate(zip(ys,q)):
            k = (x[i]-Y)//M
            assert x[i]-M*k==Y and gcd(Y,Q)==1
            assert P//2<abs(k)<2*P and abs(k)<Q//2
            center = F(ell[i],m[i])
            B = min(q)//root(X,2)//2
            for b in (-B,B):
                qend = center*Q+b
                nend = round(qend)
                theta_i = theta if i==0 else -theta
                phase_left = (theta_i-F(k,Q))*qend
                phase_right = theta_i*center*Q-k*center+theta_i*b-F(k*b,Q)
                assert phase_left==phase_right
                assert abs((theta_i-F(k,Q))*(nend-qend))<=F(2*P,Q)

    rates = [F(l,m0) for l,m0 in zip(ell,m)]
    for edge in (-F(1,root(X,40)), F(1,root(X,40))):
        edge_phase = F(53,77)-edge+theta*sum(a*b for a,b in zip(rates,V))
        assert abs(edge_phase-F(53,77)) <= F(2,root(X,40))
    # Conjugating the minus leg at -theta gives a plus in this slope.
    before = theta*sum(a*b for a,b in zip(rates,q))
    after = theta*sum(a*b for a,b in zip(rates,shifted(r+step*y)))
    assert after-before==step*y*theta*sum(a*b for a,b in zip(rates,V))

    # Exact native r period for the equal translated residues and the
    # 77-cycle annihilation on the same unequal-power r progression.
    assert gcd(step,77)==gcd(y,77)==1
    assert all(gcd(Q,y)==1 for Q in q)
    for t in (0,1,76):
        q1 = shifted(r+step*y*t)
        assert all((a-b)%y==0 for a,b in zip(q1,q))
        assert all(pow(M*a,-1,y)==pow(M*b,-1,y) for a,b in zip(q1,q))
    assert len({(53*step*y*t)%77 for t in range(77)})==77
    print(phase,(e,f),"balanced common period, exact 77 orbit, native long-period pair passed")


native.verify = verify
native.main()
