from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

fixture=Path(__file__).resolve().parent.parent/"a303656-gap24-log-scale-transfer-audit"/"verify.py"
assert sha256(fixture.read_bytes()).hexdigest()==(
    "0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d"
)
native=run_path(str(fixture))
X,H,V=native["X"],native["H"],native["V"]
R=(659,656)


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def bar(a):
    return a[0],-a[1]


@dataclass(frozen=True)
class Pencil:
    a: int
    direction: tuple
    top0: tuple
    origin0: tuple
    phase: int
    residue: int
    q: int

    @classmethod
    def make(cls,a,h,mark,phase,residue,q):
        M=1080*a
        assert gcd(*h)==1
        assert all((x-a-(a*mark-1)*y)%M==0 for x,y in zip(h,R))
        rhs,mod=divmod(3*a-det(R,h),M)
        assert mod==0
        x=rhs*pow(h[1],-1,abs(h[0]))%abs(h[0])
        y,mod=divmod(h[1]*x-rhs,h[0])
        assert mod==0
        top=R[0]+M*x,R[1]+M*y
        assert det(top,h)==3*a
        s=tuple((x+y)//a for x,y in zip(top,h))
        assert tuple(a*x for x in s)==tuple(x+y for x,y in zip(top,h))
        assert tuple(v%1080 for v in s)==tuple((1+mark*v)%1080 for v in R)
        return cls(a,h,top,s,phase,residue,q)

    def values(self,n):
        t=1080*n
        rho=tuple(x+self.a*t*y for x,y in zip(self.top0,self.direction))
        s=tuple(x+t*y for x,y in zip(self.origin0,self.direction))
        bot=tuple(216*x+2*y for x,y in zip(rho,s))
        return rho,s,bot

    def norm(self,n):
        rho,_,bot=self.values(n)
        return dot(rho,rho)+dot(bot,bot)-12

    def leading(self):
        return (self.a**2+(216*self.a+2)**2)*dot(self.direction,self.direction)*1080**2


def roster(p,n,Z):
    rho,s,bot=p.values(n)
    Q,u=rho
    z,w=bot
    A=dot(rho,rho)
    a0=A+F(36,A)-12
    m=p.norm(n)
    theta=F(dot(rho,s),dot(s,s))
    assert p.q in native["DYAD"] and m%p.q==0
    assert (m%216,m%5)==(p.phase,p.residue)
    assert (Q%1080,u%1080)==R and 0<u<Q and X//10**6<A<X//1000
    assert det(rho,s)==3 and det(rho,bot)==6 and gcd(*rho)==gcd(*s)==1
    assert 2*abs(dot(rho,s))<A and dot(s,s)>X//10**8
    assert (Q+w)**2+(u-z)**2==m+24 and Z<m<m+24<=Z+H
    disk=native["disk_count"]
    assert a0+H<m-H-1
    assert [disk((*rho,*bot),0,T+H)-disk((*rho,*bot),0,T)
            for T in (m-H-1,m-H,m-1,m)]==[0,1,1,0]
    wq=native["optional_weight"](Q,u,p.q)
    assert wq>0
    return rho,s,m,theta,wq,a0


def physical_overlap(a,b,J):
    U,V=J
    return max(0,min(V,a[2],b[2])-max(U,a[2]-H,b[2]-H,a[5]+H,b[5]+H))


def relative_T(source,target):
    return det(diff(target[0],source[0]),diff(target[1],source[1]))


def pair_geometry(a,b):
    k=diff(a[0],b[0])
    g=gcd(*k)
    p=tuple(x//g for x in k)
    assert dot(p,p)**3>X**2
    assert abs(F(a[0][1],a[0][0])-F(b[0][1],b[0][0]))**5*X>1


def fixed_trace_control(Z,J):
    f,g,e=(2603746,206145),(16469267997557746,2239820447519889),(297751,114046)
    directions=(mul(mul(f,g),e),mul(mul(bar(f),g),e),mul(mul(f,bar(g)),e))
    pencils=[Pencil.make(6,h,k,phase,r,q) for h,k,phase,r,q in
             zip(directions,(405,0,432),(73,181,181),(0,0,3),(41,53,61))]
    pair_constants=[det(diff(p.top0,pencils[0].top0),diff(p.direction,directions[0]))//6
                    for p in pencils[1:]]
    for p,value in zip(pencils[1:],pair_constants):
        assert 6*value==det(diff(p.top0,pencils[0].top0),diff(p.direction,directions[0]))
    c2,c3=(1080*det(directions[0],h) for h in directions[1:])
    G=gcd(c2,c3)
    delta=pair_constants[1]-pair_constants[0]
    assert delta%G==0
    v=(delta//G)*pow(c2//G,-1,abs(c3//G))%abs(c3//G)
    w,rem=divmod(c2*v-delta,c3)
    assert rem==0 and c2*v-c3*w==delta
    offsets=(0,v,w)
    base,period=0,1
    for p,offset in zip(pencils,offsets):
        roots=[n for n in range(p.q) if p.norm(n+offset)%p.q==0]
        assert roots
        base=native["crt"](base,period,roots[0],p.q)
        period*=p.q
    assert len({p.leading() for p in pencils})==1
    leading=pencils[0].leading()
    index=native["previous_index"](lambda i:leading*(base+period*i)**2,Z+H//2)
    n=base+period*index
    source,left,right=[roster(p,n+offset,Z) for p,offset in zip(pencils,offsets)]
    base_tops=[p.values(offset)[0] for p,offset in zip(pencils,offsets)]
    for i,k in ((0,1),(0,2),(1,2)):
        constant_det=det(diff(base_tops[k],base_tops[i]),diff(directions[k],directions[i]))
        assert constant_det
        a,b=(source,left,right)[i],(source,left,right)[k]
        assert constant_det%gcd(*diff(a[0],b[0]))==0
        pair_geometry(a,b)
    T=relative_T(source,left)
    assert T and T%1080==0 and T==relative_T(source,right)
    step=abs(det(source[0],diff(left[0],right[0])))
    assert step*10**8>X
    grid=(left[3]+right[3])/2
    h=F(H,X)
    cells=[(r[3]-grid)//h for r in (left,right)]
    assert sorted(cells)==[-1,0]
    assert physical_overlap(left,right,J)>F(3*H,4)
    M=V**100
    kernel=(M-1)*physical_overlap(left,right,J)
    actual=-3*left[4]*right[4]*kernel
    reciprocal=-3*left[4]*right[4]*F(M*H,1+step)
    assert actual<reciprocal<0 and actual/reciprocal>F(X,10**9)
    assert actual==-3*right[4]*left[4]*kernel  # orientation reversal has the same sign


def native_near_center(p,sign,Z,parity=None):
    roots=[n for n in range(p.q) if p.norm(sign*n)%p.q==0]
    assert roots
    base,step=roots[0],p.q
    if parity is not None:
        base=native["crt"](base,step,parity,2)
        step*=2
    index=native["previous_index"](lambda i:p.leading()*(base+step*i)**2,Z+H//2)
    return roster(p,sign*(base+step*index),Z)


def parity_control(Z,J):
    source_p=Pencil.make(7,(227093,52271),405,73,0,41)
    left_p=Pencil.make(7,(1145447779244,609221869055),432,181,3,53)
    right_p=Pencil.make(7,(-1002126712756,-823980553345),432,181,3,61)
    assert dot(left_p.direction,left_p.direction)==dot(right_p.direction,right_p.direction)
    source=native_near_center(source_p,1,Z)
    left=native_near_center(left_p,1,Z)
    # Right direction's second coordinate is odd. Choose the parity that
    # makes the actual top difference divided by 1080 odd in that coordinate.
    assert right_p.direction[1]%2==1
    rhs=1+(left[0][1]-right_p.top0[1])//1080
    right=native_near_center(right_p,-1,Z,rhs%2)
    for a,b in ((source,left),(source,right),(left,right)):
        pair_geometry(a,b)
    assert all((x-y)%1080==0 for x,y in zip(right[1],left[1]))
    A2,rem=divmod(right[0][1]-left[0][1],1080)
    assert rem==0 and A2%2==1
    Tdiff=relative_T(source,right)-relative_T(source,left)
    assert Tdiff%2160==1080
    h=F(H,X)
    assert [(a[3]-7)//h for a in (source,left,right)]==[-1,-1,0]
    overlap=physical_overlap(left,right,J)
    assert overlap>F(H,2)
    assert 9*left[4]*right[4]*(V**100-1)*overlap>0


def main():
    Z=X//2
    J=(Z-V**520,Z+V**520)
    fixed_trace_control(Z,J)
    parity_control(Z,J)
    print("one nonzero T: macro oriented step and full original overlap, both signed orientations")
    print("adjacent-cell adverse pair: original phase-73 equal-trace block excluded by parity")
    print("both integer endpoint atoms, real same start, transverse large primitive steps and genuine Brun weights")
    print("PASS")


if __name__=="__main__":
    main()
