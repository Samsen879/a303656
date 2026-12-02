#!/usr/bin/env python3
"""Exact product-coordinate exclusion of the D13 j=9 (633313,17) block-31 pair."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import combinations_with_replacement
from json import dumps, loads
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

PINS = {
    "scope.json": "0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1",
    "singleton-replay.py": "4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386",
    "singleton-receipt.json": "b2cda148b598872b0a70d791695bfa59500071b30f7380a1f7122cd966c0fd21",
}
PAIR_SOURCE = "afce35094cbf8d84491ebf1eda56d9ed6b516f84"
SINGLETON_SOURCE = "f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5"
KEY = [633313,17]
B = 296728550909
SMALL_STEP = 93024
OLD_LANE_LAST = 373968869086193
PROBES_PER_END = 256


def need(ok, message):
    if not ok:
        raise ValueError(message)


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def ceil(n,d):
    return -((-n)//d)


def first(lo,residue,step):
    return lo+(residue-lo)%step


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def read(root, name):
    raw=(root/name).read_bytes()
    need(digest(raw)==PINS[name],f"wrong upstream file {name}")
    return raw


def block31_residue(u9):
    return crt(crt(1,323,17 if u9%3==2 else 1,32),323*32,u9,9)


def pair_cover(L,U,step):
    """Return every remaining smaller-prime class and its exact finite range."""
    units=(1,2,4,5,7,8)
    pairs=tuple((i,j) for i,j in combinations_with_replacement(units,2) if i*j%9==5)
    need(pairs==((1,5),(2,7),(4,8)) and block31_residue(5)==56849
         and first(B,56849,SMALL_STEP)==296728570193 and U//B<=OLD_LANE_LAST,
         "the old complete block-31 progression does not remove the (1,5) pair")
    roles=[]
    for a,b in pairs[1:]:
        for i,j in ((a,b),(b,a)):
            x_res,y_res=block31_residue(i),block31_residue(j)
            x_first,y_first=first(B,x_res,SMALL_STEP),first(B,y_res,SMALL_STEP)
            upper=min(isqrt(U),U//y_first)
            count=(upper-x_first)//SMALL_STEP+1
            roles.append(dict(smaller_mod9=i,larger_mod9=j,smaller_mod93024=x_res,
                              first=x_first,upper=upper,addresses=count))
    need(step%SMALL_STEP==0 and (U-L)//B<step
         and sum(r["addresses"] for r in roles)==7447280,"original cofactor might have multiple lifts")
    return sorted(roles,key=lambda r:r["smaller_mod9"])


def sampled_geometry(roles,L,U,a,d,gates,stock,dividend,E):
    """Check only a predeclared endpoint sample, separate from the full proof."""
    samples=[]
    found=[]
    for role in roles:
        n=role["addresses"]
        need(n>=2*PROBES_PER_END,"endpoint probes overlap")
        for start in (0,n-PROBES_PER_END):
            local=[]
            for j in range(start,start+PROBES_PER_END):
                x=role["first"]+SMALL_STEP*j
                lo=max(x+1,first(B,block31_residue(role["larger_mod9"]),SMALL_STEP),ceil(L,x))
                hi=U//x
                need(hi-lo<d and x<=role["upper"],"cofactor interval is too wide")
                r=a*pow(x,-1,d)%d
                y=first(lo,r,d)
                need(y-d<lo<=y,"inverse lift endpoints differ")
                if y>hi:
                    continue
                u=x*y
                e=E*u
                need(L<=u<=U and (u-a)%d==0 and y%SMALL_STEP==block31_residue(role["larger_mod9"])
                     and y+d>hi,"not an actual geometric pair")
                local.append(dict(i=j,x=x,y=y,cofactor_interval=[lo,hi],
                                  square_gate_failures=[p for p,values in gates.items() if KEY[0]*u%p not in values],
                                  stock_product_gcd=gcd(stock,u),original_division_remainder=dividend%e))
            found.extend(local)
            samples.append(dict(class_mod93024=role["smaller_mod93024"],
                                index_interval=[start,start+PROBES_PER_END],geometric_hits=local))
    need(len(found)==1 and (found[0]["i"],found[0]["x"],found[0]["y"])==(242,296751144017,731626473121)
         and found[0]["square_gate_failures"]==[23,31,37,41,61,79,89]
         and found[0]["stock_product_gcd"]==1 and found[0]["original_division_remainder"]>0,
         "geometric positive and arithmetic negative control differ")
    return samples


def run(root):
    scope=loads(read(root,"scope.json"))
    prior=loads(read(root,"singleton-receipt.json"))
    read(root,"singleton-replay.py")
    arithmetic=run_path(str(root/"singleton-replay.py"))
    source,gates,a,d,n,E,F,el,eu,stock,dividend=arithmetic["read_inputs"](root)
    need(prior["upstream_commit"]==PAIR_SOURCE and prior["key"]==KEY
         and prior["branch"]=="block31_singleton" and prior["stock_nonunits"]==[]
         and prior["stock_exact_hits"]==[] and prior["status"]=="excluded_by_exact_stock_nondivisibility",
         "wrong previously sealed singleton")
    target=scope["controls"]["paired_and_singleton"]
    row=next(row for row in scope["keys"] if row["key"]==KEY)
    L,U=ceil(el,E),eu//E
    need(target["key"]==KEY and target["denominator"]==E and target["physical_u"]==[L,U]
         and row["remaining_orientations"]==[[31],[31,31]] and row["u_mod9"]==5 and row["u_mod32"]==17
         and a%323==1 and a%9==5 and a%32==17 and a==first(L,a,d)
         and a+d*(n-1)<=U<a+d*n,"original pair projection differs")
    roles=pair_cover(L,U,d)
    need(roles==sorted(target["paired_roles"],key=lambda r:r["smaller_mod9"])
         and target["singleton_progression"]==source["base_progression"]
         and target["maximum_cofactor_width"]==(U-L)//B==15668194388,
         "published four-class cover differs")

    # Reuse the quotient-coordinate construction, without calling the
    # old singleton verdict. Every valid pair product is in this cover.
    allowed=arithmetic["index_gates"](gates,a,d,F)
    left_mod,left,left_cost=arithmetic["wheel"](arithmetic["LEFT"],allowed)
    right_mod,right,right_cost=arithmetic["wheel"](arithmetic["RIGHT"],allowed)
    need((left_mod,right_mod,len(left),len(right),left_cost+right_cost)==
         (34757393,6900259,73728,52800,134166),"CRT budget exceeded")
    meet=arithmetic["join"]
    forward=sorted(meet(left_mod,left,right_mod,right,n))
    backward=sorted(meet(right_mod,right,left_mod,left,n))
    need(forward==backward and len(forward)==len(set(forward))==6343,"wrong quotient candidates")
    ids=[i for i in forward if all(i%p in allowed[p] for p in arithmetic["SECOND"])]
    need(len(ids)==5042 and digest(canonical(ids))==prior["candidate_index_sha256"],
         "quotient candidate identity or small scalar budget differs")
    digestor=sha256()
    nonunits,divisors=[],[]
    for i in ids:
        u=a+d*i
        e=E*u
        need(L<=u<=U and el<=e<=eu and e%32==17 and all(KEY[0]*u%p in good for p,good in gates.items()),
             "projected product is outside the original necessary domain")
        g,rem=gcd(u,stock),stock%u
        if g!=1:
            nonunits.append([i,g])
        if rem==0:
            # This branch must retain the original k=N/e, signed height,
            # factorization and both square tests. The pinned case never enters it.
            k,r=divmod(dividend,e)
            need(r==0,"nominal stock divisor violates original divides-N")
            divisors.append(dict(i=i,u=u,e=e,k_sha256=digest(format(k,"x").encode())))
        digestor.update(canonical([i,g,rem]))
    need(not nonunits and not divisors and digestor.hexdigest()==prior["stock_test_sha256"],
         "pair stock test left candidates")
    samples=sampled_geometry(roles,L,U,a,d,gates,stock,dividend,E)
    return dict(phase=9,key=KEY,branch="block31_block31_pair",map_commit=PAIR_SOURCE,
                singleton_commit=SINGLETON_SOURCE,physical_u=[L,U],roles=roles,
                original_height=[el,eu],denominator=E,original_N_sha256=digest(format(dividend,"x").encode()),
                smaller_factor_addresses=7447280,cofactor_stride=d,maximum_cofactor_width=(U-L)//B,
                candidate_products_after_nine_gates=6343,candidate_products=5042,
                candidate_index_sha256=digest(canonical(ids)),stock_test_sha256=digestor.hexdigest(),
                stock_nonunits=nonunits,stock_divisors=divisors,pair_excluded=True,
                entire_key_excluded_with_prior_singleton=True,
                budget=dict(crt_constructions=134166,half_wheel_rows=len(left)+len(right),
                            scalar_gcds=len(ids),scalar_remainders=len(ids),
                            endpoint_probe_count=2*len(roles)*PROBES_PER_END),
                samples=samples)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    args=p.parse_args()
    print(canonical(run(args.inputs)).decode(),end="")

