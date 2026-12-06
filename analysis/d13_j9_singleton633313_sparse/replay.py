#!/usr/bin/env python3
"""Close only the pinned (633313,17) block-31 singleton by sparse CRT."""
from argparse import ArgumentParser
from bisect import bisect_left
from hashlib import sha256
from itertools import combinations
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

PINS = {
    "singleton.json": "cb157fc0f301dddc4082d63737f9385b4f173da6b1fd3498f6c6fdba7b62e679",
    "signed-route.json": "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "handoff.json": "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
}
LEFT = (11,23,37,47,79)
RIGHT = (31,41,61,89)
SECOND = (7,13)
KEY = [633313,17]
COMMIT = "afce35094cbf8d84491ebf1eda56d9ed6b516f84"
# Same sign-17 Hensel root as the input to #3021's j=9 projection.
ROOT17 = 689008353381608
THREE = 3**19


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def ceil(n,d):
    return -((-n)//d)


def exact(a,b):
    q,r=divmod(a,b)
    need(r==0,"nonintegral original quotient")
    return q


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def cyclotomic3(order):
    top,bottom=1,1
    for size in range(5):
        for factors in combinations((2,3,17,19),size):
            term=3**(order//prod(factors))-1
            if size%2:
                bottom*=term
            else:
                top*=term
    return exact(top,bottom)


def original_N():
    H=cyclotomic3(15504)*exact(cyclotomic3(139536),5302369)
    return exact((3**69768+1)//2,H)


def read_inputs(root):
    data={}
    for name,pin in PINS.items():
        raw=(root/name).read_bytes()
        need(digest(raw)==pin,f"wrong input {name}")
        data[name]=loads(raw)
    source,route,old=(data[name] for name in ("singleton.json","signed-route.json","handoff.json"))
    need(source["key"]==KEY and source["branch"]=="block31_singleton"
         and old["phase"]==9 and old["receiver_U_tag"]==1694572635
         and route["route"]["phase"]==10 and route["route"]["key"]==[1,17],
         "wrong branch or base residue source")
    F=old["denominator"]
    E=F*KEY[0]
    el,eu=old["e_inclusive"]
    lo,hi=ceil(el,E),eu//E
    u3=ROOT17*(1+3**18)*pow(E,-1,THREE)%THREE
    u32=KEY[1]*pow(E,-1,32)%32
    D=32*323*THREE
    res=crt(crt(1,323,u32,32),323*32,u3,THREE)
    A=lo+(res-lo)%D
    N=1+(hi-A)//D
    need(source["base_progression"]==dict(first=A,stride=D,addresses=N)
         and (A,D,N)==(216177965505216053930993,12013134522912,387009786)
         and A-D<lo<=A<=A+D*(N-1)<=hi<A+D*N
         and F*old["prime_floor"]**3>eu and E<el,"original signed endpoints differ")
    modulus_hex=dict(data["stocks.json"])[31]
    modulus=int(modulus_hex,16)
    need(digest(modulus_hex.encode())==route["stock31_sha256"]
         and modulus.bit_length()==3635 and pow(3,5168,modulus)==1
         and all(gcd(pow(3,5168//q,modulus)-1,modulus)==1 for q in (2,17,19)),
         "wrong block-31 stock or prime order")
    dividend=original_N()
    need(digest(format(dividend,"x").encode())==old["original_N_sha256"]
         and gcd(E,modulus)==1 and exact(dividend,E)%modulus==0,
         "wrong original e divides N premise")
    return source,dict(route["gate_data"]),A,D,N,E,F,el,eu,modulus,dividend


def index_gates(gates,A,D,F):
    s=KEY[0]
    need(set(gates)==set(LEFT+RIGHT+SECOND+(17,19)),"unexpected original residue inventory")
    allowed={}
    for p,values in gates.items():
        need(gcd(F*s,p)==1 and sorted(set(values))==values and all(0<v<p for v in values),
             "denominator-unit gate cannot transfer")
        if p in (17,19):
            need(D%p==0 and (s*A)%p in values,"fixed original gate fails")
        else:
            inv=pow(s*D,-1,p)
            allowed[p]=tuple(sorted((v-s*A)*inv%p for v in values))
    return allowed


def wheel(primes,allowed):
    modulus=1
    roots=[0]
    construction=0
    for p in primes:
        inverse=pow(modulus,-1,p)
        roots=[a+modulus*((b-a)*inverse%p) for a in roots for b in allowed[p]]
        modulus*=p
        construction+=len(roots)
    return modulus,roots,construction


def join(left,as_,right,bs,n):
    """Yield exactly the representatives in [0,n) for the two wheels."""
    need(0<n<=left*right,"one-period join bounds fail")
    inv=pow(left,-1,right)
    scaled=sorted(b*inv%right for b in bs)
    for a in as_:
        tail=(n-1-a)//left
        if tail<0:
            continue
        need(tail<right,"left row needs a second period")
        shift=a*inv%right
        low=bisect_left(scaled,shift)
        stop=shift+tail+1
        if stop<=right:
            intervals=((low,bisect_left(scaled,stop),0),)
        else:
            intervals=((low,len(scaled),0),(0,bisect_left(scaled,stop-right),right))
        for i,j,wrap in intervals:
            for k in range(i,j):
                yield a+left*(scaled[k]-shift+wrap)


def proj_check(n,A,D,gates):
    x=KEY[0]*(A+D*n)
    return all(x%p in values for p,values in gates.items())


def stock_check(modulus,u):
    return gcd(modulus,u),modulus%u


def run(root):
    source,gates,A,D,N,E,F,el,eu,stock,dividend=read_inputs(root)
    allowed=index_gates(gates,A,D,F)
    need(allowed[11]==tuple(source["index_classes"]["11"])
         and allowed[41]==tuple(source["index_classes"]["41"]),"#3021 classes differ")
    old=[crt(a,11,b,41) for a in allowed[11] for b in allowed[41]]
    need(sorted(old)==source["joint_index_classes"]
         and sum((N-1-r)//451+1 for r in old)==source["after11_and41"]==68649185,
         "#3021 incoming count differs")
    lmod,left,lcost=wheel(LEFT,allowed)
    rmod,right,rcost=wheel(RIGHT,allowed)
    need((lmod,len(left),lcost,rmod,len(right),rcost)==(34757393,73728,78756,6900259,52800,55410),
         "wrong wheel budget")
    forward=sorted(join(lmod,left,rmod,right,N))
    reverse=sorted(join(rmod,right,lmod,left,N))
    need(forward==reverse and len(forward)==len(set(forward))==6343,"opposite traversal differs")
    eligible=[n for n in forward if all(n%p in allowed[p] for p in SECOND)]
    need(len(eligible)==5042 and all(0<=n<N and proj_check(n,A,D,gates) for n in eligible),
         "final necessary gate list differs")

    samples=[]
    for lo,hi in ((0,4096),(226523,230619),(386958347,386962443),(N-4096,N)):
        direct=[n for n in range(lo,hi) if proj_check(n,A,D,gates)]
        wanted=eligible[bisect_left(eligible,lo):bisect_left(eligible,hi)]
        need(direct==wanted,"direct residue sample differs")
        samples.append(dict(indices=[lo,hi],passing=direct))
    need(sorted(join(5,(0,4),11,(0,4),54))==
         [n for n in range(54) if n%5 in (0,4) and n%11 in (0,4)],"CRT wrap control differs")

    i=eligible[0]
    u=A+D*i
    bad=[p for p,values in gates.items() if KEY[0]*(A+D)%p not in values]
    need((i,u)==(228571,216180711359387090449745)
         and bad==[31,37,61,79,89] and 1 in old,
         "positive or incoming negative projection control differs")
    need(stock_check(stock*u,u)==(u,0) and stock_check(707,35)==(7,7),
         "exact divisor or partial-gcd controls differ")

    stream=sha256()
    nonunits=[]
    exact_hits=[]
    for n in eligible:
        u0=A+D*n
        e=E*u0
        need(el<=e<=eu and e%32==17 and e%THREE==ROOT17*(1+3**18)%THREE,
             "original height or signed exponent changed")
        g,r=stock_check(stock,u0)
        stream.update(canonical([n,g,r]))
        if g!=1:
            nonunits.append([n,g])
        if r==0:
            k,rem=divmod(dividend,e)
            need(rem==0,"stock divisor did not yield original N/e")
            exact_hits.append(dict(index=n,u=u0,e=e,k_sha256=digest(format(k,"x").encode())))
    need(not nonunits and not exact_hits,"singleton still has a stock hit")
    return dict(phase=9,key=KEY,branch="block31_singleton",upstream_commit=COMMIT,
                original_N_sha256=digest(format(dividend,"x").encode()),denominator=E,
                original_height=[el,eu],base_progression=source["base_progression"],
                before=68649185,after_nine_gates=6343,after_all_unit_gates=5042,
                index_residues=allowed,candidate_index_sha256=digest(canonical(eligible)),
                stock_test_sha256=stream.hexdigest(),stock_exact_hits=exact_hits,stock_nonunits=nonunits,
                status="excluded_by_exact_stock_nondivisibility",
                wheels=[dict(primes=LEFT,modulus=lmod,rows=len(left),crt_constructions=lcost),
                        dict(primes=RIGHT,modulus=rmod,rows=len(right),crt_constructions=rcost)],
                controls=dict(positive_projection=dict(index=i,u=u,actual_stock_gcd=1),
                              old_gates_only=dict(index=1,rejected_at=bad),direct_samples=samples,
                              injected_exact_divisor=True,partial_gcd_is_not_division=True))


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    args=p.parse_args()
    print(canonical(run(args.inputs)).decode(),end="")

