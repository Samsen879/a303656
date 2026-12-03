#!/usr/bin/env python3
"""Rebuild and test a batch with genuine #3449 controls."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from types import ModuleType
import json
import sys

from dag_verifier import K,SCHEMA,HERE,Rejected,analyze,natural,require

PRODUCER_PIN = "2d1c372330b21f7a532b53e3660e82c3739ac60b3d0928b3fad2f66ac8a0e612"

def producer():
    path = HERE/"make_certificates.py"
    raw = path.read_bytes()
    require(sha256(raw).hexdigest()==PRODUCER_PIN,"Wrong #3449 producer")
    sys.modules["certificate_verifier"] = K
    mod = ModuleType("pinned_producer")
    mod.__file__ = str(path)
    exec(compile(raw,str(path),"exec"),mod.__dict__)
    return mod

def text(x):
    return (json.dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()

def authentic(P):
    n = 741506
    prefix = [(c,d) for c,d,_ in K.original_menu(59673)]
    return (
        P.negative_certificate(n,prefix),
        P.negative_certificate(29,[(0,0)]),
        P.negative_certificate(5,[(0,0)],allow_q4=True),
        P.representation(n,354,746,10,4),
        P.representation(2,0,0,0,0),
        P.representation(28,0,0,1,2),
        P.representation(28,0,0,3,0),
        P.representation(47083,115,184,0,0),
    )

def compact(claims):
    nodes,roots,primes = [],[],{}
    exact,anchors = {},{}
    def add(m,payload,period=0):
        kind = payload["kind"]
        signature = tuple(sorted(payload.items()))
        key = (m,signature)
        if key in exact:
            return exact[key]
        index = len(nodes)
        exact[key] = index
        group = (signature,m%period) if period else None
        parent = anchors.get(group)
        if parent is None:
            nodes.append(dict(m=str(m),**payload))
        else:
            nodes.append({"m":str(m),"kind":"CONGRUENT_NO","from":parent})
        if group is not None:
            anchors[group] = index
        return index
    for cert in claims:
        K.verify(cert)
        n,claim = natural(cert["n"]),cert["claim"]
        goal = dict(n=str(n),claim=claim)
        bindings = []
        if claim=="REPRESENTATION":
            c,d = natural(cert["c"]),natural(cert["d"])
            goal["label"] = [c,d]
            m = n-3**c-5**d
            i = add(m,dict(kind="SUM2",a=cert["a"],b=cert["b"]))
            bindings.append([c,d,i])
        else:
            if claim=="RESTRICTED_NO":
                goal["declared_labels"] = cert["declared_labels"]
            for p,witness in cert["prime_proofs"].items():
                require(primes.setdefault(p,witness)==witness,"Different producer witness")
            for row in cert["rows"]:
                c,d = natural(row["c"]),natural(row["d"])
                m = n-3**c-5**d
                if row["kind"]=="INERT_ODD":
                    p,e = natural(row["p"]),natural(row["e"])
                    payload,period = dict(kind="INERT_ODD",p=str(p),e=e),p**(e+1)
                else:
                    t = natural(row["v2"])
                    payload,period = dict(kind="ODD_PART_3",v2=t),2**(t+2)
                i = add(m,payload,period)
                bindings.append([c,d,i])
        roots.append(dict(goal=goal,bindings=bindings))
    return dict(schema=SCHEMA,prime_proofs=primes,nodes=nodes,roots=roots)

def rejected(cert,goals=None):
    try:
        analyze(cert,goals)
    except Rejected as exc:
        return str(exc)
    raise RuntimeError("Accepted an invalid DAG")

def results():
    P = producer()
    original = authentic(P)
    extra = [P.negative_certificate(110,[(0,0)]),
             P.negative_certificate(191,[(0,0)])]
    batch = compact((*original,*extra))
    goals = [x["goal"] for x in batch["roots"]]
    accepted,flat = analyze(batch,goals,audit_v1=True)
    require(len(flat)==10 and accepted["transports"]>0,"The native DAG did not exercise transport")
    prefix = batch["roots"][0]
    pair_ids = {tuple(x[:2]):x[2] for x in prefix["bindings"]}
    require(pair_ids[(1,2)]==pair_ids[(3,0)],"Original shift-28 failure not shared")
    zeros = [batch["roots"][i]["bindings"][0][2] for i in (4,5,6)]
    require(len(set(zeros))==1 and natural(batch["nodes"][zeros[0]]["m"])==0,"Zero proofs not shared")

    # The authentic 29 -> 110 -> 191 transport chain uses residues 27,108,189.
    chain = compact([original[1],*extra])
    require([x["kind"] for x in chain["nodes"]]==["INERT_ODD","CONGRUENT_NO","CONGRUENT_NO"]
            and chain["nodes"][2]["from"]==1,"Expected a genuine two-edge transport")
    analyze(chain,audit_v1=True)

    rejected_cases = {}
    truncated = deepcopy(prefix)
    truncated["bindings"]=[x for x in truncated["bindings"] if x[:2]!=[3,0]]
    # A set of shifts cannot see the lost label, because (1,2) survives.
    def shifts(rows):
        return {3**natural(x[0])+5**natural(x[1]) for x in rows}
    require(shifts(truncated["bindings"])==shifts(prefix["bindings"]),"Naive alias control failed")
    bad = deepcopy(batch)
    bad["roots"][0] = truncated
    rejected_cases["shift_set_collapses_28"] = rejected(bad,goals)

    bad = deepcopy(bad)
    bad["roots"][0]["goal"]["declared_labels"]=[
        x for x in bad["roots"][0]["goal"]["declared_labels"] if x!=[3,0]]
    # The self-described smaller claim is valid; external authority still asks for both.
    analyze(bad,audit_v1=True)
    rejected_cases["both_lists_shrunk_against_external_goal"] = rejected(bad,goals)

    bad = compact([P.negative_certificate(741506,[(1,2)])])
    bad["roots"].append(dict(goal=dict(claim="RESTRICTED_NO",n="28",declared_labels=[[1,2]]),
                             bindings=[[1,2,0]]))
    require(shifts(bad["roots"][0]["bindings"])==shifts(bad["roots"][1]["bindings"]),
            "Naive shift-only cache control failed")
    K.verify(original[5])
    rejected_cases["shift_only_cache_at_zero"] = rejected(bad)

    # Coarse period 3^3 preserves divisibility, but erases the next digit.
    invalid = compact([original[1],extra[0]])
    invalid["nodes"][1]["m"]="81"
    invalid["roots"][1]["goal"]["n"]="83"
    require((81-27)%27==0 and K.exact_v(81,3)==4,"Naive inert transport control failed")
    K.verify(P.representation(83,9,0,0,0))
    rejected_cases["coarse_inert_transport"] = rejected(invalid)

    bad = compact([original[2],P.negative_certificate(9,[(0,0)],allow_q4=True)])
    require(bad["nodes"][1]["kind"]=="CONGRUENT_NO","Expected odd-part transport")
    bad["nodes"][1]["m"]="1"
    bad["roots"][1]["goal"]["n"]="3"
    require((1-3)%2==0,"Naive odd-part transport control failed")
    K.verify(P.representation(3,1,0,0,0))
    rejected_cases["coarse_odd_part_transport"] = rejected(bad)

    bad = deepcopy(chain)
    bad["nodes"][1]["from"]=1
    rejected_cases["self_reference"] = rejected(bad)

    return dict(original_controls=len(original),additional_exact_roots=len(extra),
                shared_shift28_failure=pair_ids[(1,2)],shared_zero=zeros[0],
                accepted=accepted,naive_accepts=["shift_set_collapses_28",
                    "shift_only_cache_at_zero","coarse_inert_transport","coarse_odd_part_transport"],
                rejected=rejected_cases),batch,goals,invalid

def main():
    p = ArgumentParser()
    p.add_argument("--expect",type=Path)
    p.add_argument("--emit",type=Path,help="new directory for the compact fixtures")
    args = p.parse_args()
    report,cert,goals,invalid = results()
    if args.emit:
        args.emit.mkdir()
        for name,data in dict(certificate=cert,goals=goals,invalid=invalid,expected=report).items():
            (args.emit/(name+".json")).write_bytes(text(data))
    body = text(report)
    if args.expect:
        require(args.expect.read_bytes()==body,"Replay receipt differs")
    print(body.decode(),end="")

if __name__=="__main__":
    main()
