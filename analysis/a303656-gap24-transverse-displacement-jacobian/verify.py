from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path

fixture=Path(__file__).resolve().parent.parent/"a303656-gap24-macroscopic-quotient-packing"/"verify.py"
assert sha256(fixture.read_bytes()).hexdigest()==(
    "dcddf5174d4e9352c2161367244ea30f95c847c80e4a9d786c1c6186566b25eb"
)
pinned=run_path(str(fixture))
native=pinned["native"]
X,H=pinned["X"],pinned["H"]
dot,det=pinned["dot"],pinned["det"]
mul,conj=pinned["gaussian_product"],pinned["conj"]


def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))


@dataclass(frozen=True)
class Pencil:
    direction: tuple
    top0: tuple
    origin0: tuple
    sign: int
    phase: int
    residue: int
    anchor: int

    @classmethod
    def make(cls,direction,mark,sign,phase,residue,anchor):
        native_top=(659,656)
        assert gcd(*direction)==1
        assert all((a-6-(6*mark-1)*b)%6480==0 for a,b in zip(direction,native_top))
        rhs,rem=divmod(18-det(native_top,direction),6480)
        assert rem==0
        x=rhs*pow(direction[1],-1,abs(direction[0]))%abs(direction[0])
        y,rem=divmod(direction[1]*x-rhs,direction[0])
        assert rem==0
        top=(native_top[0]+6480*x,native_top[1]+6480*y)
        assert det(top,direction)==18
        assert all((a+b)%6==0 for a,b in zip(top,direction))
        origin=tuple((a+b)//6 for a,b in zip(top,direction))
        assert det(top,origin)==3
        return cls(direction,top,origin,sign,phase,residue,anchor)

    def vectors(self,t):
        s=tuple(a+self.sign*t*b for a,b in zip(self.origin0,self.direction))
        rho=tuple(a+6*self.sign*t*b for a,b in zip(self.top0,self.direction))
        bot=tuple(2*a+216*b for a,b in zip(s,rho))
        return rho,s,bot

    def norm(self,t):
        rho,_,bot=self.vectors(t)
        return dot(rho,rho)+dot(bot,bot)-12


def hit(p,t,Z):
    rho,s,bot=p.vectors(t)
    Q,u=rho
    z,w=bot
    A=dot(rho,rho)
    m=p.norm(t)
    theta=F(dot(rho,s),dot(s,s))
    assert det(rho,s)==3 and det(rho,bot)==6
    assert gcd(*rho)==gcd(*s)==1 and 2*abs(dot(rho,s))<A
    assert dot(s,s)>X//10**8 and 0<u<Q and X//10**6<A<X//1000
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,p.phase,p.residue)
    assert m%p.anchor==0 and (Q+w)**2+(u-z)**2==m+24
    assert Z+F(H,3)<m<m+24<Z+F(2*H,3)
    a0=A+F(36,A)-12
    assert a0+H<min(Z,m-H-1)
    disk=native["disk_count"]
    row=(*rho,*bot)
    assert [disk(row,0,x+H)-disk(row,0,x) for x in (m-H-1,m-H,m-1,m)]==[0,1,1,0]
    weight=native["optional_weight"](Q,u,p.anchor)
    assert weight>0
    return rho,s,m,theta,a0,weight


def check_pair(a,b,pa,pb):
    rho1,s1,*_=a
    rho2,s2,*_=b
    k=diff(rho2,rho1)
    c=diff(pb.top0,pa.top0)
    slope=tuple(6*(pb.sign*y-pa.sign*x) for x,y in zip(pa.direction,pb.direction))
    cap=det(c,slope)
    g=gcd(*k)
    assert cap!=0 and cap%g==0
    direction=tuple(x//g for x in k)
    assert gcd(*direction)==1 and dot(direction,direction)**3>X**2
    assert abs(F(rho2[1],rho2[0])-F(rho1[1],rho1[0]))**5*X>1

    # Exact radial norm and relative integral hyperbola.
    a1=dot(p:=direction,p)
    d=det(rho1,p)
    assert a1*dot(rho2,rho2)==(dot(rho1,p)+g*a1)**2+d*d
    qx=-pow(p[1],-1,abs(p[0]))%abs(p[0])
    qy,rem=divmod(1+p[1]*qx,p[0])
    assert rem==0
    q0=(qx,qy)
    assert det(p,q0)==1
    x=det(rho1,q0)
    y=det(s1,q0)
    E=det(p,s1)
    ell=det(p,diff(s2,s1))
    assert x*E+d*y==3 and gcd(x+g,d)==1
    assert ((x+g)*(E+ell)-3)%abs(d)==0
    assert ell!=0 and det(k,diff(s2,s1))==g*ell
    A1,A2=dot(rho1,rho1),dot(rho2,rho2)
    r1=F(dot(rho1,s1),A1)
    r2=F(dot(rho2,s2),A2)
    assert g*ell==g*d*(r1-r2)+6-3*dot(rho1,rho2)*(F(1,A1)+F(1,A2))


def main():
    f,g0,e=(296866,24705),(11746,295569),(297751,-482114)
    dirs=(mul(mul(f,g0),e),mul(mul(conj(f),g0),e),mul(mul(f,conj(g0)),e))
    D=dot(dirs[0],dirs[0])
    assert all(dot(d,d)==D for d in dirs)
    pencils=[Pencil.make(d,k,sign,phase,r,q)
             for d,k,sign,phase,r,q in zip(
                 dirs,(405,0,432),(1,1,-1),(73,181,181),(0,0,3),(41,61,53))]
    base,period=0,1
    for pencil in pencils:
        q=pencil.anchor
        roots=[n for n in range(q) if pencil.norm(1080*n)%q==0]
        assert len(roots)==2 and q in native["DYAD"]
        base=native["crt"](base,period,roots[0],q)
        period*=q

    Z=X//2
    leading=D*(36+(6*216+2)**2)
    index=native["previous_index"](lambda i:leading*(1080*(base+period*i))**2,Z+H//2)
    t=1080*(base+period*index)
    hits=[hit(p,t,Z) for p in pencils]
    for i,j in ((0,1),(0,2),(1,2)):
        check_pair(hits[i],hits[j],pencils[i],pencils[j])

    h=F(H,X)
    assert [(a[3]-6)//h for a in hits]==[-1,-1,0]
    _,_,m1,_,a1,w1=hits[1]
    _,_,m2,_,a2,w2=hits[2]
    low,high=Z-native["V"]**520,Z+native["V"]**520
    overlap=min(high,m1,m2)-max(low,m1-H,m2-H,a1,a2)
    assert overlap>F(H,2)
    M=native["V"]**100
    assert M**6==X
    positive=2*(M-1)*w1*w2*overlap
    assert positive>0 and -3*positive<0

    def degree_exp(r):
        return max(2*r,F(1,3)+r,F(5,12))
    assert degree_exp(F(11,36))==F(23,36)
    assert (F(1,6)-F(1,9)+degree_exp(F(1,4))-F(2,3))/2==-F(1,72)
    print("exact radial and relative hyperbola identities; native large-primitive transverse rows")
    print("same integer start and both literal endpoint atoms; two phases, true anchors, adverse Brun sign")
    print("adjacent quotient cells with original triangular factor outside the paid radius")
    print("PASS")


if __name__=="__main__":
    main()
