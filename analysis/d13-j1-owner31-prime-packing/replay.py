#!/usr/bin/env python3
"""Owner-31 residue floors, complement packing and native 17-adic controls."""
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement, product
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys

OWNER=5168
D=54*OWNER
K=2**28
DEPTHS=(1,6,18,54)
CAPACITY="d13-j1-singleton-stock-capacity"
KEYS=((443713,17),(633313,17))
CAP_SHA="3523a29d327cb3f0ab82ba33284502e72747e3f2f008bde020ede5fb0aa12965"
CODE_SHA="379d5bc5cbef5d16ff4ef5c58cb3aafe82145db1ffb82ad9e0c605515be251ee"
ATLAS_SHA="63da0f66901482121db6b03b020d758260c7e66e4cd7a7dc176ff7184c7cc04a"
TILE_SHA=(
    "4ca3de5eab685f4e0d0573aeaf96206f774be1f2cbca65474c6820f159b1d966",
    "03fa0b4be2755c22e3f82bc7d96976f612109a41c1fe71001406d6db89ffe2f6",
    "3924045e3651c2cb6dd2764315c0c17ac505e2cb58261f34c1c3cb38847c4775",
    "ede7e37ee0c707a776dd8dd3c8cfb1400383ae7e7a488e07f7b25cc6cbd24f24",
)
FOLD_SHA="b009a4b7b9622bb68321ecb66f30b90b1a24d480327c9799da6e79ae0c19e061"


def need(condition, why):
    if not condition:
        raise ValueError(why)


def pin(path, digest):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==digest,f"wrong pinned bytes for {path}")
    return raw


def ceil(a,b):
    return -(-a//b)


def round_up(bound, residue, modulus):
    return bound+(residue-bound)%modulus


def least(depth, smooth=1):
    return 2+OWNER*depth*smooth*K


def least_for_class(r,d,s=1):
    if s==1:
        return round_up(least(d,s),r,D)
    modulus=s*D
    need(s==17,"unsupported recorded class refinement")
    fixed=r+D*((1-r)//17*pow(D//17,-1,17)%17)
    need(fixed%289==1,"high-17 class was not reconstructed")
    return round_up(least(d,s),fixed,modulus)


def floor_rows():
    data={}
    for u in range(54):
        r=1+OWNER*u
        if r%3 and (r%32==1)==(r%3==1):
            d=gcd(u,54)
            need(d in DEPTHS and (d==1)==(r%32==17) and r%17==1,
                 "wrong primary order class")
            data[r]=d,least_for_class(r,d)
    need([sum(d==x for d,_ in data.values()) for x in DEPTHS]==[9,6,2,1]
         and all(x*y%D in data for x in data for y in data),
         "incomplete cyclotomic residue group")
    return data




def certify_floors(source, a, M):
    lifted=pow(a,54,M)
    size=K//4
    tiles=[]
    result=1
    for i in range(4):
        row=source["exact_band"](lifted,1+i*size,1,size,4096,8192,M)
        need(row["last"]==(i+1)*size and row["product_sha256"]==TILE_SHA[i],
             "wrong floor tile geometry or product")
        result=result*int(row["product_hex"],16)%M
        tiles.append(row)
    need(gcd(result,M)==1 and source["dig"](result)==FOLD_SHA and
         sum(row["terms"] for row in tiles)==K,"whole stock floor fold")
    return dict(exponents=K,step_in_A=54,gcd=1,sha256=FOLD_SHA,tiles=tiles,
                omission=dict(first=tiles[-1]["first"],last=K,whole_gcd=None))


def packing(groups):
    by_class={d:[(r,b) for r,(c,b) in groups.items() if c==d] for d in DEPTHS}
    inverse={r:pow(r,-1,D) for r in groups}

    @lru_cache(maxsize=None)
    def minimum(shape, residue):
        if not shape:
            return 1 if residue==1 else None
        options=[]
        for r,b in by_class[shape[-1]]:
            smaller=minimum(shape[:-1],residue*inverse[r]%D)
            if smaller is not None:
                options.append(b*smaller)
        return min(options,default=None)

    return minimum


def enclosure(M, rows, a, b):
    low,high=1,1
    residue=M%D
    for (L,U,r,_),n in zip(rows,(a,b),strict=True):
        low*=L**n
        high*=U**n
        residue=residue*pow(r,-n,D)%D
    return [ceil(M,high),M//low,residue]


def analyze(M,rows,groups,minimum,a,b):
    L,U,r=enclosure(M,rows,a,b)
    need(1<L<=U and r in groups,"wrong complement envelope")
    mass=least(1)
    count=0
    while mass<=U:
        count+=1
        mass*=least(1)
    allowed=[]
    for t in range(1,count+1):
        for shape in combinations_with_replacement(DEPTHS,t):
            m=minimum(shape,r)
            if m is not None and m<=U:
                allowed.append(dict(shape=shape,minimum=m))
    need(bool(allowed),"empty packing needs separate review")
    return dict(n=[a,b],Q=[L,U],r=r,possible=allowed,
                max_total=max(len(x["shape"]) for x in allowed))


def replay_adverse(M, groups, main):
    # Two independently certified primes survive the residue and size packing.
    # They illustrate the need for genuine stock ownership in the two-factor case.
    p,q=2500000000005329489,2500000000005298481
    pp,qq=740805712147,616237108321
    A=[]
    for n,l in ((p,pp),(q,qq)):
        need(l%2 and all(l%h for h in range(3,isqrt(l)+1,2))
             and (n-1)%l==0 and l*l>n and pow(2,n-1,n)==1 and
             gcd(pow(2,(n-1)//l,n)-1,n)==1,
             "Pocklington adverse control")
        r=n%D
        need(r in groups and n>=groups[r][1] and l>K and
             pow(3,5168,n)!=1 and gcd(n,M)==1,"unexpected native stock adverse")
        A.append(dict(p=n,r=r,witness=2,l=l))
    lo,hi=main["Q"]
    need(lo<=p*q<=hi and p*q%D==main["r"] and gcd(M,p*q)==1,
         "projected complement must meet both bounds and fail stock")
    return dict(product=p*q,gcd_stock=1,factors=A)


def valuation_profile(native,F,M,rows,atlas):
    g,H,N,A,C,_=native
    E=F*633313
    Q=atlas["exact"](N,E)
    need(gcd(E,17)==1,"unexpected nonunit original denominator")
    coeff=(g*Q,13*H*E,C,C+52*A)

    def rad_pair(t,n):
        w,h,c0,c1=(v%n for v in coeff)
        u2=t*t%n
        return [(c*u2-(w-h*u2)**2)%n for c in (c0,c1)]

    lifted=[]
    for k in (2,3):
        mod=17**k
        squares={x*x%mod for x in range(mod)}
        lifted.append([t for t in range(1,mod,17)
                       if all(v in squares for v in rad_pair(t,mod))])
    need(lifted[0]==[188] and
         lifted[1]==[188,766,1055,1344,1633,1922,2500,3656,3945],
         "native 17-adic radicands changed")
    digits=[]
    for t in lifted[1]:
        low,high=rad_pair(t,4913)
        if low:
            need(low%289==0 and low//289 in {j*j%17 for j in range(1,17)}
                 and high%17 in {j*j%17 for j in range(1,17)},
                 "nonroot 17-adic cylinder was not a permanent square")
            digits.append((t-188)//289)
    need({(i+j)%17 for i in digits for j in digits}==set(range(17)),
         "two accepted cylinders did not saturate the third digit")
    caps=[]
    for n in (45,46):
        lo,hi,r=enclosure(M,rows,0,n)
        a=M*pow(188,-n,289)%289
        need((a-r)%17==0,"mismatched 17-adic root congruences")
        s=(a-r)//17*pow(D//17,-1,17)%17
        b=r+s*D
        step=17*D
        need(b%289==a and b%D==r,"remaining 17-adic cofactor CRT")
        first=round_up(lo,b,step)
        last=hi-(hi-b)%step
        m=1 if n==46 else 3
        need(lo>1 and hi<least(1)**(m+1) and first<=last,"cofactor size")
        caps.append(dict(occupancy=n,r=b,D=step,first=first,last=last,
                         addresses=(last-first)//step+1,residue289=a,
                         at_most=m))
    need(caps[1]["r"]==2196401 and caps[1]["residue289"]==1 and
         caps[1]["addresses"]==67542086725970 and caps[0]["residue289"]==188,
         "unexpected genuine 17-adic packing")
    edge=caps[1]
    h=OWNER*17
    lower=atlas["exact"](edge["first"]-1,h)
    upper=atlas["exact"](edge["last"]-1,h)
    B=350000
    rough=dict(first=lower,last=upper,step=54,r=25,factors_at_most=2,
               one_prime_smooth_cap=upper//(K+1),
               two_prime_smooth_cap=upper//(B+1)**2)
    need(lower%54==upper%54==25 and upper<(B+1)**3 and
         rough["one_prime_smooth_cap"]==21765908 and
         rough["two_prime_smooth_cap"]==47695,
         "tight 46-factor companion quotient")
    return dict(native_key=(633313,17),mod289=188,nonroot_digits=digits,
                two_digit_sums=17,occupancies=caps,cofactor_rough_profile=rough)


def run(root):
    home=root/CAPACITY
    cap=loads(pin(home/"receipt.json",CAP_SHA))
    need(cap["signed_keys_open"]==44 and cap["max_distinct_stock_primes_443713"]==45
         and cap["combined_capacity"]==46 and
         cap["residual_keys"]==[list(k) for k in KEYS],"wrong singleton ledger")
    pin(home/"replay.py",CODE_SHA)
    source=run_path(str(home/"replay.py"))
    atlas_path=root/"d13-j1-111361-17-cross-owner-order.py"
    pin(atlas_path,ATLAS_SHA)
    atlas=run_path(str(atlas_path))
    inputs=root/"D13_j9_mixed1268081_sparse_work"
    base=root/"D13_qp3_lower_phase_transfer"
    proof=root/"d13-owner33-global-floor-pub/PROOF.md"
    native=atlas["native_receiver"](inputs,root/"D13_j9_951473_two_gates/replay.py")
    reach=[atlas["recover"](inputs,base,proof,k) for k in KEYS]
    stock,original,*_=reach[0]
    M=stock[31]
    F,B=original["original_denominator"],original["source_floor"]
    EL,EU=original["original_height"]
    rows=cap["singleton_ranges"]
    g,H,N,A,C,tags=native
    need(tags==cap["anchors"]==[1694572635,337744603] and
         source["dig"](M)==cap["stock_sha256"] and M.bit_length()==3635 and
         [EL,EU]==cap["literal_height"] and F==cap["F"] and F*B**3>EU
         and g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2
         and pow(3,2584,M)==M-1
         and all(gcd(pow(3,5168//p,M)-1,M)==1 for p in (2,17,19)),
         "wrong original receiver, stock or signed cut")
    for key,row,check in zip(KEYS,rows,reach,strict=True):
        E=F*key[0]
        L,U,r,_=row
        possible=[(p,q,d) for z,role,p,q,d in check[3] if z==1 and role==(31,)]
        need(possible==[(L,U,D)] and L%D==U%D==r and E*L%32==key[1] and
             EL<=E*L<=E*U<=EU and atlas["exact"](N,E)%M==0 and
             (C-(13*H*E*L)**2)%27==9,"original singleton endpoint changed")

    W=max((U-1)//OWNER for _,U,_,_ in rows)
    J=source["combine"]([source["prime_power"](p,W) for p in source["prime_basis"](350000)])
    need(gcd(J,54)==1 and J%17==0,"wrong prime exponents")
    a=source["power"](2,2584*J,M)
    need(gcd(a,M)==1 and source["dig"](a)==cap["smooth"]["minus_power_sha256"],
         "wrong preceding native order base")
    fold=certify_floors(source,a,M)
    raw_prime=cap["smooth"]["both_raw_gcds"]
    need(raw_prime==149873 and gcd(raw_prime,M)==1 and
         pow(2,2584*J*54%(raw_prime-1),raw_prime)==1,
         "removed stock control")
    groups=floor_rows()
    need(all(r in groups for r in (M%D,*[v[2] for v in rows])),
         "order group missing genuine original class")
    minimum=packing(groups)
    pure=analyze(M,rows,groups,minimum,45,0)
    lower44=analyze(M,rows,groups,minimum,44,0)
    mixed=[analyze(M,rows,groups,minimum,j,45-j) for j in range(46)]
    need(pure["r"]==155041 and pure["max_total"]==2 and lower44["max_total"]==4
         and [i["n"] for i in mixed if i["max_total"]==2]==[[45,0]]
         and all(x["max_total"]<=3 for x in mixed),"wrong exact packing caps")
    pair_classes=[]
    L,U=pure["Q"]
    for r,s in combinations_with_replacement(sorted(groups),2):
        if r*s%D==pure["r"]:
            d,p0=groups[r]
            e,q0=groups[s]
            if p0*q0<=U:
                pair_classes.append(dict(classes=[r,s],types=[d,e],
                                         first_floors=[p0,q0],
                                         per_factor_upper=[U//q0,U//p0],
                                         larger_factor_lower=1+isqrt(L-1)))
    need(len(pair_classes)==10 and
         sum(r["classes"][0]==r["classes"][1] for r in pair_classes)==2 and
         {tuple(sorted(p["types"])) for p in pair_classes}==
         {(1,1),(6,6),(6,18),(6,54)},
         "pure 45 cofactor classes differ")
    adverse=replay_adverse(M,groups,pure)
    high_17=valuation_profile(native,F,M,rows,atlas)
    need(least(1)**91>M and M%3==2 and least(1)**87*least(6)**3>M
         and least(1)**89*least(54)>M
         and least(17)*least(1)**88*least(6)>M
         and least(102)*least(1)**89>M,"global ninety-factor extremal profile")
    return dict(receiver=tags[0],anchors=tags,j=1,state=1,stock_sha256=source["dig"](M),
                predecessor_sha256=CAP_SHA,signed_keys_open=44,keys=KEYS,
                literal_e_bounds=[EL,EU],singleton_ranges=rows,
                least_by_type={d:least(d) for d in DEPTHS},
                least_by_type_high17={d:least(d,17) for d in DEPTHS},
                classes=[dict(r=r,d=d,least=p,least_high17=least_for_class(r,d,17))
                         for r,(d,p) in sorted(groups.items())],
                floors=fold,raw_primitive_control=raw_prime,projection_adverse=adverse,
                main_45=pure,main_45_pairs=pair_classes,main_44=lower44,
                mixed_total45=dict(max_total_by_first_key_count=[r["max_total"] for r in mixed],
                    exact_profile_sha256=sha256(dumps(mixed,sort_keys=True,
                        separators=(",",":")).encode()).hexdigest()),
                sibling_17=high_17,
                global_at_most=90,if_global90=dict(inert=89,split=1,
                                                  split_d=[6,18],high17=0))


if __name__=="__main__":
    need(len(sys.argv)==2,"usage: replay.py PINNED_DEPENDENCY_DIRECTORY")
    result=run(Path(sys.argv[1]).resolve())
    print(dumps(result,sort_keys=True,separators=(",",":")))
