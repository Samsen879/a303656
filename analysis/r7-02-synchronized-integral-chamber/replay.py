#!/usr/bin/env python3
"""One exact replay of the R7-02 height, subgroup and endpoint interface."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path

PINS = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "bridge_case.json": "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
}
TAGS = [1694572635, 337744603]
MARKS = (73,1181,29,5501,53,956353,5301533)
POWERS = (20748,45220,13260,184756,15708,20020,12540)
INERT = (7,11,19,23,31,101399)
ELL = (3,5,7,11,13,17,19,23,29,31)


def require(ok, why):
    if not ok:
        raise ValueError(why)


def canonical(value):
    return dumps(value, sort_keys=True, separators=(",", ":")) + "\n"


def hx(n):
    return sha256(format(n,"x").encode()).hexdigest()


def exact(a,b):
    q,r = divmod(a,b)
    require(r == 0, "nonintegral original quotient")
    return q


def ord3(a):
    v = 0
    while a%3 == 0:
        require(a != 0, "zero 3-adic read")
        a //= 3
        v += 1
    return v


@cache
def cyclo(n):
    divs = {j for j in range(1,isqrt(n)+1) if n%j == 0}
    divs |= {n//j for j in divs}
    return exact(3**n-1, prod(cyclo(j) for j in sorted(divs-{n})))


def gaussian(a,b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def norm(a):
    return sum(x*x for x in a)


def reconstruct(row,B,g,A,S,H,F):
    a = int(row["a_hex"],16)
    d = row["q"]*3**row["ell"]*prod(cyclo(j) for j in row["J"])
    b,t = exact(A,a),exact(S,d)
    L,T,M,V = b-13*a,t-13*d,b+13*a,t+13*d
    u,v = exact(3*L+2*T,26),exact(3*T-2*L,26)
    corners = (u,v),(u+3*a,v-2*a),(u+2*d,v+3*d),(u+3*a+2*d,v-2*a+3*d)
    U = B+2*norm(corners[0])
    minus = tuple(2*x for x in gaussian(corners[0],corners[3]))
    plus = tuple(2*x for x in gaussian(corners[1],corners[2]))
    require(hx(U) == row["expected_U_hex_sha256"] and B < U <= isqrt(2*B*B+25)
            and (U%64,U%3) == (27,2) and min(a,b,d,t) > 0 and L < 0 < T < V
            and tuple(2*norm(z) for z in corners) == (U-B,U-g,U+g,U+B)
            and (norm(minus),norm(plus)) == (U*U-B*B,U*U-g*g)
            and tuple(y-x for x,y in zip(minus,plus,strict=True)) == (24*a*d,10*a*d)
            and (T-5*L)%13 == 0, "anchor coordinates, norm, orientation, heads or height")
    for i,n in enumerate(POWERS,1):
        for j,p in enumerate(MARKS,1):
            r = (U*U-pow(3,n,p*p))%(p*p)
            require(r != 0 and (r%p == 0) == bool((i&j).bit_count()%2), "exact marker")
        require(all((U*U-pow(3,n,p))%p for p in INERT), "inert condition")
    j, tau = gcd(d,H),ord3(t)
    e,k = exact(d,3**(22610-tau)*j),exact(t,3**tau*(H//j))
    require(j == F and e*k == exact(S,g*H), "anchor source stock")
    return U,(L,T,M,V),(a,b,d,t),tau


def sign(z):
    return (z>0)-(z<0)


def tbound(rad,S):
    # Locate sqrt(rad)/2 + sqrt(rad+52*S)/2, then check both neighbors
    # without subtracting very close floating point numbers.
    def comp(t):
        w = t*t-13*S
        return -1 if w < 0 else sign(w*w-rad*t*t)
    base = (isqrt(rad)+isqrt(rad+52*S))//2
    require(comp(base) <= 0 < comp(base+2), "short exact t bracket")
    lo = base + (comp(base+1) <= 0)
    hi = lo + (comp(lo) != 0)
    require(comp(lo)<=0<comp(lo+1) and comp(hi-1)<0<=comp(hi),
            "directed t endpoint")
    return lo,hi,lo==hi


def xcut(u,v,a):
    # Return floor and ceiling of (2u-sqrt(4u(u+a*v)))/v.
    D = 4*u*(u+a*v)
    s = isqrt(D)
    h,r = divmod(s-2*u,v)
    jceil = h + (s*s != D or r != 0)
    lo,hi = -jceil,-h
    def compare(X):
        if X <= -a:
            return 1
        if X >= 0:
            return -1
        return sign(v*X*X-4*u*(X+a))
    require(compare(lo)>=0>compare(lo+1) and compare(hi-1)>0>=compare(hi),
            "wrong rational X rounding or seam")
    return lo,hi


def bridge(L0,L1,al,be,S,anchor,ref,exact_counts):
    L,T,M,V = anchor[1]
    a,b,d,t = anchor[2]
    require(L < L0 < L1 < 0 and 0 < L1*L1 < L0*L0 < be and M > 0,
            "original signed L endpoints")
    T0sq,T1sq = be-L0*L0,be-L1*L1
    _,t0,t0_equal = tbound(T0sq,S)
    t1,_,t1_equal = tbound(T1sq,S)
    require(t < t0 < t1 and t0*t0 > 13*S, "original signed t endpoints")
    XL = xcut(L0*L0,1,al)[1]
    XH = xcut(L1*L1,1,al)[0]
    Xminus = 2*L*(M+L)
    require(-al < Xminus < XL <= XH < 0, "genuine genus-two sign or L image")
    require([hx(XL),hx(XH)] == ref["X"] and [hx(t0),hx(t1)] == ref["t"],
            "old endpoint digests differ")

    # New replay of the necessary X interval cut by the rounded t window.
    points = [(be*q*q-(q*q-13*S)**2,q*q) for q in (t0,t1)]
    require(0 < points[1][0] < be*points[1][1] and
            0 < points[0][0] < be*points[0][1], "t-window x outside real chamber")
    nlo = xcut(*points[0],al)[1]
    nhi = xcut(*points[1],al)[0]
    require(XL <= nlo <= nhi <= XH, "t-cut does not nest")
    removed = [nlo-XL,XH-nhi]
    receipt = dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)],X=[hx(XL),hx(XH)],
        X_after_rounded_t=[hx(nlo),hx(nhi)],
        X_removed_bits=[v.bit_length() for v in removed],
        X_removed_hex_sha256=[hx(v) for v in removed],
        real_t_is_integer_at_ends=[t0_equal,t1_equal],
        adjacent_endpoint_controls=True,anchor_below_L_t_and_X=True)
    if exact_counts:
        receipt["X_removed_hex"] = [format(v,"x") for v in removed]
    return (t0,t1),receipt


def primitive(n,d):
    g = gcd(n,d)
    if d < 0:
        g = -g
    return n//g,d//g


def curves(al,be,ga,L,T,M,V):
    x = L*L
    return [(al,be,-x,1,L*T*M,1),(ga-be,be,-T*T,1,L*T*V,1),
            (al,ga,-x,1,L*M*V,1),(ga-be,al+be,-T*T,1,M*T*V,1),
            (al*(ga-be),be*(al+ga),al*be*V*V,x,al*be*ga*L*T*M*V,x*x)]


def height_rows(curve_rows,al,be,ga,old):
    result = []
    for i,((a,b,u0,v0,y,w),(bits,nh,dh)) in enumerate(zip(curve_rows,old,strict=True),1):
        u,v = primitive(u0,v0)
        require(w > 0 and y*y*v**3 == w*w*u*(u-a*v)*(u+b*v), "literal anchor ordinate")
        # Tangent slope with the original ordinate, then x(2P) in homogeneous form.
        derivative = 3*u*u+2*(b-a)*u*v-a*b*v*v
        cubic4 = 4*u*(u-a*v)*(u+b*v)
        f = derivative*derivative-((b-a)*v+2*u)*cubic4
        g = v*cubic4
        U,V = primitive(f,g)
        require((max(abs(U),V).bit_length(),hx(U),hx(V)) == (bits,nh,dh),
                "tangent duplication disagrees with the pinned x-only result")
        c = max(a,b)
        cap = c if i < 5 else al*be*ga
        require(c >= be and (i < 5 or (c == a and c*be < cap)), "height envelope")
        lower = 3*(bits-1)-(c**4*(a+b)**2).bit_length()
        upper = 3*cap.bit_length()+4
        k = 9*lower-4*upper
        require(lower > 0 and k > 0, "full affine integer height gap")
        dc = None
        if i in (2,4):
            ch = 3*(4*al*c).bit_length()+4
            dc = 9*lower-4*ch
            require(dc > 0, "genus-two chamber height gap")
        result.append([i,bits,lower,upper,k,dc])
    require([r[-1] for r in result if r[-1] is not None] == [3857048,3856901],
            "wrong physical chamber gaps")
    return result


def leg(z,p):
    z %= p
    if not z:
        return 0
    v = pow(z,(p-1)//2,p)
    require(v in (1,p-1), "Euler value not at a prime")
    return 1 if v == 1 else -1


@cache
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def finite_elliptic(rows,odd,ref):
    @cache
    def local(i,p):
        a,b,u,v,y,w = rows[i-1]
        a,b = a%p,b%p
        require(prime(p) and p>2 and a*b*(a+b)%p, "bad elliptic reduction")
        hist = Counter(t*t%p for t in range(p))
        order = 1+sum(hist[x*(x-a)*(x+b)%p] for x in range(p))
        pn = (u*pow(v,-1,p)%p,y*pow(w,-1,p)%p) if gcd(v*w,p)==1 else None
        if pn is not None:
            X,Y=pn
            require((Y*Y-X*(X-a)*(X+b))%p == 0,"wrong reduction of the anchor")
        return a%p,b%p,order,pn

    def add(P,Q,a,b,p):
        if P is None: return Q
        if Q is None: return P
        x,y = P
        u,v = Q
        if x == u and (y+v)%p == 0: return None
        s = ((v-y)*pow(u-x,-1,p) if x != u
             else (3*x*x+2*(b-a)*x-a*b)*pow(2*y,-1,p))%p
        z = (s*s-(b-a)-x-u)%p
        return z,(s*(x-z)-y)%p

    def mul(n,Q,a,b,p):
        P = None
        while n:
            if n&1: P = add(P,Q,a,b,p)
            Q = add(Q,Q,a,b,p)
            n //= 2
        return P

    for i,counts in enumerate(ref,1):
        ((p,n),(r,m)) = counts
        require(local(i,p)[2] == n and local(i,r)[2] == m and gcd(n,m) == 4
                and m%p and n%r, "full elliptic torsion bound")
        a,b,u,v,_,_ = rows[i-1]
        # Translation checks use the same rational variable, in the shifted model.
        x0 = (-a*b*v,u)
        xa = (a*(u+b*v),u-a*v)
        xb = (b*(a*v-u),u+b*v)
        if i < 5:
            p0 = (47,47,11,11)[i-1]
            require(u < 0 and sign(xa[0])*sign(xa[1]) < 0 and leg(b,p0) == -1
                    and (x0[0]+b*x0[1])*u == b*(u-a*v)*x0[1]
                    and xb[0] == -b*(u-a*v), "P+T cannot be a double")
        else:
            require(u > a*v and x0[0] < 0 and xb[0] < 0
                    and leg((u-a*v)*pow(v,-1,11),11) == -1
                    and leg(xa[0]*pow(xa[1],-1,11),11) == -1,
                    "fifth translated nonresidue")
    require(len(odd) == 50 and {(i,l) for i,l,*_ in odd} ==
            {(i,l) for i in range(1,6) for l in ELL}, "missing finite saturation cell")
    for i,l,p,n,P,R in odd:
        a,b,m,base = local(i,p)
        # Transform the inherited unshifted model controls (E2, E4, E5).
        # The shift is inferred by comparing the x-coordinate modulo p.
        require(m == n and n%l == 0 and base is not None and base[1] == P[1],
                "wrong odd-prime receiver point")
        if i in (2,4):
            shift = rows[1][1]%p
        elif i == 5:
            # X_shifted = X_unshifted-alpha*beta.
            shift = rows[0][0]*rows[1][1]%p
        else:
            shift = 0
        require(((P[0]-shift)%p,P[1]) == base, "wrong odd-prime model shift")
        witness = ((R[0]-shift)%p,R[1])
        require(mul(n//l,base,a,b,p) == witness and
                mul(l,witness,a,b,p) is None, "finite odd-prime witness")
    return 50


def quadratic(x,r,a):
    return x*x-4*r*x-4*r*a


def jacobian(al,be,ga,anchors,ref):
    def qf(x):
        return (x+al)*quadratic(x,be,al)*quadratic(x,ga,al)
    model = []
    for ll in (anchors[0],-anchors[0]):
        _,T,M,V = anchors
        W = M+ll
        X,Y = 2*ll*W,4*W**3*T*V
        require(W>0 and X+al==W*W and Y*Y==qf(X) and
                X*X==4*(X+al)*ll*ll and X*Y==8*(X+al)**2*ll*T*V and
                (X+2*al)*Y==8*(X+al)**2*M*T*V, "monic map and two pushforwards")
        model.append((X,Y))
    (Xm,Ym),(Xp,Yp) = model
    require(Xm<0<Xp, "physical branch signs")
    require((Xm+al)*Xp == -al*Xm and (Xm+al)**3*Yp == al**3*Ym,
            "bielliptic involution on actual pair")
    require(qf(-al)==0 and qf(10)%23==1 and leg(10+al,23)==-1,
            "branch and genuine local lift countercontrols")

    def roots(p):
        a,b,c = al%p,be%p,ga%p
        require(prime(p) and a*b*c*(a+b)*(a+c)*(c-b)%p,
                "bad quintic reduction")
        return [(-a)%p], [x for x in range(p) if quadratic(x,b,a)%p==0], [
            x for x in range(p) if quadratic(x,c,a)%p==0]

    def J(p):
        roots(p)
        a,b,c = al%p,be%p,ga%p
        ns = next(x for x in range(2,p) if leg(x,p)==-1)
        def norm(m,n): return (m*m-ns*n*n)%p
        # Norm is multiplicative, so no extension-field multiplication table.
        s1 = 0
        s2 = 0
        for x in range(p):
            s1 += leg((x+a)*quadratic(x,b,a)*quadratic(x,c,a),p)
            for y in range(p):
                z = x*x+ns*y*y
                nb = norm(z-4*b*(x+a),2*y*(x-2*b))
                nc = norm(z-4*c*(x+a),2*y*(x-2*c))
                s2 += leg(norm(x+a,y)*nb*nc,p)
        N1,N2 = p+1+s1,p*p+1+s2
        return [p,N1,N2,exact(N1*N1+N2,2)-p]
    reduced = [J(p) for p in (11,23,127)]
    require(reduced == ref and [len(x) for x in roots(11)] == [1,0,0] and
            [len(x) for x in roots(127)] == [1,2,2] and
            gcd(reduced[1][-1],reduced[2][-1]) == 16 and
            reduced[2][-1]%32 == 16 and reduced[1][-1]%127 and reduced[2][-1]%23,
            "wrong rational Jacobian torsion certificate")
    matrix = []
    for p in (79,127):
        linear,beta,gamma = roots(p)
        require([len(linear),len(beta),len(gamma)] == [1,2,2], "needed five roots")
        B = linear[0]
        R = linear+beta+gamma
        def character(e,j):
            z = e-j if e != j else prod(e-k for k in R if k != e)
            return leg(z,p)
        rr = []
        for e in R:
            chi = [leg(Xm-e,p),leg(Xp-e,p),character(B,e),
                   prod(character(b,e) for b in beta)]
            require(0 not in chi,"branch value hidden by zero")
            rr.append(sum(int(s<0)<<i for i,s in enumerate(chi)))
        matrix.append(rr)
    kernels = [[m for m in range(1,16) if all((m&r).bit_count()%2==0 for r in rr)] for rr in matrix]
    require(kernels == [[12],[11]] and not set(kernels[0])&set(kernels[1]),
            "stacked 2-saturation rank deficit")
    return dict(torsion_order=4,reductions=reduced,nonzero_two_kernels=kernels,
                anchor_X=[hx(z[0]) for z in model])


def stock_controls(A,S,F,G,N,be,lo,hi):
    controls = []
    for J,tau,role,u,p,rr in ((F,4717,"k",23229617,31,(11,29)),
                              (F,4717,"k",23542177,11,(2,7)),
                              (G,17895,"e",5410369,37,(2,2))):
        e,k = (exact(N,u),u) if role == "k" else (u,exact(N,u))
        H = F*G
        d,t = 3**(22610-tau)*J*e,3**tau*(H//J)*k
        T,V = t-13*d,t+13*d
        low = be-T*T
        high = low+52*A
        require(e*k==N and d*t==S and gcd(d,H)==J and lo<=t<=hi and 0<T<V
                and ord3(t)==tau and ord3(T)==min(tau,22610-tau)
                and V*V-T*T==52*S and exact(V-T,26)==d and exact(V+T,2)==t
                and 0<low<high
                and (low%p,high%p)==rr and all(leg(z,p)==-1 for z in rr)
                and all(isqrt(z)**2<z<(isqrt(z)+1)**2 for z in (low,high)),
                "real S-axis failed native height, ownership, phase or square adverse")
        controls.append([34 if J==F else 36,tau,role,u,p,list(rr),[False,False]])
    return controls


def run(path,exact_counts=False):
    raw = {n:(path/n).read_bytes() for n in PINS}
    require(all(sha256(b).hexdigest()==PINS[n] for n,b in raw.items()),"wrong inputs")
    ref = loads((path/"certificate.json").read_bytes())
    main,g = 3**92378,3**22610
    A,S = exact(main-g,2),exact(main+g,2)
    stock = [int(p,16)**e for p,e in literal_eval(raw["compact_stock.txt"].decode())]
    F,G = stock[34],stock[36]
    H,N = F*G,exact(S,g*F*G)
    require(prod(stock)*g==S and F==cyclo(15504) and
            G*5302369==cyclo(139536) and gcd(H,N)==gcd(F,G)==1,"stock ownership")
    ans = [reconstruct(row,main,g,A,S,H,F) for row in loads(raw["axes.json"])]
    require([U%2**32 for U,*_ in ans] == TAGS and [a[-1] for a in ans] == [3124,1431],
            "wrong anchor tags or phases")
    U,roots,_,_ = ans[0]
    L,T,M,V = roots
    al,be,ga = 52*A,26*(U-main),26*(U-main)+52*S
    require(L*L+T*T==be and M*M-L*L==al and V*V-T*T==ga-be and
            al%25==15 and (ga-be)%169==130,"native curve equations and branches")
    L0,L1 = (int(z,16) for z in loads(raw["bridge_case.json"])["bridge"])
    require(ans[1][1][0] > L1,"secondary anchor control")
    (t0,t1),endpoints = bridge(L0,L1,al,be,S,ans[0],ref,exact_counts)
    rows = curves(al,be,ga,L,T,M,V)
    heights = height_rows(rows,al,be,ga,ref["doubling"])
    odds = finite_elliptic(rows,ref["odd"],ref["E_torsion"])
    dstar = jacobian(al,be,ga,roots,ref["J_torsion"])
    for signs in product((-1,1),repeat=4):
        l,t,m,v = [z*s for z,s in zip(roots,signs,strict=True)]
        require(l*l+t*t==be and m*m-l*l==al and v*v-t*t==ga-be and
                l*l==L*L>L0*L0,"sign orbit control")
    return dict(receiver=U%2**32,receiver_digest=hx(U),anchors=TAGS,
                anchor_checks=["signed norms","ordinary height","both heads","49 valuations","42 inert"],
                affine_orbit_size=16, endpoints=endpoints,height=heights,
                odd_saturation_cells=odds,genus2=dstar,
                stock_negative_controls=stock_controls(A,S,F,G,N,be,t0,t1))


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("fixtures",nargs="?",type=Path,
                     default=Path(__file__).parent/"fixed_inputs")
    cli.add_argument("--exact-counts",action="store_true")
    args = cli.parse_args()
    print(canonical(run(args.fixtures,args.exact_counts)),end="")
