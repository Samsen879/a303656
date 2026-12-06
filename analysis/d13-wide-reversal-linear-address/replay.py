#!/usr/bin/env python3
"""Factorization-free address bound for arbitrary D13 reversal cores."""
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

def geometry(U, t, owner_e, owner_k, phase, sign, D, N):
    """True plus interval, rectangle, and sharp elementary occupancy bound."""
    W=isqrt(26*(U-B)-1)
    lo,hi=(1,W) if sign>0 else (-W,-1)
    a=ceildiv(rounded_root(hi*hi+52*S,True)-hi,26)
    b=(isqrt(lo*lo+52*S)-lo)//26
    def f(x,z):
        return S-13*x*x-z*x
    require(f(a-1,hi)>0>=f(a,hi) and f(b,lo)>=0>f(b+1,lo) and 0<a<=b<2*a,
            "true directed plus cuts and four neighboring integers")
    # t/b <= r/s <= t/a with r<=R0, s<=S0 from the phase range.
    R0=3**phase*owner_k
    S0=3**(M-phase)*owner_e
    R1=min(R0,t*S0//a)
    S1=min(S0,R0*b//t)
    count=1+(N*(b-a))//(D*a)
    require(count==1 and 2*R1*S1<D and min(15*R0*R0,2535*S0*S0)<D,
            "linear occupancy, strict lattice rectangle, no full isometry")
    return R1,S1,(a,b),min(15*R0*R0,2535*S0*S0)

def recover(D,z,R,S0):
    """Exact shortest vector in the scaled residue lattice."""
    def norm(v):
        return v[0]*v[0]+v[1]*v[1]
    a,b=(D*S0,0),(z*S0,R)
    steps=0
    while True:
        na=norm(a)
        if norm(b)<na:
            a,b=b,a
            na=norm(a)
        dot=a[0]*b[0]+a[1]*b[1]
        quotient=(2*dot+na)//(2*na)
        b=(b[0]-quotient*a[0],b[1]-quotient*a[1])
        steps+=1
        if norm(b)>=na:
            require(abs(2*(a[0]*b[0]+a[1]*b[1]))<=na,"Gauss reduced basis")
            break
        a,b=b,a
    r,s=exact(a[0],S0),exact(a[1],R)
    if s<0:
        r,s=-r,-s
    if not (0<r<=R and 0<s<=S0 and gcd(r,s)==1):
        return None,steps
    require((r-z*s)%D==0,"literal residue recovered")
    return (r,s),steps

def ternary(n):
    j=0
    while n%3==0:
        n//=3
        j+=1
    return n,j

def axes_from_ratio(r,s,F0,G0,e,k,phase,N):
    u,jp=ternary(r)
    v,jm=ternary(s)
    j=jp-jm
    other=M-phase+j
    ee,kk=exact(k,u)*v,exact(e,v)*u
    require(gcd(u,v)==1 and 0<=other<=M and ee*kk==N,"actual allocation and full phase range")
    return 3**(M-other)*G0*ee,3**other*F0*kk,other,ee,kk

def hexhash(n):
    return sha256(format(n,"x").encode()).hexdigest()

def main(ax):
    row=loads(read(ax,"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
                    "08803af8305d7f7917a19729838fd394c43eda70"))[1]
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    C0=exact(C,g)
    D=cyclo(69768)*cyclo(11628)
    require(65*N<D<N*N and C0>2535*N*N and gcd(D,exact(C0,D))==1 and gcd(D,3*S)==1
            and gcd(C0,S)==1 and gcd(F,G)==gcd(N,F*G)==gcd(F*G*N,39)==1,
            "actual unitary minus modulus and full-stock bounds")
    a=int(row["a_hex"],16)
    b=exact(A,a)
    d=row["q"]*3**row["ell"]*prod(cyclo(i) for i in row["J"])
    t=exact(S,d)
    U=ordinary_norms(a,b,d,t)
    require(U%2**32==337744603 and hexhash(U)==row["expected_U_hex_sha256"]
            and all((v%p==0)==bool((i&j).bit_count()%2) and v!=0 for i,E in enumerate(EXP,1)
                    for j,p in enumerate(MARKS,1) for v in ((pow(U,2,p*p)-pow(3,E,p*p))%(p*p),)),
            "pinned full true receiver and 49 exact cells")
    clipped(U,a,b,d,t,1)
    e,k=exact(d,3**21179*F),exact(t,3**1431*G)
    require(e*k==N,"original F quotient")
    # Previously authenticated named actual exchange, with no search here.
    r,s=3**7*97,6529
    dG,tG,tauG,eG,kG=axes_from_ratio(r,s,F,G,e,k,1431,N)
    aG,bG=exact(a,53923)*68477,exact(b,68477)*53923
    UG=ordinary_norms(aG,bG,dG,tG)
    require(UG%2**32==555970075 and UG!=U and tauG==21186,"original G own receiver")
    clipped(U,aG,bG,dG,tG,1)
    W,content_G,delta=content(U,dG,tG)
    co=content(U,d,t)
    require(content_G==co[1]==4 and not square(delta) and not square(W-2*C)
            and co[2]==(b*b-169*a*a)**2
            and all(pow((W+sg*2*C)%p,(p-1)//2,p)==1 for p in (37,109) for sg in (-1,1)),
            "real full-content adverse and exact fixed positive")
    address=r*pow(s,-1,D)%D
    cases=(
        ("F_to_G",F,G,e,k,1431,d,t,dG,tG,tauG),
        ("G_to_F",G,F,eG,kG,tauG,dG,tG,d,t,1431),
    )
    rec={}
    for label,F0,G0,ee,kk,phase,donor_d,donor_t,dd,tt,receiver_phase in cases:
        require(ee*kk==N and s*tt==r*donor_d and r*dd==s*donor_t,
                "literal common multiplier in both directed readings")
        rr,ss,window,cap=geometry(U,donor_t,ee,kk,phase,1,D,N)
        require(window[0]<=dd<=window[1] and r<=rr and s<=ss,"actual interval plus rectangle")
        result,steps=recover(D,address,rr,ss)
        require(result==(r,s),"direct stock-address Gauss recovery without phase scan")
        actual=axes_from_ratio(*result,F0,G0,ee,kk,phase,N)
        require(actual[:3]==(dd,tt,receiver_phase),"recovered true owner, phase and axes")
        rec[label]={"recovered_phase":receiver_phase,"rectangle_bits":[rr.bit_length(),ss.bit_length()],
                    "whole_isometry_cap_bits":cap.bit_length(),"gauss_steps":steps}
    # The complete C/g is also too large for any label-side isometry irrespective of donor.
    require((r*r-169*s*s)%D and gcd(r,13)==gcd(s,13)==1,"nonzero isometry defect")
    print(dumps({"fixed_U_tag":U%2**32,"G_own_tag":UG%2**32,
                 "N_bits":N.bit_length(),"stock_address_modulus_bits":D.bit_length(),
                 "stock_address_modulus_sha256":hexhash(D),"same_address_sha256":hexhash(address),
                 "full_stock_bits":C0.bit_length(),"global_isometry_cap_bits":(2535*N*N).bit_length(),
                 "ratio":list((r,s)),"cases":rec,
                 "F_fixed":"original_positive","G_fixed":"integer_discriminant_veto",
                 "G_own":"ordinary_signed_literal"},sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main(*argv[1:])
