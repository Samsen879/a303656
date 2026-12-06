#!/usr/bin/env python3
"""Bounded exact factor-side control for the authenticated j=9 (1,17) row."""
from argparse import ArgumentParser
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
from resource import RLIMIT_AS,RUSAGE_CHILDREN,getrusage,setrlimit
from subprocess import run
from time import perf_counter
from runpy import run_path
from types import SimpleNamespace

EXPECTED_EDGES=((30,31),(31,33))
ENGINE="f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608"
INTERFACE="a9f119ed5441603d602bd3068de4d7ba80a4a6eb3dcaf1c3a9692ec76e144dce"
DEGREE=4096
SLICE=DEGREE**2+17
WORKER_CAP=128*1024**2
INTERFACE_PATH=Path(__file__).with_name("native_window.py")
if sha256(INTERFACE_PATH.read_bytes()).hexdigest()!=INTERFACE:
    raise ValueError("unpinned native window interface")
w=SimpleNamespace(**run_path(str(INTERFACE_PATH)))


def prepared(args):
    with w.pinned_file(args.projection,w.PROJECTION_PIN) as z:
        archive=w.member(z,"qp3_cross_phase_receipt.json",
                         "82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034")
    with w.pinned_file(args.stock_seal,w.J10_PIN) as z:
        route=w.member(z,"evidence/signed_route.json",
                       "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551")
        raw=dict(w.member(z,"evidence/stocks.json",
                          "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))
    stock=w.order_stocks(raw)
    w.need(w.digest(raw[31].encode())==w.BLOCK31,"wrong block-31 target")
    profile=w.GateProfile(w.F,dict(route["gate_data"]))
    row=next(r for r in archive["windows"] if [r["s"],r["phase"]]==[1,17])
    window=w.Window.from_original(9,1,17,archive["root"]["17"],archive["root_modulus"])
    lanes=w.lane_plan(window,profile,stock)
    w.need(w.archived_projection(window,row)==1960786626833143,"wrong j=9 projection")
    w.need(lanes.edges==EXPECTED_EDGES and lanes.blocks==(31,) and (window.a%9,window.b%9)==(5,0),
           "the mixed-pair proof requires the two declared edges and the signed mod-9 class")
    w.need((window.a%32,window.b%32)==(17,0),"wrong original two-adic sign")
    return window,lanes,stock


def parameters(window):
    bound=isqrt(isqrt(w.EU//w.Q))+1
    upper=isqrt(window.physical[1])
    w.need((bound,upper)==(296728550909,373968869097284),"wrong factor bounds")
    w.need(w.F*bound**3>w.EU and all(w.ORDERS[i]%32==16 for i in (30,31,33)),
           "the two-prime cap or order valuation has changed")
    p31=w.crt(w.crt(17,32,5,9),32*9,1,323)
    classes={30:(1,2*w.ORDERS[30]),31:(p31,32*9*323),33:(1,2*w.ORDERS[33])}
    out={}
    for label,(residue,step) in classes.items():
        first=residue+step*w.ceildiv(bound-residue,step)
        count=1+(upper-first)//step
        w.need(count>0 and first-step<bound<=first<=first+(count-1)*step<=upper<first+count*step,
               "incorrect inclusive smaller-factor interval")
        out[label]=dict(residue=residue,step=step,first=first,count=count,last=first+(count-1)*step)
    return bound,upper,out


def product_call(binary,modulus,first,step,n,degree):
    w.need(1<=n and degree&(degree-1)==0 and degree>0 and n//degree<=degree+1,
           "invalid interpolation schedule")
    t=perf_counter()
    proc=run(["prlimit",f"--as={WORKER_CAP}:{WORKER_CAP}","--",str(binary.resolve())],
             input=f"{modulus} {first} {step} {n} {degree}\n",text=True,capture_output=True,timeout=30,check=True)
    elapsed=perf_counter()-t
    hits=[]
    rows=proc.stdout.splitlines()
    for line in rows[:-1]:
        word,i,d=line.split()
        i,d=int(i),int(d)
        w.need(word=="HIT" and 0<=i<n and gcd(first+step*i,modulus)==d>1,"invalid reported factor hit")
        hits.append([i,d])
    word,actual,used,groups,tail,common,value=rows[-1].split()
    value=int(value,16)
    w.need((word,int(actual),int(used),int(groups),int(tail))==("END",n,degree,n//degree,n%degree),
           "interpolation protocol changed the interval")
    w.need(0<=value<modulus and gcd(value,modulus)==int(common) and (bool(hits)==(int(common)!=1)),
           "invalid modular product or unit certificate")
    return value,hits,elapsed


def packed_plan(n,d,bits):
    # A coefficient has at most d+1 summands, each below 2**(2*bits).
    words=(2*bits+(d+1).bit_length()+63)//64
    jobs=w.ceildiv(n,d*d)
    return dict(jobs=jobs,charged_degree_slots=jobs*d,block_bits=bits,
                words_per_coefficient=words,
                max_packed_input_bytes=(2*d+2)*words*8,max_denominator=d*d+d)


def verify(args):
    base=Path(__file__).resolve().parent
    for path,pin in ((base/"fast_progression.cpp",ENGINE),(base/"native_window.py",INTERFACE)):
        w.need(sha256(path.read_bytes()).hexdigest()==pin,"unpinned source")
    window,lanes,stocks=prepared(args)
    bound,upper,choices=parameters(window)
    selected=choices[31]
    first,step,modulus=selected["first"],selected["step"],stocks[31]
    n=SLICE
    last=first+step*(n-1)
    w.need(n<selected["count"] and DEGREE**2+DEGREE<bound and modulus.bit_length()==3635,
           "the declared first factor subwindow is unavailable")
    # Full exact factor product uses 4096 degree-4096 blocks and the
    # last 17 direct scalar factors. Nothing touches the u stream.
    value,hits,t=product_call(args.binary,modulus,first,step,n,DEGREE)
    # Disjoint quarter-classes produce the same result with degree 2048.
    pieces=[]
    reconstructed_hits=[]
    split_time=0.0
    for r in range(4):
        count=1+(n-1-r)//4
        residue,found,spent=product_call(args.binary,modulus,first+step*r,4*step,count,DEGREE//2)
        pieces.append((count,residue))
        reconstructed_hits.extend([4*i+r,d] for i,d in found)
        split_time+=spent
    folded=1
    for _,residue in pieces:
        folded=folded*residue%modulus
    w.need(sum(k for k,_ in pieces)==n and folded==value and sorted(reconstructed_hits)==sorted(hits),
           "disjoint quarter-classes did not reproduce the full factor product")
    # Independent scalar controls at both literal factor endpoints.
    for start in (0,n-257):
        sample,_,_=product_call(args.binary,modulus,first+step*start,step,257,16)
        direct=1
        for i in range(start,start+257):
            direct=direct*(first+step*i)%modulus
        w.need(sample==direct,"scalar endpoint control failed")
    schedules={
        str(d):{str(i):packed_plan(c["count"],d,stocks[i].bit_length())
                for i,c in choices.items()}
        for d in (4096,8192,16384,32768)
    }
    prefix_visits,unclipped_words,_=lanes.prefix_stats(0,window.n-1)
    return dict(key=[1,17],phase=9,edges=lanes.edges,block31_sha256=w.BLOCK31,
                min_factor_bounds=[bound,upper],min_factor_cover={str(i):c for i,c in choices.items()},
                verified_factor_subwindow=dict(block=31,planned_side="p31 is smaller",
                    unit_excludes_either_side=True,
                    first=first,last=last,inclusive=True,step=step,addresses=n,
                    product_sha256=w.digest(format(value,"x").encode()),gcd=gcd(value,modulus),
                    exact_hits=hits,degree=DEGREE,quarters=[n for n,_ in pieces]),
                packed_work_lower_bound=dict(prefix_visits=prefix_visits,words=unclipped_words),
                prospective_schedules=schedules,
                measured=dict(single_seconds=t,quarter_seconds=split_time,child_peak_rss_kib=getrusage(RUSAGE_CHILDREN).ru_maxrss,
                              worker_address_space_cap_mib=128),
                native_window_status="unresolved")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--projection",required=True,type=Path)
    parser.add_argument("--stock-seal",required=True,type=Path)
    parser.add_argument("--binary",required=True,type=Path)
    parser.add_argument("--expect",type=Path,help="compare the deterministic receipt")
    args=parser.parse_args()
    result=verify(args)
    if args.expect:
        receipt={k:v for k,v in result.items() if k!="measured"}
        w.need(w.canonical(receipt)==args.expect.read_bytes(),"deterministic receipt mismatch")
    print(w.canonical(result).decode(),end="")
