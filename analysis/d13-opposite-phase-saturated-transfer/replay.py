#!/usr/bin/env python3
"""Exact saturated reciprocal transfers across D13 plus labels."""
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

def saturation(M0,j):
    partial=gcd(M0,j)
    bad=M0//partial
    while True:
        step=gcd(M0,bad*bad)
        if step==bad:
            break
        bad=step
    whole=exact(M0,bad)
    require(gcd(whole,bad)==1 and j%whole==0,"unitary full depth")
    return partial,whole

def address_table(K,p,l,domain):
    live,vanish,bad=[],[],[]
    for x in domain:
        image=l*S*pow(x,-1,p)%p
        z=pow(image,2,p)
        w=(K-z-169*pow(S,2,p)*pow(z,-1,p))%p
        require((w*z+z*z-K*z+(13*S)**2)%p==0,"exact quartic pullback")
        require(w==(K-image*image-169*(S*pow(image,-1,p))**2)%p,"independent reciprocal address")
        local=pow(w,(p-1)//2,p)
        (live if local==1 else vanish if local==0 else bad).append(x)
    require(len(live)+len(vanish)+len(bad)==len(domain),"conserve local classes")
    return {"live":live,"content_veto":vanish,"signed_square_veto":bad}

def main(ax,st):
    row=loads(read(ax,"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
                    "08803af8305d7f7917a19729838fd394c43eda70"))[1]
    stock=[int(v,16)**n for v,n in literal_eval(read(
        st,"5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
        "c8f959b80ef76d16674253bab3a9664d87db6e0a").decode("ascii"))]
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    require(stock[34:37:2]==[F,G] and prod(stock)*g==S and gcd(N,F*G)==gcd(F,G)==1 and gcd(C//g,S)==1
            and gcd(39,F*G*N)==1 and A%169!=0 and A%13==0,"authentic stock and exact units")
    a=int(row["a_hex"],16)
    b=exact(A,a)
    d=row["q"]*3**row["ell"]*prod(cyclo(j) for j in row["J"])
    t=exact(S,d)
    U=ordinary_norms(a,b,d,t)
    require(U%2**32==337744603 and sha256(format(U,"x").encode()).hexdigest()==row["expected_U_hex_sha256"]
            and all((v%p==0)==bool((i&j).bit_count()%2) and v!=0 for i,E in enumerate(EXP,1)
                    for j,p in enumerate(MARKS,1) for v in ((pow(U,2,p*p)-pow(3,E,p*p))%(p*p),)),
            "pinned complete receiver and all 49 cells")
    e,k=exact(d,3**21179*F),exact(t,3**1431*G)
    require(e*k==N,"anchor literal ek=N")
    clipped(U,a,b,d,t,1)
    M0=exact(C,g)
    K=26*U
    for p in (37,109):
        require(all(p%i for i in range(2,isqrt(p)+1)) and M0%p==0 and M0%(p*p)!=0 and gcd(S,p)==1,
                "fully present prime-power and t-unit condition")
    source109=(6,25,84,103)
    require(K%109==(36+80)%109 and (13*S)**2%109==36*80%109 and 6**2%109==36 and 25**2%109==80,
            "source quartic complete")
    tables={}
    for l,expected in ((9,(8,1,32)),(27,(560,560,64))):
        unitary=saturation(M0,l*l-169)
        g1=address_table(K,109,l,source109)
        g2=address_table(K,37,l,range(1,37))
        count=len(g1["live"])*len(g2["live"])
        require((*unitary,count)==expected,"exact saturated product receipt")
        resultant=(l*K)**2-(l*l+169)**2*S*S
        require(resultant%109 and (l*l-169)%109,"common zero impossible at 109")
        tables[l]={"gcd_partial":unitary[0],"gcd_fully_saturated":unitary[1],
                   "local_classes_109":g1,"local_classes_37":g2,
                   "CRT_target_veto":144-count,"CRT_target_live":count,
                   "common_resultant_mod109":resultant%109}
    fixtures=(
        (1307,(21,25),(11,16),4254315355,2,13339,12853,3820206299,-1,4,54,11,"109_signed_square_veto"),
        (1536,(8,15),(26,),1745584219,3,3079,3673,1211637147,1,148,9,0,"37_saturated_content_veto"),
        (1431,(6,7,8,9,10,14,22,24),(3,1,11,12,13,26),3392730843,3,279073,363889,1784266331,
         1,4,9,33,"local_pass_exact_discriminant_fails"),
    )
    receipts=[]
    for phase,drop,add,f_tag,j,minus_drop,minus_add,g_tag,sgn,cont,w109,w37,result in fixtures:
        r,s=prod(stock[i] for i in drop),prod(stock[i] for i in add)
        require(gcd(r,s)==1,"pure source exchange support")
        ef,kf=exact(e,r)*s,exact(k,s)*r
        df,tf=3**(M-phase)*F*ef,3**phase*G*kf
        require(ef*kf==N and ordinary_norms(a,b,df,tf)%2**32==f_tag and tf%109 in source109,
                "literal F donor axis and its own receiver")
        clipped(U,a,b,df,tf,1)
        l=3**j
        newphase=M-phase+j
        dg,tg=3**(M-newphase)*G*kf,3**newphase*F*ef
        require(0<newphase<M and tf==l*dg and tg==l*df and kf*ef==N,
                "literal G mate with exact swapped e,k and actual phase")
        aa,bb=exact(a,minus_drop)*minus_add,exact(b,minus_add)*minus_drop
        own=ordinary_norms(aa,bb,dg,tg)
        require(own!=U and own%2**32==g_tag,"literal G orientation and own height")
        clipped(U,aa,bb,dg,tg,sgn)
        require(j==(3 if sgn>0 else 2),"correct signed relative phase")
        wf,cf,_=content(U,df,tf)
        wg,cg,disc=content(U,dg,tg)
        require(wf>2*C and wg>2*C and (l*l)*(wg-wf)==(l*l-169)*(tf*tf-tg*tg)
                and gcd(M0,gcd(wf,wg))==gcd(M0,gcd(wf,(l*l-169)*(tf*tf-tg*tg)))
                and not square(cf) and wg%109==w109 and wg%37==w37 and cg==cont
                and not square(disc),"joint exact content and discriminant diagnostic")
        q37=tf%37
        q109=tf%109
        if j==2:
            require(q109 in tables[l]["local_classes_109"]["signed_square_veto"],"uniform 109 veto")
        else:
            require(wf%560==wg%560 and gcd(wf,560)==gcd(wg,560)==4,"three complete shared stock channels")
            if cg==148:
                require(q37 in tables[l]["local_classes_37"]["content_veto"],"uniform 37 veto")
            else:
                require(square(cg) and q37 in tables[l]["local_classes_37"]["live"]
                        and q109 in tables[l]["local_classes_109"]["live"]
                        and all(pow((wg+sg*2*C)%p,(p-1)//2,p)==1
                                for p in (5,7,37,109) for sg in (-1,1)),
                        "actual local square compatibility, both roots")
        receipts.append({"F_phase":phase,"F_own_tag":f_tag,"G_phase":newphase,"G_own_tag":g_tag,
                         "G_T_sign":sgn,"F_t_mod_37_109":[q37,q109],
                         "G_t_mod_37_109":[tg%37,tg%109],"G_trace_mod_37_109":[w37,w109],
                         "G_content":cg,"fixed_U_verdict":result})
    print(dumps({"fixed_U_tag":U%2**32,"opposite_phase_tables":tables,"literal_fixtures":receipts},
                sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main(*argv[1:])
