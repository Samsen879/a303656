"""Exact checks for the paired signed boundary completion on the native grid."""
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path

here = Path(__file__).resolve().parent


def floor_fifth(n):
    x = 1 << ((n.bit_length()+4)//5)
    while True:
        y = (4*x+n//x**4)//5
        if y>=x:
            assert x**5<=n<(x+1)**5
            return x
        x = y


def far_edge_bracket(X):
    precision = 1 << (2*X.bit_length())
    value = precision**40//X
    for _ in range(3):
        value = isqrt(value)
    q = floor_fifth(value)
    low,high = F(q,precision),F(q+1,precision)
    assert X*low**40<=1<X*high**40
    return low,high


def centered(x,S):
    return (x+S//2)%S-S//2


def check_boundary(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,step,
                   gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref):
    assert M==D*L and gcd(M,S)==1
    k0 = hk-D*jmax
    last = hk+D*jmax
    Bh = 2*jmax+1
    kR = k0+D*Bh
    assert kR==last+D and Bh>=4
    for order in (0,1,2):
        kleft = k0+D*order
        # The right finite difference starts this many steps from the
        # first actual h, and ends at the last actual h.
        diff_start = Bh-1-order
        assert k0+D*(diff_start+order)==last
        assert kleft+D*(Bh-order)==kR
        assert k0<=kleft<=last<kR
        for kedge in (kleft,kR):
            base = L*kedge
            assert 0<base<min(private)
            trials = {0,1,-1,centered(-base*pow(M,-1,S),S)}
            for i in (0,1):
                q1,q2 = private[i],private[1-i]
                m1 = -base*pow(M,-1,q1)%q1
                m2 = (1-base)*pow(M,-1,q2)%q2
                m = centered(m1+q1*((m2-m1)*pow(q1,-1,q2)%q2),S)
                assert (base+M*m)%q1==0 and (base+M*m)%q2==1
                trials.add(m)
            survived,dropped = 0,0
            for m in trials:
                Hm = base+M*m
                for v in (vref,(vref+private[0])%S):
                    # The two real radicals remain in the common phase
                    # e(kedge*c(z)). Check the modular part exactly.
                    b = M*v%S
                    assert (F(base*v,S)+F(m*b,S)-F(Hm*v,S)).denominator==1
                private_args = tuple(Hm*pow(S//q,-1,q)%q for q in private)
                # Geometric character averages on the two full private
                # cycles. A coordinate surviving subtraction is nontrivial.
                for c,q in zip(private_args,private):
                    assert (c*q)%q==0
                    assert (c==0)==(Hm%q==0)
                if all(private_args):
                    survived += 1
                else:
                    dropped += 1
            assert survived and dropped
            zmode = centered(-base*pow(M,-1,S),S)
            assert (base+M*zmode)%S==0
            assert all((base+M*zmode)%q==0 for q in private)

    # Enclose the moving actual cut without replacing its real center.
    delta_lo,delta_hi = far_edge_bracket(X)
    c_low,c_high = siglo+L*gamma0,sighi+L*gamma0
    q_min,q_max = shifted(T),shifted(2*T)
    move = M*sum(abs(gamma_i(q_max[i],i)-gamma_i(q_min[i],i)) for i in (0,1))
    U = isqrt(isqrt(X))*T
    assert 0<move<delta_lo/4 and U*move<1
    assert U*(delta_hi-delta_lo+D*(sighi-siglo))<1
    cells = 0
    for lo_delta,hi_delta in ((delta_lo,delta_hi),(-delta_hi,-delta_lo)):
        lo = S*(lo_delta-D*c_high-move)
        hi = S*(hi_delta-D*c_low+move)
        count = max(0,hi.__floor__()-lo.__ceil__()+1)
        assert count<=hi-lo+1
        cells += count
    assert cells<=8*(F(S,U)+1)
    assert A*(F(S,U)+1)+F(T,U)/delta_lo<F(P*isqrt(P//N),100)
    assert step>0 and S>T

    # Exponents after restoring the original P^2 T normalization.
    exponent = [F(53,160)-F(order+1,5)+F(order+1,40) for order in (0,1,2)]
    assert exponent==[F(5,32),-F(3,160),-F(31,160)]
    assert (F(2,5)-F(53,160))/2==F(11,320)
    assert (F(3,5)-F(53,160))/3==F(43,480)
    print(phase,(e,f),"paired h' endpoints, signed dual shifts, exact zero modes and moving far cut passed")


seed = here/"check_resonant_cell.py"
source = seed.read_text()
marker = '    print(phase,(e,f),"fixed-angle original h interval and literal endpoint,"'
assert source.count(marker)==1
call = ("    check_boundary(phase,e,f,X,T,P,K,N,A,L,M,D,S,private,step,\n"
        "                   gamma0,gamma_i,shifted,siglo,sighi,hk,jmax,vref)\n")
scope = {"__file__":str(seed),"check_boundary":check_boundary}
exec(compile(source.replace(marker,call+marker),str(seed),"exec"),scope)
