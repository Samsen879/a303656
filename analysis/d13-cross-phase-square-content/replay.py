#!/usr/bin/env python3
"""Exact square content across original D13 plus phases."""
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
P = 109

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
    require(a*b == A and d*t == S and min(a,b,d,t)>0 and L<0<T, "directed literal axes")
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

def bounds(U):
    W = isqrt(26*(U-B)-1)
    b = direct_box(A,-W,-1)
    t = direct_box(S,1,W)
    dlo = ceildiv(rounded_root(W*W+52*S,True)-W,26)
    dhi = (isqrt(1+52*S)-1)//26
    def f(d,z):
        return S-13*d*d-z*d
    require(f(dlo-1,W)>0>=f(dlo,W) and f(dhi,1)>=0>f(dhi+1,1),
            "inverse plus endpoints and adjacent exterior integers")
    require(0<dlo<=dhi<2*dlo and W*W*7<12*13*S and 4*W*W<9*13*A and 7*U<10*B,
            "factorization-free signed width")
    return W,b,t,(dlo,dhi)

def one_phase(core, band):
    lo,hi = band
    bottom,top = -1,M
    if core*3**top < lo:
        return None
    while top-bottom > 1:
        j = (top+bottom)//2
        if core*3**j < lo:
            bottom = j
        else:
            top = j
    return M-top if core*3**top <= hi else None

def trace(U,d,t):
    require(d*t == S and min(d,t)>0, "literal plus axes")
    W = 26*U-169*d*d-t*t
    return W,gcd(W,C),W*W-4*C*C

def main(ax,st):
    row = loads(read(ax,"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
                     "08803af8305d7f7917a19729838fd394c43eda70"))[1]
    stock = [int(v,16)**n for v,n in literal_eval(read(
        st,"5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
        "c8f959b80ef76d16674253bab3a9664d87db6e0a").decode("ascii"))]
    F,G = cyclo(15504),exact(cyclo(139536),5302369)
    N = exact(S,g*F*G)
    require(stock[34:37:2] == [F,G] and prod(stock)*g == S and
            gcd(A,S) == g and gcd(N,F*G) == gcd(F,G) == gcd(F*G*N,39) == 1,
            "authentic common stock and phase factors")
    a = int(row["a_hex"],16)
    b = exact(A,a)
    d = row["q"]*3**row["ell"]*prod(cyclo(j) for j in row["J"])
    t = exact(S,d)
    U = ordinary_norms(a,b,d,t)
    require(U%2**32 == 337744603 and sha256(format(U,"x").encode()).hexdigest()==row["expected_U_hex_sha256"]
            and all((v%p==0) == bool((i&j).bit_count()%2) and v!=0
                    for i,E in enumerate(EXP,1) for j,p in enumerate(MARKS,1)
                    for v in ((pow(U,2,p*p)-pow(3,E,p*p))%(p*p),)),
            "original fixed receiver and 49 exact valuation cells")
    e,k = exact(d,3**21179*F),exact(t,3**1431*G)
    require(e*k == N, "source ek=N")
    W,bb,tb,db = bounds(U)
    K = 26*U
    _,cc,Delta = trace(U,d,t)
    require(cc == gcd(b*b,169*a*a) == 4 and Delta == (b*b-169*a*a)**2
            and gcd(2,C) == 2 and not square(gcd(K-169*d*d-t*t,2)),
            "actual positive content and false truncated modulus")
    require(all(P%i for i in range(2,isqrt(P)+1)) and C%P==0 and gcd(P,C//P)==1
            and gcd(S,P)==1 and K%P==(36+80)%P and (13*S)**2%P==36*80%P
            and 6**2%P==36 and 25**2%P==80,"fully saturated 109 stock and exact quartic factorization")
    results=[]
    fixtures=(
        (1431,(6,7,8,9,10,14,22,24),(3,1,11,12,13,26),3392730843,6,76),
        (1536,(8,15),(26,),1745584219,103,66),
        (1307,(21,25),(11,16),4254315355,103,46),
    )
    for tau,remove,add,own_tag,t_res,unit in fixtures:
        r,s = prod(stock[i] for i in remove),prod(stock[i] for i in add)
        require(gcd(r,s)==1 and gcd(r*s,F*G)==1,"literal named complementary transfers")
        ee,kk = exact(e,r)*s,exact(k,s)*r
        dd,tt = 3**(M-tau)*F*ee,3**tau*G*kk
        require(ee*kk == N and db[0]<=dd<=db[1] and tb[0]<=tt<=tb[1] and bb[0]<=b<=bb[1]
                and 1<=tt-13*dd<=W and 26*(U-B)-(tt-13*dd)**2>0
                and one_phase(F*ee,db)==tau,"literal plus phase, physical endpoints, and no exponent scan")
        relative_shift = 1431-tau
        require(d<2*dd and dd<2*d and s*pow(r,-1,13)*pow(3,relative_shift,13)%13==1,
                "unique relative ternary option survives projected orientation")
        own = ordinary_norms(a,b,dd,tt)
        minus,candidate_content,Delta = trace(U,dd,tt)
        f = pow(tt,4,P)-K*pow(tt,2,P)+(13*S)**2
        require(own != U and own%2**32==own_tag and minus>2*C and tt%P==t_res and f%P==0
                and gcd(f,P)==gcd(minus,P)==P and candidate_content==4*P and not square(candidate_content),
                "complete native projected class veto")
        require(exact(Delta,P*P)%P==unit and not square(Delta), "integer and local discriminant diagnostics")
        at_all_depths = pow(unit,(P-1)//2,P)==1
        require(at_all_depths==(tau!=1431), "separate local discriminant branch")
        results.append({"phase":tau,"own_tag":own_tag,"t_mod_109":t_res,"exact_content":candidate_content,
                        "disc_normalized_mod_109":unit,"disc_square_in_Q109":at_all_depths,
                        "relative_d_phase_shift":relative_shift,"original_completion_at_fixed_U":False})
    print(dumps({"fixed_receiver":U%2**32,"original_phase":1431,"source_content":cc,
                 "excluded_t_mod_109":[6,25,84,103],"positive_fix_same_U":True,
                 "truncated_2_adverse":True,"cross_phase_controls":results},sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    main(*argv[1:])
