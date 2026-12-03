from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

root=Path(__file__).resolve().parent.parent

def load(folder,digest):
    path=root/folder/"verify.py"
    assert sha256(path.read_bytes()).hexdigest()==digest
    return run_path(str(path))

fixed=load("a303656-gap24-macroscopic-quotient-packing",
           "dcddf5174d4e9352c2161367244ea30f95c847c80e4a9d786c1c6186566b25eb")
growing=load("a303656-gap24-transverse-displacement-jacobian",
             "b6c0c0f7ce80b320048404268947dce7f1283d40d9e7c11a74a3797a8c809bb1")
native=fixed["native"]
X,H=fixed["X"],fixed["H"]
dot,det=fixed["dot"],fixed["det"]
mul,conj=fixed["gaussian_product"],fixed["conj"]


def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))


def rationalslope(r,bound):
    """Last continued-fraction convergent with denominator at most bound."""
    n,d=r.numerator,r.denominator
    p0,q0,p1,q1=0,1,1,0
    while d:
        a,rem=divmod(n,d)
        p,q=a*p1+p0,a*q1+q0
        if q>bound:
            break
        p0,q0,p1,q1=p1,q1,p,q
        n,d=d,rem
    assert 1<=q1<=bound and abs(q1*r-p1)<=F(1,bound)
    return p1,q1


def pair_data(a,b):
    top,origin,_,_=a
    other,s2,_,_=b
    k,h=diff(other,top),diff(s2,origin)
    g=gcd(*k)
    p=tuple(x//g for x in k)
    D=det(top,p)
    E=det(p,origin)
    ell=det(p,h)
    return g,p,D,E,ell


def compressed(a,b):
    top,origin,_,_=a
    other,s2,_,_=b
    theta1=F(dot(top,origin),dot(origin,origin))
    theta2=F(dot(other,s2),dot(s2,s2))
    assert abs(theta2-theta1)<F(H,X)
    g,p,d,E,ell=pair_data(a,b)
    assert g%1080==0 and ell!=0
    assert dot(p,p)**3>X**2
    assert abs(F(other[1],other[0])-F(top[1],top[0]))**5*X>1
    assert tuple(3*x for x in p)==tuple(E*x+d*y for x,y in zip(top,origin))
    assert (g*E*(E+ell)+3*ell)%abs(d)==0

    # Recover x in the exact original modular hyperbola.
    qx=-pow(p[1],-1,abs(p[0]))%abs(p[0])
    qy,rem=divmod(1+p[1]*qx,p[0])
    assert rem==0
    q0=(qx,qy)
    assert det(p,q0)==1
    x=det(top,q0)
    assert (x*E-3)%abs(d)==0 and ((x+g)*(E+ell)-3)%abs(d)==0

    r=F(dot(top,origin),dot(top,top))
    bound=isqrt(g*abs(d))
    u,v=rationalslope(r,bound)
    z=v*E+u*d
    assert abs(z)*g<=12*bound
    value=g*z*(z+v*ell)+3*v*v*ell
    T=g*ell
    disc=T*(T-12)
    assert value!=0 and value%abs(d)==0 and (z-u*d)//v==E
    assert T%1080==0 and (disc<0 or isqrt(disc)**2!=disc)

    # A non-unit rescaling need not preserve sufficiency. Keep the actual top
    # and deliberately test an incorrect ell, never using this as a native row.
    wrong=ell+1
    assert (g*E*(E+wrong)+3*wrong)%abs(d)!=0
    multiplier=abs(d)
    lifted=multiplier*E
    assert (g*lifted*(lifted+multiplier*wrong)+3*multiplier**2*wrong)%abs(d)==0
    return T


def exact_parameters(pencils,Z,D):
    base,period=0,1
    for pencil in pencils:
        q=pencil.anchor
        assert q in native["DYAD"]
        roots=[i for i in range(q) if pencil.norm(1080*i)%q==0]
        assert roots
        base=native["crt"](base,period,roots[0],q)
        period*=q
    coefficient=fixed["C1"]*D
    index=native["previous_index"](lambda i:coefficient*(1080*(base+period*i))**2,
                                    Z+H//2)
    return 1080*(base+period*index)


def fixed_case(Z):
    g1,g2,h0=(296866,24705),(303346,42849),(297751,114046)
    dirs=[mul(mul(g1,g2),h0),mul(mul(conj(g1),g2),h0),mul(mul(g1,conj(g2)),h0)]
    D=dot(dirs[0],dirs[0])
    assert all(dot(d,d)==D for d in dirs)
    ps=[fixed["Pencil"].make(d,k,phase,r,q)
        for d,k,phase,r,q in zip(dirs,(405,0,432),(73,181,181),(0,0,3),(41,61,53))]
    t=exact_parameters(ps,Z,D)
    rows=[]
    for p in ps:
        s,rho,bot=p.vectors(t)
        w=fixed["hit_controls"](p,t,Z)
        assert native["disk_count"]((*rho,*bot),0,Z+H)-native["disk_count"]((*rho,*bot),0,Z)==1
        rows.append((rho,s,p.norm(t),w))
    values=set()
    for i,j in ((0,1),(0,2),(1,2)):
        T=compressed(rows[i],rows[j])
        # Constant even though the original displacement grows like sqrt(X).
        assert T==F(det(diff(ps[j].rho0,ps[i].rho0),diff(dirs[j],dirs[i])),6)
        assert abs(T)**12<X
        values.add(T)
    assert rows[0][3]*rows[1][3]>0>-3*rows[0][3]*rows[2][3]
    return values


def growing_case(Z,fixed_values):
    f,g,e=(296866,24705),(11746,295569),(297751,-482114)
    dirs=[mul(mul(f,g),e),mul(mul(conj(f),g),e),mul(mul(f,conj(g)),e)]
    D=dot(dirs[0],dirs[0])
    ps=[growing["Pencil"].make(d,k,sign,phase,r,q)
        for d,k,sign,phase,r,q in zip(dirs,(405,0,432),(1,1,-1),
                                      (73,181,181),(0,0,3),(41,61,53))]
    t=exact_parameters(ps,Z,D)
    checked=[growing["hit"](p,t,Z) for p in ps]
    rows=[(row[0],row[1],row[2],row[5]) for row in checked]
    for i in (0,1):
        T=compressed(rows[i],rows[2])
        def at(u):
            r1,s1,_=ps[i].vectors(u)
            r2,s2,_=ps[2].vectors(u)
            return det(diff(r2,r1),diff(s2,s1))
        intercept=at(0)
        slope=at(1)-intercept
        assert slope and T==intercept+t*slope and at(2)==intercept+2*slope
        assert T not in fixed_values and abs(T)**3>X
    assert rows[1][3]>0>-3*rows[2][3]


def main():
    exceptional=[T for T in range(-40,41)
                 if T*(T-12)>=0 and isqrt(T*(T-12))**2==T*(T-12)]
    assert exceptional==[-4,0,12,16]
    assert all(T%1080!=0 for T in exceptional if T)
    Z=X//2
    fixed_values=fixed_case(Z)
    growing_case(Z,fixed_values)
    print("native skew projection and nonzero divisor polynomial on large primitive displacements")
    print("constant and growing determinants at the same original integer window, true split anchors")
    print("two phases, original positive and adverse Brun weights, literal entry and exit atoms")
    print("PASS")


if __name__=="__main__":
    main()
