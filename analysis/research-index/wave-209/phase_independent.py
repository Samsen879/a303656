"""Independent local phase, Fourier average and power-budget checks."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

data={}
exec(Path("sources/1999/replay.py").read_text().split("for B, G, flags")[0],data)
J,p,q,w,f,M=(data[k] for k in ("J","p","q","w","f","M"))
D=p*q
assert (w*w+1)%D==0
for ell in (p,q):
    c=pow(f*M*(D//ell),-1,ell)
    inv=lambda u: pow(u,-1,ell)
    e,j0,b0,g0=2,6,3,8
    U,V=23,10
    assert (U-w*V)%ell==0
    G=V*inv(e)%ell
    beta=-c*U*inv(e*j0)%ell
    omega=w%ell
    for delta in range(1,ell):
        B=(e*delta-U*inv(j0))%ell
        for g in range(ell):
            for z in range(1,ell):
                b=(z-omega*f*g)%ell
                r=J*inv(z)-omega*f*g
                original=(-c*delta*r+c*B*inv(e)*(b-b0)+c*f*G*inv(j0)*(g-g0))%ell
                constant=(-beta*b0-c*f*G*inv(j0)*g0)%ell
                assert original==(c*delta*(z-J*inv(z)-b0)+beta*z+constant)%ell
    for h in range(ell):
        direct, formula=Counter(),Counter()
        num=0
        for z in range(1,ell):
            t=(c*(z-J*inv(z)-b0)-h)%ell
            for delta in range(1,ell):
                direct[(delta*t+beta*z)%ell]+=1
            formula[beta*z%ell]-=1
            if t==0:
                formula[beta*z%ell]+=ell
                num+=1
        assert num<=2 and len({direct[i]-formula[i] for i in range(ell)})==1
print("actual shifted phase at both primes, nonzero translates, e=2 j0=6, all Fourier modes")

# The primitive determinant recombination reduces to this exact character
# table after grouping modulo fM. Use the literal coprime f and M.
assert gcd(f,M)==1
for t in (1,2,-7,15,M-1,M+1,0,-M,M,f*M,(f+1)*M):
    # The lift phases give all roots of one cyclic subgroup equally often.
    order=M//gcd(t,M)
    phases=Counter((f*k*t)%(f*M) for k in range(M))
    assert set(phases)==set(range(0,f*M,f*M//order))
    assert set(phases.values())=={M//order}
    if order==1:
        step=t//M
        primitive=Counter((u*step)%f for u in range(f) if gcd(u,f)==1)
        if step%f:
            assert primitive==Counter(range(1,f))
        else:
            assert primitive=={0:f-1}
# Derive the global exponents before epsilon from the packet-band sums.
pmax,qmax=Q(28,100),Q(29,100)
packet_const=(pmax+qmax)/2
packet_line=pmax/2+3*qmax/2
packet_area=3*(pmax+qmax)/2
assert (Q(1,2)+packet_const,packet_line,packet_area-Q(1,2))==(Q(".785"),Q(".575"),Q(".355"))
F=Q(".258")
assert (Q(".785")+F/2,Q(".575")+3*F/2,Q(".355")+5*F/2)==(Q(".914"),Q(".962"),Q(1))
F=Q(".312")
assert (Q(".785")-Q(".135")+F/2,Q(".355")-Q(".135")+5*F/2)==(Q(".806"),Q(1))
print("recombined lift factors and exact .258/.312 budget exponents")
