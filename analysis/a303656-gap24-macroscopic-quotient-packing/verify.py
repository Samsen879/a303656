from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

fixture = Path(__file__).resolve().parent.parent / "a303656-gap24-log-scale-transfer-audit" / "verify.py"
assert sha256(fixture.read_bytes()).hexdigest() == (
    "0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d"
)
native = run_path(str(fixture))
X,H = native["X"],native["H"]
JUMP = 216
C1 = 36+(6*JUMP+2)**2


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def conj(a):
    return a[0],-a[1]


def gaussian_product(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


@dataclass(frozen=True)
class Pencil:
    direction: tuple
    rho0: tuple
    origin0: tuple
    phase: int
    residue: int
    anchor: int

    @classmethod
    def make(cls,h,mark,phase,residue,anchor):
        v = (659,656)
        assert gcd(*h)==1 and 0<h[1]<h[0]
        assert all((x-(6+(6*mark-1)*y))%6480==0 for x,y in zip(h,v))
        rhs,rem = divmod(18-det(v,h),6480)
        assert rem == 0
        dx = rhs*pow(h[1],-1,h[0]) % h[0]
        dy,remainder = divmod(h[1]*dx-rhs,h[0])
        assert remainder == 0
        rho0=(v[0]+6480*dx,v[1]+6480*dy)
        assert det(rho0,h)==18
        assert all((x+y)%6==0 for x,y in zip(h,rho0))
        s0=tuple((x+y)//6 for x,y in zip(h,rho0))
        assert det(rho0,s0)==3 and tuple(x%3 for x in s0)==(1,1)
        return cls(h,rho0,s0,phase,residue,anchor)

    def vectors(self,t):
        h=self.direction
        s=tuple(x+t*y for x,y in zip(self.origin0,h))
        rho=tuple(x+6*t*y for x,y in zip(self.rho0,h))
        bot=tuple(2*x+JUMP*y for x,y in zip(s,rho))
        return s,rho,bot

    def norm(self,t):
        _,rho,bot=self.vectors(t)
        return dot(rho,rho)+dot(bot,bot)-12

    def theta(self,t):
        s,rho,_=self.vectors(t)
        return F(dot(s,rho),dot(s,s))

    def roots(self):
        q = self.anchor
        first = [n for n in range(q) if self.norm(1080*n)%q == 0]
        second = [n for n in range(q) if (self.norm(1080*n)+24)%q == 0]
        assert len(first)==2 and len(second) in (1,2)
        assert set(first).isdisjoint(second)
        return first,second


def hit_controls(pencil,t,Z):
    s,rho,bot=pencil.vectors(t)
    Q,u=rho
    z,w=bot
    a,A=dot(s,s),dot(rho,rho)
    m=pencil.norm(t)
    assert gcd(*rho)==1 and gcd(*s)==1 and det(rho,s)==3 and det(rho,bot)==6
    assert 2*abs(dot(rho,s))<A and a>X//10**8
    assert 0<u<Q and X//10**6<A<X//1000 and (Q%1080,u%1080)==(659,656)
    assert (m%216,m%5)==(pencil.phase,pencil.residue)
    assert m%pencil.anchor==0 and (Q+w)**2+(u-z)**2==m+24
    assert Z<m<m+24<=Z+H
    a0=A+F(36,A)-12
    assert a0+H<Z and a0+H<m-H-1
    disk=native["disk_count"]
    row=(Q,u,z,w)
    assert [disk(row,0,start+H)-disk(row,0,start)
            for start in (m-H-F(1,7),m-H,m-F(1,7),m)]==[0,1,1,0]
    wt=native["optional_weight"](Q,u,pencil.anchor)
    assert wt>0
    return wt


def main():
    g1,g2,h0=(296866,24705),(303346,42849),(297751,114046)
    directions=[
        gaussian_product(gaussian_product(g1,g2),h0),
        gaussian_product(gaussian_product(conj(g1),g2),h0),
        gaussian_product(gaussian_product(g1,conj(g2)),h0),
    ]
    D=dot(directions[0],directions[0])
    assert all(dot(h,h)==D for h in directions)
    ps=[Pencil.make(h,k,phase,r,q)
        for h,k,phase,r,q in zip(directions,(405,0,432),(73,181,181),(0,0,3),(41,61,53))]
    phase_roots=[p.roots() for p in ps]
    assert tuple(len(x[1]) for x in phase_roots)==(2,2,1)
    anchor_product=prod(p.anchor for p in ps)
    base,period=0,1
    for p,roots in zip(ps,phase_roots):
        base=native["crt"](base,period,roots[0][0],p.anchor)
        period*=p.anchor
    assert period==anchor_product

    Z=F(X,2)+F(7,29)
    center=Z+H//2
    index=native["previous_index"](lambda k:C1*D*(1080*(base+period*k))**2,center)
    t=1080*(base+period*index)
    assert 0<=center-C1*D*t*t<F(H,100)
    weights=[hit_controls(p,t,Z) for p in ps]
    assert weights[0]*weights[1]>0 and -3*weights[0]*weights[2]<0
    for p in ps[1:]:
        assert abs(ps[0].vectors(t)[1][0]-p.vectors(t)[1][0])*10**5>isqrt(X)
        gap=abs(ps[0].theta(t)-p.theta(t))
        assert F(1,4)<X*gap<10**44

    # Real zero-mode surrogate: both centers lie inside the physical cut and
    # within the forbidden quotient strip, with valid native root densities
    # on each separate pencil, but the real partner is not in that lattice.
    real_partner=t+F(dot(ps[0].origin0,directions[0])-dot(ps[1].origin0,directions[1]),D)
    assert real_partner.denominator!=1
    assert Z<ps[1].norm(real_partner)<Z+H
    assert X*abs(ps[0].theta(t)-ps[1].theta(real_partner))<F(1,16)

    print("three signed native rows: macroscopic canonical origins, separated pivots and exact endpoints")
    print("shared start and independent true anchors: two positive rows and one adverse residue")
    print("quotient gap has order 1/X; real center surrogate enters the discrete forbidden strip")
    print("PASS")


if __name__ == "__main__":
    main()
