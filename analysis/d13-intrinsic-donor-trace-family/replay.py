#!/usr/bin/env python3
"""Donor-intrinsic lattice for a parameterized D13 trace family."""
from ast import literal_eval
from functools import cache
from hashlib import sha1, sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv

M = 22610
B, g = 3**92378, 3**M
A, S = (B-g)//2,(B+g)//2
C = 13*A
EXP = (20748,45220,13260,184756,15708,20020,12540)
MARKS = (73,1181,29,5501,53,956353,5301533)
INERT = (7,11,19,23,31,101399)

def require(test, reason):
    if not test:
        raise ValueError(reason)

def read(path, sha, blob):
    raw = Path(path).read_bytes()
    require(sha256(raw).hexdigest() == sha and sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == blob,
            "immutable source")
    return raw

def exact(x, y):
    q,r = divmod(x,y)
    require(not r, "literal quotient")
    return q

def ceildiv(x,y):
    return -((-x)//y)

def square(x):
    return x >= 0 and isqrt(x)**2 == x

@cache
def cyclo(n):
    ds = {d for j in range(1,isqrt(n)+1) if n%j == 0 for d in (j,n//j)}
    return exact(3**n-1,prod(cyclo(d) for d in ds if d<n))

def ordinary_norms(a,b,d,t):
    L,T = b-13*a,t-13*d
    require(a*b == A and d*t == S and min(a,b,d,t)>0 and L<0 and T!=0, "directed literal axes")
    require((b+13*a)**2-L*L == 52*A and (t+13*d)**2-T*T == 52*S, "original square differences")
    x,y = exact(3*L+2*T,26),exact(3*T-2*L,26)
    w = (x,y)
    wa,wd,wad = (x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d)
    def signed(v,z):
        return 2*(v[0]*z[0]-v[1]*z[1]),2*(v[0]*z[1]+v[1]*z[0])
    p,q = signed(w,wad),signed(wa,wd)
    U = exact(169*(a*a+d*d)+b*b+t*t,26)
    require(B<U and U*U<=2*B*B+25 and (U%64,U%3)==(27,2) and L*L+T*T==26*(U-B),
            "ordinary height and both heads")
    require(tuple(y-x for x,y in zip(p,q)) == (24*a*d,10*a*d)
            and (sum(x*x for x in p),sum(x*x for x in q)) == (U*U-B*B,U*U-g*g),
            "original 3-2i and both signed Gaussian norms")
    require(all((pow(U,2,p)-pow(3,E,p))%p for p in INERT for E in EXP), "all 42 inert")
    return U

def rounded_root(n, up):
    r = isqrt(n)
    return r+int(up and r*r != n)

def direct_box(product, low, high):
    a = ceildiv(low+rounded_root(low*low+52*product,True),2)
    b = (high+rounded_root(high*high+52*product,False))//2
    def f(v,z):
        return v*v-13*product-z*v
    require(f(a-1,low)<0<=f(a,low) and f(b,high)<=0<f(b+1,high),"direct endpoints and seams")
    return a,b

def clipped(U,a,b,d,t,sign):
    W = isqrt(26*(U-B)-1)
    require(-W <= b-13*a <= -1, "fixed original minus cut")
    lo,hi = (1,W) if sign>0 else (-W,-1)
    b0,b1 = direct_box(A,-W,-1)
    t0,t1 = direct_box(S,lo,hi)
    d0 = ceildiv(rounded_root(hi*hi+52*S,True)-hi,26)
    d1 = (isqrt(lo*lo+52*S)-lo)//26
    def f(v,z):
        return S-13*v*v-z*v
    require(f(d0-1,hi)>0>=f(d0,hi) and f(d1,lo)>=0>f(d1+1,lo),
            "both inverse endpoint seams")
    require(b0<=b<=b1 and t0<=t<=t1 and d0<=d<=d1 and lo<=t-13*d<=hi and d1<2*d0,
            "both fixed directed endpoint cuts")
    require(4*W*W<9*13*S and 7*U<10*B,"signed width estimate")
    return W

def content(U,d,t):
    require(d*t==S and gcd(t,C//g)==1,"literal product and exact t unit")
    W=26*U-169*d*d-t*t
    return W,gcd(W,C),W*W-4*C*C

def adjacent(z,m):
    cap=1<<((m.bit_length()+1)//2)
    a,b,c,d=m,z%m,0,1
    count=0
    while b>cap:
        q,r=divmod(a,b)
        a,b,c,d=b,r,d,c-q*d
        count+=1
    require(a>0 and b>0 and c and d and abs(a*d-b*c)==m
            and (a-c*z)%m==(b-d*z)%m==0,"exact adjacent Euclidean determinant and congruences")
    return ((a,c),(b,d)),count


def hexhash(n):
    return sha256(format(n,"x").encode()).hexdigest()
def load_donor(ax,st):
    row=loads(read(ax,"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
                    "08803af8305d7f7917a19729838fd394c43eda70"))[1]
    stock=[int(v,16)**n for v,n in literal_eval(read(
        st,"5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
        "c8f959b80ef76d16674253bab3a9664d87db6e0a").decode("ascii"))]
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    require(stock[34:37:2]==[F,G] and prod(stock)*g==S and gcd(N,F*G)==gcd(F,G)==1
            and gcd(C//g,S)==1 and gcd(F*G*N,39)==1, "authentic stock and units")
    a=int(row["a_hex"],16)
    b=exact(A,a)
    d=row["q"]*3**row["ell"]*prod(cyclo(i) for i in row["J"])
    t=exact(S,d)
    U=ordinary_norms(a,b,d,t)
    require(U%2**32==337744603 and hexhash(U)==row["expected_U_hex_sha256"]
            and all((v%p==0)==bool((i&j).bit_count()%2) and v!=0 for i,E in enumerate(EXP,1)
                    for j,p in enumerate(MARKS,1) for v in ((pow(U,2,p*p)-pow(3,E,p*p))%(p*p),)),
            "original fixed receiver and 49 exact cells")
    clipped(U,a,b,d,t,1)
    e,k=exact(d,3**21179*F),exact(t,3**1431*G)
    require(e*k==N,"original F quotient")
    r,s=prod(stock[i] for i in (21,25)),prod(stock[i] for i in (11,16))
    e0,k0=exact(e,r)*s,exact(k,s)*r
    tau=1307
    d0,t0=F*e0*3**(M-tau),G*k0*3**tau
    U0=ordinary_norms(a,b,d0,t0)
    require(U0%2**32==4254315355 and U0!=U and e0*k0==N,"actual distinct F donor and its own receiver")
    clipped(U,a,b,d0,t0,1)
    u,v=stock[3],stock[8]*stock[11]
    j=20
    eg,kg=exact(k0,u)*v,exact(e0,v)*u
    taug=M-tau+j
    dg,tg=3**(M-taug)*G*eg,3**taug*F*kg
    ag,bg=exact(a,13339)*12853,exact(b,12853)*13339
    UG=ordinary_norms(ag,bg,dg,tg)
    require(UG%2**32==4014114203 and UG not in (U0,U) and eg*kg==N and taug==21323,
            "literal G negative chamber and own receiver")
    clipped(U,ag,bg,dg,tg,-1)
    r,s=3**j*u,v
    require(gcd(r,s)==1 and r*dg==s*t0 and s*tg==r*d0,"literal changed-core multiplier")
    eo,ko=exact(k,97)*6529,exact(e,6529)*97
    do,to=3**1424*G*eo,3**21186*F*ko
    require(eo*ko==N and do*to==S, "previous authentic trace centre")
    return (U,U0,UG,d0,t0,e0,k0,dg,tg,r,s,tau,taug,
            d,content(U,d,t)[0],content(U,do,to)[0])

def neg_cut(U):
    W=isqrt(26*(U-B)-1)
    lo,hi=-W,-1
    a=ceildiv(rounded_root(hi*hi+52*S,True)-hi,26)
    b=(isqrt(lo*lo+52*S)-lo)//26
    def f(v,T):
        return S-13*v*v-T*v
    require(0<a<=b and f(a-1,hi)>0>=f(a,hi) and f(b,lo)>=0>f(b+1,lo),
            "exact negative T cut and inverse seams")
    return a,b

def main(ax,st):
    U,U0,UG,d0,t0,e,k,dg,tg,r,s,tau,taug,d_old,w1,w2=load_donor(ax,st)
    m=exact(C,g)
    require(all(m%p==0 and m%(p*p)!=0 for p in (37,109)) and
            all(p%i for p in (37,109) for i in range(2,isqrt(p)+1)),
            "fully saturated actual owner primes")
    R0,H0=3**tau*k,3**(M-tau)*e
    R,H=min(R0,52*H0),min(H0,4*R0//13)
    require(r<=R and s<=H and 4*r>13*s and r<52*s and 7*U<10*B and 7*U0<10*B and 7*UG<10*B,
            "physical ratio rectangle")
    dmin,dmax=neg_cut(U)
    require(dmin<=dg<=dmax,"actual opposite-label negative plus chamber")
    inv=pow(d0*d0,-1,m)
    z=169*t0*t0*inv%m
    rows,steps=adjacent(z,m)
    L=1<<4096
    require(L<=R*R and L<=H*H,"seed box inside homogeneous lifting rectangle")
    alpha,beta=H*H*(R*R+H*H),R*R*(R*R+H*H)
    gamma=R*R*H*H
    def measure(a,b,q):
        return alpha*abs(a)+(beta+q*gamma)*abs(b)
    qmax=min(((m-1)//(L*L)-measure(a,b,0))//(gamma*abs(b)) for a,b in rows)
    Q=qmax//2
    require(Q>0 and all(L*L*measure(a,b,qmax)<m for a,b in rows)
            and any(L*L*measure(a,b,qmax+1)>=m for a,b in rows) and 2*Q<m,
            "exact common short-row endpoint and distinct band offsets")
    barrier=(((m-1)//(L**4*alpha))-beta)//gamma
    require(barrier>=qmax and L**4*alpha*(beta+gamma*barrier)<m
            and L**4*alpha*(beta+gamma*(barrier+1))>=m,
            "intrinsic determinant barrier, exact endpoint")
    coverage=L*L*(2*Q+1)
    require(coverage<m,"explicit ambient coverage limit")
    a1,b1=rows[0]
    a2,b2=rows[1]
    det=a1*b2-a2*b1
    require(abs(det)==m,"independent intrinsic rows")
    WG,content_G,disc_G=content(U,dg,tg)
    W0=content(U,d0,t0)[0]
    require(W0%109==WG%109==0 and content_G==436 and not square(content_G) and not square(disc_G),
            "real seed saturated 109 veto at the fixed receiver")
    seed0=r*r,s*s
    seed1=r*r+2*13*4033,s*s
    def centre(f,h):
        require(1<=f<=L and 1<=h<=L and gcd(f,h)==gcd(f*h,m)==1,
                "reduced unit seed in the declared cap")
        require(f*dmin*dmin<=h*t0*t0<=f*dmax*dmax and (f-169*h)%4033==0,
                "actual negative T interval and simultaneous linear address cut")
        x=f*pow(h,-1,m)%m
        w=(26*U-d0*d0*(x+z*pow(x,-1,m)))%m
        require(w%109==0 and (w-W0)%4033==0,
                "centre chart propagated from native donor into both owners")
        return w
    c0,c1=centre(*seed0),centre(*seed1)
    require(c0==WG%m and not square(seed1[0]) and square(seed1[1]),
            "one actual square seed and a distinct nonsquare seed in the same chamber")
    delta=(c1-c0)*inv%m
    require(min(delta,m-delta)>2*Q,"actual seeded band separation control")
    qloc=(1-c0)*pow(d0*d0,-1,4033)%4033
    Wloc=(c0+d0*d0*qloc)%m
    require(0<qloc<=Q and Wloc%4033==1 and
            all((Wloc+sg*2*C)%p==1 for sg in (-1,1) for p in (37,109)),
            "shift passes both exact local signed-square tests")
    offset=(Wloc-WG)%m
    Wphys=WG+(offset if 2*offset<=m else offset-m)
    require(Wphys%m==Wloc and 26*A<Wphys<26*(U-S),
            "same residue has a representative in both strict real signed windows")
    # At the known multiplier q=0 kills both products.  At qloc the same
    # ratio fails both lifted integer equations even though the row tests pass.
    f,h=seed0
    polys=[(h*r*r-f*s*s)*(f*b*r*r-h*a*s*s)+qloc*h*f*b*r*r*s*s for a,b in rows]
    require(all(polys) and all(p%m for p in polys),"shift is not a second mate of the real seed")
    diffs=[(WG-w)*pow(d_old*d_old,-1,m)%m for w in (w1,w2)]
    require(all(min(x,m-x)>2**27284 for x in diffs),"native centre outside both previous F bands")
    print(dumps({"fixed_U_tag":U%2**32,"donor_F_phase":tau,"donor_own_tag":U0%2**32,
                 "G_negative_phase":taug,"G_negative_own_tag":UG%2**32,"modulus_bits":m.bit_length(),
                 "intrinsic_z_sha256":hexhash(z),"row_det_sha256":hexhash(abs(det)),
                 "row_coordinate_bits":[[a.bit_length(),b.bit_length()] for a,b in rows],
                 "euclid_steps":steps,"seed_cap_exponent":4096,
                 "safe_lift_radius_bits":qmax.bit_length(),"safe_lift_radius_sha256":hexhash(qmax),
                 "disjoint_band_radius_bits":Q.bit_length(),"disjoint_band_radius_sha256":hexhash(Q),
                 "per_band_cardinality_sha256":hexhash(2*Q+1),"union_upper_bits":coverage.bit_length(),
                 "method_barrier_bits":barrier.bit_length(),"method_barrier_sha256":hexhash(barrier),
                 "linear_cut_modulus":4033,"linear_cut_squared_ratio":169,
                 "native_ratio":[r,s],"native_fixed_content":content_G,
                 "native_centre_sha256":hexhash(c0),"nonsquare_centre_sha256":hexhash(c1),
                 "real_windows_local_pass_offset":qloc,
                 "fixed_receiver_mates_in_family":0,
                 "new_centre_outside_both_earlier_F_bands":True},
                sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main(*argv[1:])
