#!/usr/bin/env python3
"""Complete D13 changed-core reversal shell via a signed interval and stock masks."""
from ast import literal_eval
from bisect import bisect_left, bisect_right
from functools import cache
from hashlib import sha1, sha256
from itertools import combinations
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

P=(37,109)
SHAPES=((1,1),(1,2),(2,1))

@cache
def pow3(j):
    return 3**j

def flog(n,d):
    """Exact floor(log_3(n/d)) for positive integer arguments."""
    if n<d:
        j=flog(d,n)
        return -j-int(pow3(j)*n!=d)
    q=n//d
    lo,hi=0,q.bit_length()
    while hi-lo>1:
        j=(lo+hi)//2
        if pow3(j)<=q:
            lo=j
        else:
            hi=j
    return lo

def clog(n,d):
    return -flog(d,n)

def window(U,sign):
    W=isqrt(26*(U-B)-1)
    lo,hi=(1,W) if sign>0 else (-W,-1)
    dlo=ceildiv(rounded_root(hi*hi+52*S,True)-hi,26)
    dhi=(isqrt(lo*lo+52*S)-lo)//26
    def f(d,z):
        return S-13*d*d-z*d
    require(f(dlo-1,hi)>0>=f(dlo,hi) and f(dhi,lo)>=0>f(dhi+1,lo) and 0<dlo<=dhi<2*dlo,
            "exact directed stock window")
    return dlo,dhi

def masks(K,df,tf,vs):
    out={}
    iso={}
    for p in P:
        require(gcd(df*tf,p)==1,"original unit coordinates at this owner")
        val={z:(K-(z*df)**2-169*(tf*pow(z,-1,p))**2)%p for z in range(1,p)}
        inv=[pow(v,-1,p) for v,vi in vs]
        out[p]={}
        iso[p]={}
        for c in range(1,p):
            out[p][c]=sum(1<<i for i,v in enumerate(inv) if pow(val[c*v%p],(p-1)//2,p)==1)
            iso[p][c]=sum(1<<i for i,v in enumerate(inv) if (c*v)**2%p==169%p)
    return out,iso

def indices(bits):
    while bits:
        low=bits&-bits
        yield low.bit_length()-1
        bits-=low

def bit_join(U,phase,df,tf,us,vs):
    mk,iso=masks(26*U,df,tf,vs)
    vvals=[v for v,vi in vs]
    all_rows,alive,stable={},set(),set()
    rank_queries=0
    for sign in (-1,1):
        dl,dh=window(U,sign)
        for u,ui in us:
            jlo=max(phase-M+1,clog(tf*vvals[0],u*dh))
            jhi=min(phase-1,flog(tf*vvals[-1],u*dl))
            for j in range(jlo,jhi+1):
                numerator=u*pow3(max(j,0))
                denominator=tf*pow3(max(-j,0))
                a=bisect_left(vvals,ceildiv(dl*numerator,denominator))
                b=bisect_right(vvals,dh*numerator//denominator)
                rank_queries+=1
                bits=(1<<b)-(1<<a)
                c37,c109=(u*pow(3,j,p)%p for p in P)
                for i in range(a,b):
                    key=(sign,j,ui,vs[i][1])
                    all_rows[key]=(u,vs[i][0])
                for i in indices(bits&mk[37][c37]&mk[109][c109]):
                    alive.add((sign,j,ui,vs[i][1]))
                for i in indices(bits&iso[37][c37]&iso[109][c109]):
                    stable.add((sign,j,ui,vs[i][1]))
    return all_rows,alive,stable,rank_queries

def scalar_join(U,phase,df,tf,us,vs):
    all_rows,alive,stable={},set(),set()
    for sign in (-1,1):
        dl,dh=window(U,sign)
        for u,ui in us:
            for v,vi in vs:
                j=min(phase-1,flog(tf*v,u*dl))
                if j<phase-M+1:
                    continue
                num=tf*v*pow3(max(-j,0))
                den=u*pow3(max(j,0))
                require(dl*den<=num,"scalar phase lower bound")
                if num>dh*den:
                    continue
                key=(sign,j,ui,vi)
                all_rows[key]=u,v
                good=True
                both=True
                for p in P:
                    lam=u*pow(3,j,p)*pow(v,-1,p)%p
                    opposite_t,opposite_d=lam*df%p,tf*pow(lam,-1,p)%p
                    w=(26*U-opposite_t**2-169*opposite_d**2)%p
                    good=good and pow(w,(p-1)//2,p)==1
                    both=both and lam*lam%p==169%p
                if good:
                    alive.add(key)
                if both:
                    stable.add(key)
    return all_rows,alive,stable

def exchange(F,G,ef,kf,phase,j,u,v,N):
    eg,kg=exact(kf,u)*v,exact(ef,v)*u
    other=M-phase+j
    require(0<other<M and eg*kg==N,"literal exchange and original middle phase")
    dg,tg=G*eg*pow3(M-other),F*kg*pow3(other)
    require(dg*tg==S,"literal plus products")
    return dg,tg,other

def exact_verdict(U,d,t,sign):
    W=26*U-169*d*d-t*t
    T=t-13*d
    H=isqrt(26*(U-B)-1)
    require(1<=sign*T<=H and W>2*C and gcd(t,C//g)==1,"exact target cuts and t units")
    co=gcd(W,C)
    if not square(co):
        return "nonsquare_content"
    cuts=(W-2*C,W+2*C)
    if not square(cuts[0]):
        return "negative_L_square"
    if not square(cuts[1]):
        return "positive_M_square"
    L,M0=-isqrt(cuts[0]),isqrt(cuts[1])
    a,ar=divmod(M0-L,26)
    b,br=divmod(M0+L,2)
    if ar or br or min(a,b)<=0 or a*b!=A:
        return "literal_minus_product"
    if (3*L+2*T)%26 or (3*T-2*L)%26:
        return "direction"
    clipped(U,a,b,d,t,sign)
    require(ordinary_norms(a,b,d,t)==U,"fixed original energy")
    return "exact_fixed_U_point"

def encode(v):
    return dumps(v,sort_keys=True,separators=(",",":")).encode()

def certificate(U,F,G,N,stock,ef,kf,phase):
    df,tf=3**(M-phase)*F*ef,3**phase*G*kf
    require(df*tf==S and ef*kf==N,"authentic F donor")
    indices_u=[i for i in range(1,27) if kf%stock[i]==0]
    indices_v=[i for i in range(1,27) if ef%stock[i]==0]
    require(sorted(indices_u+indices_v)==list(range(1,27)),"all 26 atoms are wholly owned")
    def menu(L,n):
        return sorted((prod(stock[i] for i in z),z) for z in combinations(L,n))
    merged={}
    kept=set()
    stable=set()
    census=[]
    for i,j in SHAPES:
        us,vs=menu(indices_u,i),menu(indices_v,j)
        found,local,transfer,queries=bit_join(U,phase,df,tf,us,vs)
        require((found,local,transfer)==scalar_join(U,phase,df,tf,us,vs),
                "independent owner pair and interval joins agree")
        require(not merged.keys()&found.keys(),"disjoint exchange shapes")
        merged.update(found)
        kept.update(local)
        stable.update(transfer)
        census.append([i,j,len(us)*len(vs),queries,len(found),len(local),len(transfer)])
    terminal=[]
    by_sign={}
    for sign in (-1,1):
        count={}
        for key in sorted(k for k in kept if k[0]==sign):
            sg,j,ui,vi=key
            u,v=merged[key]
            d,t,_=exchange(F,G,ef,kf,phase,j,u,v,N)
            verdict=exact_verdict(U,d,t,sg)
            count[verdict]=count.get(verdict,0)+1
            terminal.append([key,verdict])
        projected=sum(k[0]==sign for k in merged)
        live=sum(k[0]==sign for k in kept)
        by_sign[sign]={"in_signed_window":projected,"local_veto":projected-live,
                       "local_pass":live,"terminal":count}
    require(all(row[-1]!="exact_fixed_U_point" for row in terminal),"separate a true new point if one appears")
    return {
        "donor_phase":phase,"shape_columns":["u_atoms","v_atoms","owner_pairs","rank_queries",
            "in_signed_window","local_pass","full_transfer_37_109"],
        "shape_counts":census,"by_sign":by_sign,
        "exact_shift_range":[min(k[1] for k in merged),max(k[1] for k in merged)],
        "live_projection_sha256":sha256(encode(sorted(kept))).hexdigest(),
        "verdict_sha256":sha256(encode(terminal)).hexdigest(),
        "joint_saturation_sha256":sha256(encode(sorted(stable))).hexdigest(),
    },merged,kept,stable

def main(ax,st):
    row=loads(read(ax,"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
                    "08803af8305d7f7917a19729838fd394c43eda70"))[1]
    stock=[int(v,16)**n for v,n in literal_eval(read(
        st,"5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
        "c8f959b80ef76d16674253bab3a9664d87db6e0a").decode("ascii"))]
    F,G=cyclo(15504),exact(cyclo(139536),5302369)
    N=exact(S,g*F*G)
    require(stock[34:37:2]==[F,G] and prod(stock)*g==S and gcd(N,F*G)==gcd(F,G)==1
            and gcd(C//g,S)==1 and gcd(F*G*N,39)==1 and A%169 and A%13==0,
            "authentic stock and units")
    require(all(gcd(stock[i],stock[j])==1 for i in range(1,27) for j in range(1,i))
            and all(C%p==0 and C%(p*p)!=0 for p in P),"authentic distinct whole atoms and saturated local primes")
    a=int(row["a_hex"],16)
    b=exact(A,a)
    d=row["q"]*3**row["ell"]*prod(cyclo(j) for j in row["J"])
    t=exact(S,d)
    U=ordinary_norms(a,b,d,t)
    require(U%2**32==337744603 and sha256(format(U,"x").encode()).hexdigest()==row["expected_U_hex_sha256"]
            and all((v%p==0)==bool((i&j).bit_count()%2) and v!=0 for i,E in enumerate(EXP,1)
                    for j,p in enumerate(MARKS,1) for v in ((pow(U,2,p*p)-pow(3,E,p*p))%(p*p),)),
            "pinned true complete receiver")
    clipped(U,a,b,d,t,1)
    e,k=exact(d,3**21179*F),exact(t,3**1431*G)
    ur,vr=prod(stock[i] for i in (21,25)),prod(stock[i] for i in (11,16))
    ee,kk=exact(e,ur)*vr,exact(k,vr)*ur
    dd,tt=F*ee*3**21303,G*kk*3**1307
    require(ee*kk==N and ordinary_norms(a,b,dd,tt)%2**32==4254315355 and content(U,dd,tt)[1]==436,
            "literal second donor and fixed-U source content")
    clipped(U,a,b,dd,tt,1)
    donors={1431:(e,k,d,t),1307:(ee,kk,dd,tt)}
    result,extra={},[]
    for phase,(ef,kf,df,tf) in donors.items():
        receipt,merged,kept,stable=certificate(U,F,G,N,stock,ef,kf,phase)
        result[phase]=receipt
        if phase==1307:
            sign,j,uid,vid=-1,20,(3,),(8,11)
            rem,add,control_tag=13339,12853,4014114203
            expected=(32264,4033,436)
        else:
            sign,j,uid,vid=1,7,(1,),(5,)
            rem,add,control_tag=53923,68477,555970075
            expected=(41648,2192,4)
        key=(sign,j,uid,vid)
        u,v=merged[key]
        d1,t1,q=exchange(F,G,ef,kf,phase,j,u,v,N)
        aa,bb=exact(a,rem)*add,exact(b,add)*rem
        require(ordinary_norms(aa,bb,d1,t1)%2**32==control_tag,"actual G orientation and its own norms")
        clipped(U,aa,bb,d1,t1,sign)
        r,s=u*pow3(max(j,0)),v*pow3(max(-j,0))
        require(s*t1==r*df and r*d1==s*tf,"literal rational control exchange")
        W0,source,_=content(U,df,tf)
        W1,target,disc=content(U,d1,t1)
        partial,full=saturation(C//g,r*r-169*s*s)
        require((partial,full,target)==expected and not square(disc)
                and r*r*(W1-W0)==(r*r-169*s*s)*(tf*tf-t1*t1)
                and gcd(W0,full)==gcd(W1,full),"exact rational transfer, content and integer adverse")
        if phase==1307:
            require(key in stable and key not in kept and source==target==436
                    and gcd(W1,37*109)==109,"real joint saturated veto")
        else:
            require(key in kept and square(target),"real local-pass adverse")
        extra.append({"donor_phase":phase,"G_phase":q,"key":key,"G_own_tag":control_tag,
                      "full_saturation":full,"partial_gcd":partial,
                      "source_content":source,"G_content":target})
    print(encode({"fixed_U_tag":U%2**32,"complete_families":result,"literal_controls":extra}).decode())

if __name__=="__main__":
    main(*argv[1:])
