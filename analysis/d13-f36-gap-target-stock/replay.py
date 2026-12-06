#!/usr/bin/env python3
from argparse import ArgumentParser
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

PINS={
"phase":"302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285",
"rectangle":"4dd990e6080b5956c81cb20e32674cbcef5341ca29629ad862d578aa1c539488",
"outside17":"fd5a1fe0e7226552f2fb65221b0a61207de56835a2b8338ad6435ebe5a8f68ee",
"odd_bound":"7963c8beef278fb1f040aee28b3533063de1554bd54fbcbf92dcf2c2b7e1a220",
"joint":"3f17b9e7b232571ffe6db72460cb1c090eb2f519b867532f9445033ad39d911a",
"joint_receipt":"993d641a002cc691caa6ab12a6c40da43bb59b3d275ad23f14b319ee9e4ffa8f"}

def need(ok,detail):
    if not ok:
        raise ValueError(detail)

def pin(path,key):
    data=path.read_bytes()
    need(sha256(data).hexdigest()==PINS[key],"wrong SHA "+key)
    return data

def ceil(n,d):
    return -((-n)//d)

def root(n,r,p,d):
    r%=p
    step=p
    for _ in range(1,d):
        r+=step*((n-r*r)//step*pow(2*r,-1,p)%p)
        step*=p
    need((r*r-n)%step==0,"bad root")
    return r

def signed_roots(n,p,d):
    units=[r for r in range(1,p) if r*r%p==n%p]
    need(len(units)==2,"wrong unit root count")
    return [root(n,r,p,d) for r in units]

def crt(a,p,b,q):
    return a+p*((b-a)*pow(p,-1,q)%q)

def signature(h,v,V,alpha):
    delta17=17**4*((70*pow(19,v+2,17)*h*pow(10,-1,17))%17)
    r=70*17*h*pow((212*(alpha//361))%361,-1,361)%361
    if v>=5:
        return delta17,0
    c=19**(v-2)*pow(2*(V//19)**2,-1,361)%361
    delta19=(19**v*((r+c*r*r)%361))%19**5
    return delta17,delta19

def quadratic_x(v,t_squared,H,scale,p,precision):
    power=p**precision
    ss=signed_roots(t_squared,p,precision)
    rows=sorted({(vv+tt)*pow(2*H*scale,-1,power)%power for vv,tt in product(v,ss)})
    need(len(rows)==4 and all(r%p for r in rows),"wrong four unit lanes")
    return rows

def get_lanes(h,H,K,T,V,alpha):
    p,q=17**3,19**4
    owners={}
    for v in range(3,13):
        d17,d19=signature(h,v,V,alpha)
        X=(V//17)**2+d17//17**2
        Y=(T//17)**2+d17//17**2
        r17=quadratic_x(signed_roots(X,17,3),Y,H,13,17,3)
        X=(V//19)**2+d19//19**2
        Y=T*T+d19
        r19=quadratic_x([19*r for r in signed_roots(X,19,3)],Y,H,221,19,4)
        need(all(((13*H*x+(K//17**2)*pow(13*x,-1,p))**2-
                   (V//17)**2-d17//17**2)%p==0 for x in r17),"17 direct Laurent mismatch")
        for x in r19:
            # The signed value V' is a 19-multiple, so mod 19^4
            # fixes its square through mod 19^5.
            u=(221*H*x+K*pow(221*x,-1,q))%q
            need(u%19==0 and (u*u-V*V-d19)%19**5==0,"19 direct Laurent mismatch")
        for x,y in product(r17,r19):
            a=crt(x,p,y,q)
            need(crt(y,q,x,p)==a,"CRT ordering mismatch")
            need(a not in owners,"unexpected clipped bucket collision")
            owners[a]=(v,d17,d19)
    need(len(owners)==160,"unexpected class count")
    return owners

def run(raw,phase,rect,out,odd,old):
    anchored=out["main"](raw,phase,rect)
    bounds={row["i"]:row["index_upper_bits"] for row in odd["bounds"]}
    need(bounds[2]==bounds[4]==73218,"wrong known-line height bound")
    need(anchored["anchors"]==old["anchors"]==[1694572635,337744603]
         and anchored["original_cuts"]==old["original_cuts"],"same-point controls changed")
    axes=loads(raw["axes.json"])
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    U,L,M,T,V,d,t,_,_=phase["anchor"](axes[0],A,S,B,g)
    alpha,beta=52*A,26*(U-B)
    F,G=phase["cyclo"](15504),phase["exact"](phase["cyclo"](139536),5302369)
    H,J=3**3124*G,3**19486*F
    N=phase["exact"](S,H*J)
    K=13*J*N
    ks=phase["exact"](t,H)
    need(N%17**2==0 and N%17**3 and N%19 and H%17 and H%19
         and phase["valuation"](V,19)==1 and alpha%361==0
         and phase["valuation"](H,3)==3124 and phase["valuation"](K,3)==19486
         and ks%3 and T%17**2 and V%17**2
         and pow(19,8,17)==1 and pow(19,4,17)!=1,
         "changed primitive units")
    L0,L1=(int(a,16) for a in loads(raw["bridge_case.json"])["bridge"])
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    a,b=ceil(J*N,17*t1),J*N//(17*t0)
    h=old["height_control"]["gap_quotient"]%6137
    need(h==1366 and signature(h,3,V,alpha)==(17**4,19**3),
         "wrong actual gap target from prior control")
    classes=get_lanes(h,H,K,T,V,alpha)
    step=17**3*19**4
    def domain(s):
        p=3**s
        split=ks*pow(221,-1,p)%p
        full=p*step
        return full,[(v,crt(x,step,y,p)) for x,(v,*_) in sorted(classes.items())
                     for y in (split,-split)]
    def ledger(s):
        full,rs=domain(s)
        return [(v,first,cnt)
                 for v,r in rs
                 for first in (r+full*ceil(a-r,full),)
                 if (cnt:=(b-first)//full+1)>0]
    s=1577
    full,rs=domain(s)
    clipped=ledger(s)
    count=sum(n for _,_,n in clipped)
    need(count==16231 and len(clipped)==320,"changed exact preterminal budget")

    # Independent direct CRT projection and descending interval endpoints.
    primes=[17**3,19**4,3**s]
    weights=[full//m*pow(full//m,-1,m) for m in primes]
    three=ks*pow(221,-1,primes[-1])%primes[-1]
    check=[]
    for r,(v,d17,d19) in classes.items():
        for z3 in (three,-three):
            rs0=sum(r0*C for r0,C in zip((r%primes[0],r%primes[1],z3),
                                        weights,strict=True))%full
            hi=b-(b-rs0)%full
            check.extend((x,v) for x in range(hi,a-1,-full))
    tests=sorted((first+full*i,v) for v,first,n in clipped for i in range(n))
    need(sorted(check)==tests and len(tests)==len({x for x,_ in tests})==count,
         "gap, duplicate or independent CRT mismatch")
    bucket_counts={v:0 for v in range(3,13)}
    slotted={v:sha256() for v in range(3,13)}
    whole=sha256()
    hits=[]
    nonunits=0
    for x,v in tests:
        bucket_counts[v]+=1
        e=17*x
        word=f"{x:x}|{v}\n".encode()
        whole.update(word)
        slotted[v].update(word)
        d17,d19=signature(h,v,V,alpha)
        r17=(13*H*x+(K//17**2)*pow(13*x,-1,17**3))%17**3
        r19=(221*H*x+K*pow(221*x,-1,19**4))%19**4
        need((r17*r17-(V//17)**2-d17//17**2)%17**3==0
             and (r19*r19-V*V-d19)%19**5==0,"wrong exact original stock residue")
        q,rem=divmod(N,e)
        D=gcd(N,e)
        need((rem==0)==(D==e),"scalar division and gcd disagree")
        nonunits+=D>17
        if rem==0:
            t1a,d1=J*q,H*e
            T1,V1=t1a-13*d1,t1a+13*d1
            delta=T1*T1-T*T
            R=beta-T1*T1
            need(t0<=t1a<=t1 and 0<T1<V1 and d1*t1a==S and q*e==N
                 and V1*V1-V*V==delta and L1*L1<=R<=L0*L0,
                 "true divisor needs literal height replay")
            hits.append(dict(e_hex=hex(e)[2:],q_hex=hex(q)[2:],
                             squares=[isqrt(z)**2==z for z in (R,R+alpha)]))
    need(not hits,"nonzero literal stock hits")
    kept=tests[1:]
    need(len(kept)==count-1 and tests[0] not in kept and set(tests)-set(kept)=={tests[0]},
         "omission control did not re-open one address")
    bad_x,bad_v=tests[0]

    # Remove the normalized gap target and relax to the direct valuation floors.
    p,q=17**2,19**2
    r17=quadratic_x(signed_roots((V//17)**2,17,2),(T//17)**2,H,13,17,2)
    r19=quadratic_x([19*z for z in signed_roots((V//19)**2,19,1)],T*T,H,221,19,2)
    R=p*q
    P=3**s
    relaxed=0
    for x,y,z in product(r17,r19,(three,-three)):
        start=crt(crt(x,p,y,q),R,z,P)
        relaxed+=max(0,(b-start)//(R*P)-ceil(a-start,R*P)+1)
    need(relaxed>count,"gap digits did not prune")

    # Replay the 17/19 local control within the original real height box.
    ctrl=old["height_control"]
    def sq(n):
        return (n*n-13*S)**2-T*T*n*n,n*n
    lo_num,lo_den=sq(t0)
    hi_num,hi_den=sq(t1)
    lo=max(L*L-L0*L0,ceil(lo_num,lo_den))
    hi=min(L*L-L1*L1,hi_num//hi_den)
    p,q=17**5,19**9
    rem=crt(17**4,p,19**3,q)
    delta=rem+p*q*ceil(lo-rem,p*q)
    checks=[isqrt(z)**2==z for z in (T*T+delta,V*V+delta,L*L-delta,M*M-delta)]
    need(lo<=delta<=hi and phase["hx"](delta)==ctrl["delta_sha256"]
         and checks==[False]*4,"old offset real box/square adverse changed")
    left,right=3,73219
    while right-left>1:
        mid=(left+right)//2
        if 70*17*1366*19**(mid+2)<2**73219:
            left=mid
        else:
            right=mid
    vcap=left
    need(70*17*1366*19**(vcap+2)<2**73219
         <=70*17*1366*19**(vcap+3),"bad exact gap height limit")
    count_near=lambda j: sum(n for _,_,n in ledger(j))
    return dict(receiver=U%2**32,anchors=old["anchors"],original_cuts=old["original_cuts"],
                family=dict(tau=19486,delta_v17=4,delta_v19_at_least=3,
                            delta_v3_at_least=6248+s,gap_h_mod6137=h,
                            gap_height_v19_cap=vcap),
                projected_residues=len(rs),cap_before_stock=count,
                neighbor_counts=[[j,count_near(j)] for j in (1576,1577,1578)],
                count_without_gap_digits_relaxed=relaxed,
                endpoints_x_sha=[phase["hx"](x) for x in (a,b)],
                projection_sha256=whole.hexdigest(),
                owner_rows=[[v,bucket_counts[v],slotted[v].hexdigest()] for v in range(3,13)],
                scalar_exact_hits=hits,partially_shared_stock_addresses=nonunits,
                omitted_control=dict(first_x_sha=phase["hx"](bad_x),owner=bad_v,
                                     N_mod_e_sha=phase["hx"](N%(17*bad_x)),remaining=len(kept)),
                separate_deeper_control=dict(real_height=True,delta_v3=phase["valuation"](delta,3),
                  delta_sha256=ctrl["delta_sha256"],literal_roots_T_V_L_M=checks))

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    for name in ("inputs","phase","rectangle","outside17","odd_bound","joint","joint_receipt"):
        parser.add_argument(name,type=Path)
    ar=parser.parse_args()
    mods={}
    for key in ("phase","rectangle","outside17"):
        path=getattr(ar,key)
        pin(path,key)
        mods[key]=run_path(str(path))
    pin(ar.joint,"joint")
    phase=mods["phase"]
    raw={n:phase["pin"](ar.inputs/n,sha) for n,sha in phase["PINS"].items()}
    index=loads(pin(ar.odd_bound,"odd_bound"))
    old=loads(pin(ar.joint_receipt,"joint_receipt"))
    results=run(raw,phase,mods["rectangle"],mods["outside17"],index,old)
    print(dumps(results,sort_keys=True,separators=(",",":")))
