"""Transcribe the test schedules from the three public, pinned PR heads."""
import json
from itertools import combinations
from math import isqrt, prod
from pathlib import Path

BASE = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
P = 114399845016951322909879911366867541743002035181
Q = 67362697
MID = 426470542843260637225950707197
FACTORS = [3, 37, 41, 1627, Q, P]
REFS = [
    "076f8b201992910ffa1c3770bac71027b09fbcbe",
    "83a810294322e36348f5d3bcad016bd88f8e7895",
    "14e4bfb524dd3d4adcbcfc128ab9618fdee1a059",
]


def divisors(fs):
    return sorted(prod(s) for k in range(len(fs)+1) for s in combinations(fs,k))


def schedule(bases, periods, counts, pool):
    used = set()
    for period, count in zip(periods, counts, strict=True):
        mods = [m for m in pool if m not in used and all(pow(p,period,m)==1 for p in bases)]
        used.update(mods)
        yield period, mods, count


def case(ref, name, bases, mode, symmetry, stages, seed):
    if mode == "opposite-pair":
        p,q = bases
        ds = [d for d in divisors(FACTORS) if d%p==0 and d%q]
    else:
        fs = [f for f in FACTORS if f not in bases]
        ds = [d for d in divisors(fs) if symmetry=="none" or d*d<=prod(fs)]
    old, rows = 12, []
    for period, mods, count in stages:
        rows.append(dict(period=period, moduli=mods, count=count, lifts=list(range(period//old))))
        old = period
    return dict(id=name, source=REFS[ref], bases=bases, mode=mode,
                symmetry=symmetry, allocations=ds, seed_period=12, seed_count=seed, stages=rows)


def main():
    pool = []
    for p in range(2,3001):
        if all(p%d for d in range(2,isqrt(p)+1)):
            m=p
            while m<=3000:
                pool.append(m)
                m*=p
    pool.sort()
    cases = []
    for key,bases,periods,counts,extra in [
        ("37-41",[37,41],[120,360,2520,7560],[624,330,16,0],[]),
        ("37-q",[37,Q],[120,360],[24,0],[]),
        ("37-P",[37,P],[120,360,2520,5040],[612,888,20,0],[]),
        ("41-P",[41,P],[120,360,2520,5040],[544,256,2,0],[]),
        ("q-P",[Q,P],[120],[0],[]),
        ("41-q",[41,Q],[120,360,2520],[688,64,0],[]),
        ("37-P-common",[37,P],[120,360,2520,7560],[612,888,20,2],[15121]),
        ("41-P-common",[41,P],[120,360,2520,7560],[544,256,2,0],[]),
    ]:
        plan = list(schedule(bases,periods,counts,pool))
        if extra:
            plan.append((periods[-1],extra,0))
        cases.append(case(0,"2158-"+key,bases,"opposite-pair","swap-u",plan,192 if bases==[41,Q] else 96))
    cases.append(case(1,"2161-small",[37,41,Q],"signed","none",[
        (12,[2,3,4,5,7,8,9,13,16],224),
        (120,[11,25,31,32,61],41920),
        (360,[19,27,73,181],247680),
        (2520,[29,43,49,71,127,211,281,337,379,421,631,2521],43720),
        (5040,[17,64,113,241,1009],9138),
        (15120,[81,109,271,433,541,757,2161,7561,15121],1030),
        (30240,[97,128,673,2017,3361,30241],220),
        (151200,[1801,6301,401,701,1051,12601,1201,601,101,151],0),
    ],576))
    pool = [3,5,9,11,13,17,19,25,27,29,31,37,41,43,61,71,73,81,97,
        109,113,127,163,181,211,241,243,271,281,337,379,421,433,449,541,
        631,673,757,811,1009,2017,2161,2521,3361,4481,7561,15121,30241,45361]
    for key,bases,counts,extra in [
        ("37-41-P",[37,41,P],[192,40256,198156,32734,13376,300,70],[13441,12097,8641,641,20161,3457,2689,4481]),
        ("37-q-P",[37,Q,P],[104,11584,47676,20010,2593,138,19],[2689,13441,1153,449,641,20161,193,8641]),
        ("41-q-P",[41,Q,P],[112,20880,24864,4129,1307,361,40],[641,8641,193,13441,4481,2689,577]),
    ]:
        plan = list(schedule(bases,[12,120,360,2520,5040,15120,30240],counts,pool))
        plan.append((120960,extra,0))
        cases.append(case(2,"2162-"+key,bases,"signed","swap-u",plan,288))
    data = dict(
        format="n3-signed-ratio-cover-v1",baseline=BASE,model="literal-n3",factors=FACTORS,
        pocklington=[dict(n=10027833173,a=2,factors=[17029,21031]),
                     dict(n=37227880075679,a=2,factors=[3301,15643]),
                     dict(n=MID,a=2,factors=[10027833173,37227880075679]),
                     dict(n=P,a=2,factors=[MID])],
        cases=cases,
        obstructions=[dict(id="2158-period-5040",source=REFS[0],bases=[37,41],
            period=5040,allocation=2492419789,exponents=[4796,2387],
            modulus=1133297802769575799594508314805942729104635848370261460800,
            root=438333408131360475578840071258765470863069075319865438912)])
    Path(__file__).with_name("samples.json").write_text(json.dumps(data,indent=2)+"\n")

if __name__=="__main__":
    main()
