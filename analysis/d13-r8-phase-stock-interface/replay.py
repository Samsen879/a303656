#!/usr/bin/env python3
"""Exact q and stock-coefficient interface for R8-02 and R7-02 D13."""
from argparse import ArgumentParser
from functools import cache
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path

PINS = {
    "axes.json":"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "bridge_case.json":"a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6",
    "r8_phase.json":"63638a6f1e4d8b40ddde3676a2f862b4fbadfc8fba492f13459413e094262974",
    "r7_phase.json":"20b46e493dbfb85378a879624939e0fdbf6e52b9ec53710f8454a5a5b74ce6be",
    "r7_retention.json":"357e17c80e1bdf5fa357a98e85e7d63b7f680457e67d794004c46d439e34c5d2",
}

def need(ok, reason):
    if not ok:
        raise ValueError(reason)

def pin(p, expected):
    b=p.read_bytes()
    need(sha256(b).hexdigest()==expected,f"bad input {p.name}")
    return b

def hx(n):
    return sha256(format(n,"x").encode()).hexdigest()

def exact(n,d):
    q,r=divmod(n,d)
    need(r==0,"inexact quotient")
    return q

def ceildiv(a,b):
    return -((-a)//b)

def valuation(n,p):
    need(n!=0,"zero has no finite valuation")
    lo,hi=0,1
    while n%p**hi==0:
        lo,hi=hi,2*hi
    while hi-lo>1:
        mid=(hi+lo)//2
        if n%p**mid==0:
            lo=mid
        else:
            hi=mid
    return lo

@cache
def cyclo(n):
    ds={d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)}
    return exact(3**n-1,prod(cyclo(d) for d in ds if d<n))

def anchor(row,A,S,B,g):
    a=int(row["a_hex"],16)
    b=exact(A,a)
    d=row["q"]*3**row["ell"]*prod(cyclo(j) for j in row["J"])
    t=exact(S,d)
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    x,y=exact(3*L+2*T,26),exact(3*T-2*L,26)
    corners=((x,y),(x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d))
    a0,a1,a2,a3=corners
    def norm(z):
        return sum(c*c for c in z)
    def product(p,q):
        return (2*(p[0]*q[0]-p[1]*q[1]),2*(p[0]*q[1]+p[1]*q[0]))
    U=B+2*norm(a0)
    p,q=product(a0,a3),product(a1,a2)
    need(hx(U)==row["expected_U_hex_sha256"] and
         (U%64,U%3)==(27,2) and B<U<=isqrt(2*B*B+25) and L<0<T<V and
         tuple(2*norm(z) for z in corners)==(U-B,U-g,U+g,U+B) and
         (norm(p),norm(q))==(U*U-B*B,U*U-g*g) and
         tuple(v-u for u,v in zip(p,q,strict=True))==(24*a*d,10*a*d),
         "changed complete receiver")
    for i,v in enumerate((20748,45220,13260,184756,15708,20020,12540),1):
        X=U*U-3**v
        need(all(valuation(X,p)==(i&j).bit_count()%2 for j,p in
                 enumerate((73,1181,29,5501,53,956353,5301533),1)) and
             all(X%p for p in (7,11,19,23,31,101399)),"receiver residue")
    return U,L,M,T,V,d,t,a,b

def bound_t(R,S):
    def le(z):
        w=z*z-13*S
        return w<0 or w*w<=R*z*z
    z=(isqrt(R)+isqrt(R+52*S))//2
    need(le(z) and not le(z+2),"bad endpoint brackets")
    z+=int(le(z+1))
    equality=z*z>=13*S and (z*z-13*S)**2==R*z*z
    return z,z+int(not equality)

def signed_q_intervals(alpha,g,L0,L1):
    def at(L,sign,ceiling):
        n=L*L+alpha
        m=isqrt(n)
        if ceiling and m*m<n:
            m+=1
        return (ceildiv(m+sign*L,g) if ceiling else (m+sign*L)//g)
    short=(at(L0,1,True),at(L1,1,False))
    long=(at(L1,-1,True),at(L0,-1,False))
    need(all(0<a<=b for a,b in (short,long)),"bad q window")
    return short,long

def signed(lohi,eps):
    lo,hi=lohi
    return (lo,hi) if eps==1 else (-hi,-lo)

def exact_lane(interval,a,m):
    lo,hi=interval
    first=lo+(a-lo)%m
    return first,max(0,1+(hi-first)//m)

def least_ternary_width(width):
    # Smallest power of three strictly larger than width.
    K=1
    while 3**K<=width:
        K*=2
    bottom,top=0,K
    while top-bottom>1:
        mid=(top+bottom)//2
        if 3**mid>width:
            top=mid
        else:
            bottom=mid
    return top

def coefficient_lanes(box,scale,kstar,N):
    depth=least_ternary_width(box[1]-box[0])
    modulus=3**depth
    address=kstar*pow(scale,-1,modulus) % modulus
    hits=[(sgn,*exact_lane(box,sgn*address,modulus)) for sgn in (-1,1)]
    need(all(n<=1 for _,_,n in hits),"bad isolated coefficient depth")
    return dict(depth=depth,candidates=[dict(sign=sgn,hash=hx(w),divides_N=N%w==0,
                                            remainder_h=hx(N%w))
                                       for sgn,w,n in hits if n])

def main(data):
    rows,Bc,r8,r7,ret=[loads(data[n]) for n in PINS]
    m=22610
    g,B=3**m,3**92378
    A,S=exact(B-g,2),exact(B+g,2)
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    need(gcd(N,F*G)==gcd(F,G)==gcd(N,39)==1,"wrong original stock")
    anchors=[anchor(row,A,S,B,g) for row in rows]
    U,L,M,T,V,d,t,aa,bb=anchors[0]
    alpha,beta=52*A,26*(U-B)
    a0=exact(alpha,g)
    need((L*L+T*T,M*M-L*L,V*V-T*T)==(beta,alpha,52*S)
         and hx(U)==r8["source_U_hex_sha256"] and U%2**32==r7["receiver"]==1694572635,
         "bad signed anchor")
    caps={row["branch"]:row["necessary_max_remaining_depth"] for row in r8["coverage"]}
    need(caps=={"F":3572,"G":3570} and r7["odd_component_order_divisor"]==11305,
         "changed predecessor phase")
    L0,L1=[int(z,16) for z in Bc["bridge"]]
    t0=bound_t(beta-L0*L0,S)[1]
    t1=bound_t(beta-L1*L1,S)[0]
    cuts=dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)])
    need(L<L0<L1<0 and t<t0<=t1 and cuts==ret["original_cuts"]==r7["original_cuts"],
         "wrong physical interval")
    r=valuation(T,3)
    need(r==valuation(V,3)==valuation(t,3)==3124 and valuation(d,3)==m-r,
         "wrong ternary anchor")
    phase={"F":[tau for tau in (r,m-r) if 0<=tau<=caps["F"]],
           "G":[tau for tau in (r,m-r) if m-caps["G"]<=tau<=m]}
    need(phase=={"F":[3124],"G":[19486]} and m-r==19486,"unexpected phase fibers")

    H0,J0=3**r*G,3**(m-r)*F
    ks,es=exact(t,H0),exact(d,J0)
    K0=13*J0*N
    need(es*ks==N and ks==exact(N,es) and H0*J0*N==S and
         gcd(ks*es,39)==1,"wrong original quotient or common coefficient")
    F_box=(ceildiv(t0,H0),t1//H0)
    G_box=(ceildiv(J0*N,t1),J0*N//t0)
    F_z=F_box
    G_z=tuple(13*v for v in G_box)
    need(0<G_z[0]<=G_z[1]<ks<F_z[0]<=F_z[1],"changed sided coefficient bounds")
    coeff_certs={"F":coefficient_lanes(F_box,1,ks,N),
                 "G":coefficient_lanes(G_box,13,ks,N)}
    need(all(len(c["candidates"])==1 and not c["candidates"][0]["divides_N"]
             for c in coeff_certs.values()),"unresolved high-depth coefficient")
    # The genuine exchanged anchor retains every literal stock identity.
    # Its T is negative, and it fails the directed physical cut.
    t_ex,d_ex=J0*es,H0*ks
    need(t_ex==d and d_ex==t and d_ex*t_ex==S and t_ex-13*d_ex<0 and t_ex<t0,
         "unphysical exchange control")
    dz=(t_ex-13*d_ex)**2-T*T
    z=13*ks
    need(dz*z*z*ks*ks==(z*z-ks*ks)*(H0*H0*z*z*ks*ks-K0*K0)
         and valuation(dz,3)==6249,"wrong exchange coefficient identity")

    norm=lambda v: v if v%3==1 else -v
    qstar=exact(norm(M)-norm(L),g)
    need(valuation(aa,3)==0 and valuation(bb,3)==m and
         qstar==exact(M+L,g)>0 and qstar%3==2 and a0%qstar==0,
         "wrong signed R8 coordinate on the anchor")
    short,long=signed_q_intervals(alpha,g,L0,L1)
    need(short[0]>qstar and valuation(a0,3)==0,"wrong anchor side for q")
    q_height=max(abs(u*u-qstar*qstar) for u in short+long)
    q_height_short=max(abs(u*u-qstar*qstar) for u in short)
    short_signed=tuple(signed(short,s) for s in (1,-1))
    all_signed=short_signed+tuple(signed(long,s) for s in (1,-1))

    zpart=17*3**3124
    W2,Tg,W4,Vg=exact(-L,2),exact(T,116*zpart),exact(M,34),exact(V,38*zpart)
    need(all(hx(x)==ret["good_packets"][k]["hex_sha256"]
             for k,x in zip(("L","T","M","V"),(W2,Tg,W4,Vg),strict=True)),
         "wrong signed packet")
    depth_floor=6249
    C=2**7*17**2*3**depth_floor*19**3
    delta_hi=L*L-L1*L1
    old=isqrt(delta_hi//C)
    D_w=q_height//3**depth_floor
    D_w_short=q_height_short//3**depth_floor
    need(gcd(W2*W4,qstar)==1 and gcd(W2,W4)==1 and
         D_w<old//1839109 and 0<D_w_short<=D_w,"no strict height gain")
    q_prime_power=max(abs(q+qstar) for box in all_signed for q in box)
    q_prime_power=max(q_prime_power,max(abs(q-qstar) for box in all_signed
                                         for q in box)//3**depth_floor)
    need(q_prime_power < D_w,"no gain for a single retained prime power")

    controls=[]
    for j,tau,side,s,p,expected in (("F",4717,"k",23229617,31,[11,29]),
                                    ("G",17895,"e",5410369,37,[2,2])):
        J=F if j=="F" else G
        e,k=(exact(N,s),s) if side=="k" else (s,exact(N,s))
        d0=3**(m-tau)*J*e
        tv=3**tau*(F*G//J)*k
        tp,vp=tv-13*d0,tv+13*d0
        delta=tp*tp-T*T
        l2=beta-tp*tp
        ms=[l2,l2+alpha]
        need(d0*tv==S and k==exact(N,e) and e*k==N and tv>=t0 and tv<=t1
             and L1*L1<=l2<=L0*L0 and tp>0 and vp>tp and
             vp*vp-V*V==delta and [v%p for v in ms]==expected and
             all(isqrt(v)**2!=v for v in ms) and valuation(delta,3)==6248 and
             tau not in phase[j],"genuine boundary/control changed")
        controls.append(dict(stock=j,tau=tau,e_h=hx(e),k_h=hx(k),
                             physical_cuts=True,exact_quotient=True,delta_v3=6248,
                             integer_roots=False))

    def label(I):
        return [dict(bits=i.bit_length(),hash=hx(i)) for i in I]
    return dict(receiver=U%2**32,anchors=[row[0]%2**32 for row in anchors],
                original_cuts=cuts,phase_fibers=phase,r8_depth_caps=caps,
                excluded_delta_depth_at_least={J:2*r+c["depth"]
                                               for J,c in coeff_certs.items()},
                coefficient_boxes={"F_k":label(F_box),"G_e":label(G_box)},
                q_boxes={"short":label(short),"long":label(long)},
                coefficient_depth=coeff_certs,
                retained_W_height=[dict(bits=x.bit_length(),hash=hx(x))
                                   for x in (old,D_w,D_w_short,q_prime_power)],
                retained_W_height_order=["old_product","one_line","synchronized","one_prime_power"],
                exchange=dict(physical_t=False,positive_T=False,exact_quotient=True,delta_v3=6249),
                genuine_stock_controls=controls)

if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    root=cli.parse_args().inputs
    print(dumps(main({n:pin(root/n,h) for n,h in PINS.items()}),
                sort_keys=True,separators=(",",":")))
