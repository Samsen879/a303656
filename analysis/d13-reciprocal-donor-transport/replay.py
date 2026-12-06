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

def weights(e,k,tau):
    R0,H0=3**tau*k,3**(M-tau)*e
    R,H=min(R0,52*H0),min(H0,4*R0//13)
    return H*H*(R*R+H*H),R*R*(R*R+H*H),R*R*H*H

def after_cut(z,m,cut):
    require(0<cut<m,"positive target-driven cutoff")
    a,b,c,d=m,z%m,0,1
    n=0
    while b>cut:
        q,o=divmod(a,b)
        a,b,c,d=b,o,d,c-q*d
        n+=1
    require(a>cut and 0<b<=cut,"exact Euclidean crossing")
    q,o=divmod(a,b)
    rows=(b,d),(o,c-q*d)
    require(o>0 and rows[0][1] and rows[1][1] and all((a-b*z)%m==0 for a,b in rows)
            and abs(rows[0][0]*rows[1][1]-rows[1][0]*rows[0][1])==m,"crossing rows exact basis")
    return rows,n

def radius(rows,m,L,weights0):
    alpha,beta,gamma=weights0
    cap=(m-1)//(L*L)
    V=min((cap-alpha*abs(a)-beta*abs(b))//(gamma*abs(b)) for a,b in rows)
    require(V>0 and all(L*L*(alpha*abs(a)+(beta+V*gamma)*abs(b))<m for a,b in rows)
            and any(L*L*(alpha*abs(a)+(beta+(V+1)*gamma)*abs(b))>=m for a,b in rows),
            "exact row height radius and next-offset control")
    return V

def main(ax,st):
    U,U0,UG,dA,tA,eA,kA,dB,tB,p,s,tauA,tauB,d_old,w1,w2=load_donor(ax,st)
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    eB,kB=exact(dB,3**(M-tauB)*G),exact(tB,3**tauB*F)
    m=exact(C,g)
    require(eA*kA==eB*kB==N and m%169==0 and m%2197!=0 and gcd(m,3*S)==gcd(p*s,m)==1
            and 7*U<10*B and 7*U0<10*B and 7*UG<10*B,
            "literal phase and original units and bounds")
    require(tB*s==p*dA and dB*p==s*tA and dA*tA==dB*tB==S,
            "both signed native reciprocal controls")
    zA=169*tA*tA*pow(dA*dA,-1,m)%m
    zB=169*tB*tB*pow(dB*dB,-1,m)%m
    require((zA*zB*s**4-169**2*p**4)%m==0,"native reciprocal residue")
    weightsA,weightsB=weights(eA,kA,tauA),weights(eB,kB,tauB)
    alpha,beta,gamma=weightsB
    L=1<<4096
    cap=(m-1)//(L*L)
    I=(p*s)**4
    limit=(((m-1)//(I*L**4*alpha))-beta)//gamma
    require(limit>0 and I*L**4*alpha*(beta+limit*gamma)<m
            and I*L**4*alpha*(beta+(limit+1)*gamma)>=m,
            "exact raw reciprocal image determinant barrier")
    requested=limit//64
    cut=(169*cap)//(2*s**4*(beta+gamma*requested))
    source,steps=after_cut(zA,m,cut)
    transported=[(169*p**4*b,s**4*exact(a,169)) for a,b in source]
    require(all((a-b*zB)%m==0 for a,b in transported)
            and abs(transported[0][0]*transported[1][1]-transported[1][0]*transported[0][1])==m*I,
            "full m reciprocal transfer and its lattice index")
    V=radius(transported,m,L,weightsB)
    require(requested<=V<=limit,"requested exact reciprocal height")
    Q=V//2

    rowsA,_=adjacent(zA,m)
    rowsB,_=adjacent(zB,m)
    old_A=radius(rowsA,m,L,weightsA)//2
    balanced_B=radius(rowsB,m,L,weightsB)
    direct_B,_=after_cut(zB,m,cap//(2*alpha))
    tailored_B=radius(direct_B,m,L,weightsB)
    require(balanced_B<Q and tailored_B>limit,
            "balanced comparison and exact raw-image obstruction to the tailored native bound")

    # Inclusion in the prior A seed family would force two small
    # integer relations on the two formal coefficients below.
    ub=p*p*L*L*(170+old_A)
    vb=L*L*(170*p*p+s*s*Q)
    bound=max(169*abs(b)*ub+abs(a)*vb for a,b in rowsA)
    require(bound<m and gcd(p*s,m)==1,"exact separation bound against the entire earlier A family")
    new_low=ceildiv(p*p,s*s)
    require(0<new_low<=Q and 2*Q<m,"nonempty new band and no trace wrap ambiguity")

    WA,CA,discA=content(U,dA,tA)
    WB,CB,discB=content(U,dB,tB)
    require(WA!=WB and CA==CB==436 and not square(discA) and not square(discB)
            and (p*p-169*s*s)%4033==0,
            "actual fixed trace content and linear cut in both directions")
    for prime in (37,109):
        require(all(prime%i for i in range(2,isqrt(prime)+1)) and C%prime==0 and C%(prime*prime)!=0,
                "genuine native saturated stock owners")
    f,h=p*p,s*s
    x=f*pow(h,-1,m)%m
    centre=(26*U-dB*dB*(x+zB*pow(x,-1,m)))%m
    require(gcd(f,h)==gcd(f*h,m)==1 and f<=L and h<=L and centre==WA%m,
            "native G-to-F centre, the original literal ratio")

    target=1<<20000
    q=target+(1-centre-dB*dB*target)*pow(dB*dB,-1,4033)%4033
    Wq=(centre+dB*dB*q)%m
    diff=(Wq-WA)%m
    lift=WA+(diff if 2*diff<m else diff-m)
    require(balanced_B<q and new_low<=q<=Q and Wq%4033==1 and 26*A<lift<26*(U-S)
            and all((Wq+sg*2*C)%p0==1 for p0 in (37,109) for sg in (-1,1)),
            "new address in both real signed windows passing both old local tests")
    fixed_old=[(Wq-w)*pow(d_old*d_old,-1,m)%m for w in (w1,w2)]
    require(all(min(x,m-x)>2**27284 for x in fixed_old),
            "witness address also outside both earlier phase-1431 F bands")

    print(dumps({"fixed_U_tag":U%2**32,"donor_F_phase":tauA,"donor_F_own_tag":U0%2**32,
                 "donor_G_phase":tauB,"donor_G_own_tag":UG%2**32,"modulus_bits":m.bit_length(),
                 "ratio":[p,s],"raw_image_index_bits":I.bit_length(),"raw_image_index_sha256":hexhash(I),
                 "transport_source_steps":steps,"transport_radius_bits":V.bit_length(),
                 "transport_radius_sha256":hexhash(V),"balanced_G_radius_bits":balanced_B.bit_length(),
                 "tailored_G_radius_bits":tailored_B.bit_length(),"raw_image_barrier_bits":limit.bit_length(),
                 "raw_image_barrier_sha256":hexhash(limit),"new_interval_low":new_low,
                 "new_interval_high_bits":Q.bit_length(),"new_interval_high_sha256":hexhash(Q),
                 "new_interval_size_sha256":hexhash(Q-new_low+1),
                 "bound_against_previous_F_family_bits":bound.bit_length(),
                 "sample_offset_sha256":hexhash(q),"sample_trace_sha256":hexhash(Wq),
                 "sample_passes_both_local_tests_and_real_cuts":True,
                 "sample_outside_prior_intrinsic_F_family_and_both_earlier_F_bands":True,
                 "no_fixed_U_mate_in_new_interval":True},
                sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main(*argv[1:])
