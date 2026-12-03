from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

fixture = Path(__file__).resolve().parent.parent / "a303656-gap24-macroscopic-quotient-packing" / "verify.py"
assert sha256(fixture.read_bytes()).hexdigest() == (
    "dcddf5174d4e9352c2161367244ea30f95c847c80e4a9d786c1c6186566b25eb"
)
native = run_path(str(fixture))
X,H = native["X"],native["H"]
JUMP = native["JUMP"]
product = native["gaussian_product"]
dot = native["dot"]
conj = native["conj"]


def rectangle_lift():
    Q,a = 1739,656
    assert Q == 37*47 and Q%1080 == 659 and gcd(Q,6)==1
    b=(-6*pow(a,-1,Q))%Q
    lo_u,hi_u = a-20,a+30
    lo_z,hi_z = b-20,b+30
    ground = {(u,z) for u in range(lo_u,hi_u) for z in range(lo_z,hi_z)
              if (u*z+6)%Q == 0}
    assert ground == {(656,896),(675,912),(684,900)}

    for t in (1,17,37,Q):
        aa=(t*a+Q//2)%Q-Q//2
        bb=(t*b+Q//2)%Q-Q//2
        r=t*(-6-a*b)%Q
        left_values={t*(u-a)+aa:u for u in range(lo_u,hi_u)}
        right_values={t*(z-b)+bb:z for z in range(lo_z,hi_z)}
        recovered=set()
        for A,u in left_values.items():
            for B,z in right_values.items():
                quotient,rem=divmod(A*B-aa*bb-t*r,t*Q)
                if rem != 0 or (u*z+6)%Q:
                    continue
                assert A*B == t*(Q*quotient+r)+aa*bb
                recovered.add((u,z))
        assert recovered==ground
        zero={(u,z) for u,z in recovered
              if (t*(u-a)+aa)*(t*(z-b)+bb)==0}
        assert zero == ({(a,b)} if t==Q else set())

    assert {(u,z) for u,z in ground if lo_u<=u<685 and lo_z<=z<912}=={(656,896),(684,900)}
    assert {(u,z) for u,z in ground if lo_u<=u<=656 and lo_z<=z<902}=={(656,896)}


def pencils_at_integer_start():
    g1,g2,h0=(296866,24705),(303346,42849),(297751,114046)
    directions=[
        product(product(g1,g2),h0),
        product(product(conj(g1),g2),h0),
        product(product(g1,conj(g2)),h0),
    ]
    D=dot(directions[0],directions[0])
    ps=[native["Pencil"].make(h,k,phase,r,q)
        for h,k,phase,r,q in zip(directions,(405,0,432),(73,181,181),(0,0,3),(41,61,53))]
    base,period=0,1
    for p in ps:
        first,_=p.roots()
        base=native["native"]["crt"](base,period,first[0],p.anchor)
        period*=p.anchor
    assert period==prod(p.anchor for p in ps)

    Z=X//2
    coef=native["C1"]*D
    previous=native["native"]["previous_index"]
    index=previous(lambda k:coef*(1080*(base+period*k))**2,Z+H//2)
    t=1080*(base+period*index)
    norms,quotients,weights=[],[],[]
    for p in ps:
        wt=native["hit_controls"](p,t,Z)
        s,rho,bot=p.vectors(t)
        Q,u=rho
        z,w=bot
        a,A=dot(s,s),dot(rho,rho)
        theta=p.theta(t)
        n=p.norm(t)
        assert n==a*(theta**2+(JUMP*theta+2)**2)+F(9*(1+JUMP**2),a)-12
        assert a*theta==Q*s[0]+u*s[1]
        assert z == JUMP*Q+F(2*(Q*dot(s,rho)-3*u),A)
        assert abs(z-Q*(JUMP+2/theta))*isqrt(X)<10**9
        assert (u*z+6)%Q==0 and (u*z+6)//Q==w
        assert 0<u<Q and n*(n+24)%p.anchor==0
        norms.append(n)
        quotients.append(theta)
        weights.append(wt)

    K=H//X.bit_length()
    step=F(K,X)
    floor_grid=min(quotients)-step/4
    cells=[(theta-floor_grid)//step for theta in quotients]
    assert cells==[0,0,0]
    signed=[weights[0],weights[1],-3*weights[2]]

    def direct(start,d,absolute):
        return sum((abs(signed[0]*signed[i]) if absolute else signed[0]*signed[i])
                   for i in (1,2) if start<norms[0]<=start+H
                   and start<norms[i]<=start+H
                   and abs(quotients[i]-quotients[0]-d)<=step)

    assert direct(Z,F(0),False)==weights[0]*(weights[1]-3*weights[2])
    assert direct(Z,F(0),True)==weights[0]*(weights[1]+3*weights[2])>0
    assert direct(Z,2*step,True)==0
    assert direct(norms[0],F(0),True)==0
    first=max(norms)-H
    assert direct(first,F(0),True)==direct(Z,F(0),True)
    assert direct(first-1,F(0),True)<direct(first,F(0),True)

    mass={73:defaultdict(F),181:defaultdict(F)}
    energy={73:defaultdict(F),181:defaultdict(F)}
    count={73:defaultdict(int),181:defaultdict(int)}
    for p,c,w in zip(ps,cells,weights):
        mass[p.phase][c]+=w
        energy[p.phase][c]+=w*w
        count[p.phase][c]+=1
    for phase in (73,181):
        for cell in mass[phase]:
            assert mass[phase][cell]**2<=count[phase][cell]*energy[phase][cell]
    assert count[73][0]==1 and count[181][0]==2


def main():
    rectangle_lift()
    pencils_at_integer_start()
    print("native composite pivot: exact modular box, factor lift and zero-factor branch")
    print("one true quotient cell: both phases, three split anchors and original signed Brun weights")
    print("integer physical endpoints: common hit, translated-grid miss and endpoint exit")
    print("PASS")


if __name__=="__main__":
    main()
