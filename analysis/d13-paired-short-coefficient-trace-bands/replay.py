#!/usr/bin/env python3
"""Exact paired-coefficient bands for D13 trace addresses."""
from ast import literal_eval
from fractions import Fraction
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

def hexhash(n):
    return sha256(format(n,"x").encode()).hexdigest()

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

def rectangle(e,k,phase):
    R=3**phase*k
    H=3**(M-phase)*e
    return min(R,52*H),min(H,4*R//13)

def band(m,d0,t0,ds,ts,e,k,phase,fa,fb):
    R,H=rectangle(e,k,phase)
    require(d0*t0==ds*ts==S and gcd(d0*t0,m)==1, "true trace input products and units")
    iv=pow(d0*d0,-1,m)
    w=((ts*ts*iv)%m,(169*ds*ds*iv)%m)
    require((fb*w[0]-fa)%m==0 or (fb*w[1]-fa)%m==0, "native fixed split factor")
    z=w[1] if (fb*w[0]-fa)%m==0 else w[0]
    pairs,steps=adjacent(z,m)
    bounds=[]
    certs=[]
    Hstar=169*ds*ds+ts*ts
    for aa,bb in pairs:
        c0=fb*bb
        c1=-(fa*bb+fb*aa)
        c2=fa*aa
        require((c1+c0*Hstar*iv)%m==0 and (c2-c0*169*t0*t0*iv)%m==0,
                "authenticated common split product")
        base=abs(c0)*R**4+abs(c1)*R*R*H*H+abs(c2)*H**4
        slope=abs(c0)*R*R*H*H
        limit=(m-1-base)//slope
        require(limit>0 and base+limit*slope<m<=base+(limit+1)*slope,
                "exact integer coefficient and height endpoint")
        bounds.append(limit)
        certs.append((c0,c1,c2))
    (a1,b1),(a2,b2)=pairs
    determinant=a1*b2-a2*b1
    require(tuple(b2*x-b1*y for x,y in zip(*certs))==(0,-determinant*fb,determinant*fa),
            "literal integer elimination of the common offset")
    limit=min(bounds)
    require(2*limit<m and fa>0 and fb>0,"distinct centred trace addresses")
    z=Fraction(fa,fb)
    require(square(z.numerator) and square(z.denominator),"the exact common factor is a rational square")
    return limit, certs,(isqrt(z.numerator),isqrt(z.denominator)),steps,(R,H),pairs

def polynomial(row,r,s,q):
    a,b,c=row
    return a*r**4+(b+q*a)*r*r*s*s+c*s**4

def vp3(n):
    k=0
    while n%3==0:
        n//=3
        k+=1
    return n,k

def generate(U,m,trace,r,s,d0,t0,e,k,phase,F0,G0,N):
    u,i=vp3(r)
    v,j=vp3(s)
    tau=M-phase+i-j
    if not 0<=tau<=M or k%u or e%v:
        return {"verdict":"literal_owner_or_phase_veto"}
    ee,kk=exact(k,u)*v,exact(e,v)*u
    d,t=3**(M-tau)*G0*ee,3**tau*F0*kk
    require(ee*kk==N and d*t==S and r*d==s*t0 and s*t==r*d0,
            "literal common phase and prescribed stock")
    W,cont,disc=content(U,d,t)
    require(W==trace and (W-trace)%m==0,"tested generated branch exact trace")
    T=t-13*d
    require(T!=0 and T*T<26*(U-B),"true signed plus interval at fixed receiver")
    if not square(W-2*C) or not square(W+2*C):
        require(not square(disc) or not square(cont),"actual fixed-U signed square veto")
        return {"verdict":"integer_signed_square_veto","mate_phase":tau,"content":cont}
    L,M0=-isqrt(W-2*C),isqrt(W+2*C)
    a,b=exact(M0-L,26),exact(M0+L,2)
    clipped(U,a,b,d,t,1 if T>0 else -1)
    require(ordinary_norms(a,b,d,t)==U,"exact original fixed-U positive")
    return {"verdict":"original_fixed_U_positive","mate_phase":tau,"content":cont}

def main(ax):
    row=loads(read(ax,"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
                    "08803af8305d7f7917a19729838fd394c43eda70"))[1]
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    m=exact(C,g)
    require(gcd(m,3*S)==1 and gcd(F,G)==gcd(N,F*G)==gcd(F*G*N,39)==1 and m%169==0,
            "authentic stock units and genuine 13-depth")
    a=int(row["a_hex"],16)
    b=exact(A,a)
    d=row["q"]*3**row["ell"]*prod(cyclo(i) for i in row["J"])
    t=exact(S,d)
    U=ordinary_norms(a,b,d,t)
    require(U%2**32==337744603 and hexhash(U)==row["expected_U_hex_sha256"]
            and all((v%p==0)==bool((i&j).bit_count()%2) and v!=0 for i,E in enumerate(EXP,1)
                    for j,p in enumerate(MARKS,1) for v in ((pow(U,2,p*p)-pow(3,E,p*p))%(p*p),)),
            "authentic complete receiver and 49 exact cells")
    clipped(U,a,b,d,t,1)
    e,k=exact(d,3**21179*F),exact(t,3**1431*G)
    eg,kg=exact(k,97)*6529,exact(e,6529)*97
    dg,tg=3**1424*G*eg,3**21186*F*kg
    aG,bG=exact(a,53923)*68477,exact(b,68477)*53923
    UG=ordinary_norms(aG,bG,dg,tg)
    require(e*k==eg*kg==N and UG%2**32==555970075 and UG!=U and 7*U<10*B and 7*UG<10*B,
            "true opposite-label own energy, heights and quotients")
    clipped(U,aG,bG,dg,tg,1)
    WF,CF,_=content(U,d,t)
    WG,CG,delta=content(U,dg,tg)
    require(CF==CG==4 and not square(delta)
            and all(pow((WG+sg*2*C)%p,(p-1)//2,p)==1 for p in (37,109) for sg in (-1,1)),
            "authentic opposite-label local-pass control")
    cases=(
        ("F_equal_centre",F,G,e,k,1431,d,t,d,t,WF,169,1,"literal_owner_or_phase_veto"),
        ("F_adverse_centre",F,G,e,k,1431,d,t,dg,tg,WG,212139**2,6529**2,"integer_signed_square_veto"),
        ("G_positive_centre",G,F,eg,kg,21186,dg,tg,d,t,WF,212139**2,6529**2,"original_fixed_U_positive"),
    )
    data={}
    payload={}
    for label,F0,G0,ee,kk,phase,d0,t0,ds,ts,trace,fa,fb,expected in cases:
        limit,certs,ratio,steps,rect,pairs=band(m,d0,t0,ds,ts,ee,kk,phase,fa,fb)
        r,s=ratio
        require(r<=rect[0] and s<=rect[1] and all(polynomial(row,r,s,0)==0 for row in certs),
                "exact common factor root at zero offset")
        out=generate(U,m,trace,r,s,d0,t0,ee,kk,phase,F0,G0,N)
        require(out["verdict"]==expected,"entire affine trace-family classification")
        data[label]={"trace_residue_sha256":hexhash(trace%m),"step_residue_sha256":hexhash(d0*d0%m),
                     "radius_bits":limit.bit_length(),"radius_sha256":hexhash(limit),
                     "address_count_bits":(2*limit+1).bit_length(),"address_count_sha256":hexhash(2*limit+1),
                     "determinant_sha256":hexhash(abs(pairs[0][0]*pairs[1][1]-pairs[1][0]*pairs[0][1])),
                     "euclid_steps":steps,"ratio":list(ratio),"centre":out,
                     "integer_mates_in_band":int(out["verdict"]=="original_fixed_U_positive")}
        payload[label]=limit,certs,pairs
    limit,certs,pairs=payload["F_equal_centre"]
    q=(WG-WF)*pow(d*d,-1,m)%m
    qq=q if 2*q<=m else q-m
    require(abs(qq)>limit+payload["F_adverse_centre"][0],"two F address bands truly disjoint")
    require(t%13!=0 and gcd(13,m)==13 and any(x%169 for x,y in pairs)
            and all(polynomial(row,13,1,0)==0 for row in certs),
            "dropping the stock unit admits the nonliteral reflection")
    require(all(z and z%m==0 for z in (polynomial(row,212139,6529,qq) for row in certs)),
            "actual literal height control, congruence without short coefficient lifting")
    _,height_certs,_=payload["F_adverse_centre"]
    rbad,sbad=212139+m*6529,6529
    require(gcd(rbad,sbad)==gcd(rbad,m)==gcd(sbad,m)==1 and rbad>52*sbad
            and all(z and z%m==0 for z in (polynomial(row,rbad,sbad,0) for row in height_certs)),
            "formal height-outside control keeps units and centre offset")
    print(dumps({"fixed_U_tag":U%2**32,"G_own_tag":UG%2**32,"modulus_bits":m.bit_length(),
                 "bands":data,"F_bands_disjoint":True,"unit_13_reflection":"nonliteral","height_outside_ratio":"lambda_centre_plus_modulus",
                 "outside_short_height_control_offset_bits":abs(qq).bit_length()},
                sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main(*argv[1:])
