#!/usr/bin/env python3
"""Pinned #3449 controls for parametric transport and menu activation."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from types import ModuleType
from sys import modules
import json

from ap_transport import (K,HERE,NEGATIVE,WITNESS,Rejected,activate,active_menu,
                          fixed_menu_hole,menu_growth,need,shift,verify,witness_at)

PRODUCER_PIN = "2d1c372330b21f7a532b53e3660e82c3739ac60b3d0928b3fad2f66ac8a0e612"

def producer():
    path=HERE/"make_certificates.py"
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==PRODUCER_PIN,"Wrong #3449 producer")
    modules["certificate_verifier"]=K
    mod=ModuleType("pinned_producer")
    mod.__file__=str(path)
    exec(compile(raw,str(path),"exec"),mod.__dict__)
    return mod

def tagged(P,first,step,last,labels,*,odd_part=False):
    proofs,rows={},[]
    for c,d in labels:
        t=activate(first,step,shift((c,d)))
        point=P.negative_certificate(first+step*t,[(c,d)],allow_q4=odd_part)
        K.verify(point)
        for p,node in point["prime_proofs"].items():
            need(proofs.setdefault(p,node)==node,"Incompatible producer prime witness")
        rows.append(dict(at=t,row=point["rows"][0]))
    return dict(schema=NEGATIVE,claim="RESTRICTED_NO_WHEN_ACTIVE",
                ap=dict(first=first,step=step,last_index=last),
                declared_labels=[list(x) for x in labels],rows=rows,prime_proofs=proofs)

def reject(cert):
    try:
        verify(cert)
    except Rejected as err:
        return str(err)
    raise RuntimeError("Incorrect certificate accepted")

def body(x):
    return (json.dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()

def build():
    P=producer()
    native29=tagged(P,29,81,None,[(0,0)])
    anchor=tagged(P,19,9,None,[(1,0)])
    delayed=tagged(P,3,9,None,[(0,1)])
    singleton=tagged(P,4,7,1,[(1,1)],odd_part=True)
    need(delayed["rows"][0]["at"]==singleton["rows"][0]["at"]==1,"Bad exact activation controls")
    need(native29["rows"][0]["row"]["e"]==3,"Wrong authentic exponent")
    need(anchor["rows"][0]["row"]["e"]==1,"Wrong boundary exponent")
    need(anchor["prime_proofs"]==native29["prime_proofs"],"The authentic Lucas proof was not shared")

    zero_family=dict(schema=WITNESS,first=19,step=9,a=0,b=0,c0=3,d0=0,dc=1,dd=0)
    positive_family=dict(zero_family,a=3)
    second28=dict(zero_family,c0=1,d0=2,dc=0)
    need(witness_at(zero_family,0)==(28,3,0) and witness_at(second28,0)==(28,1,2),
         "Lost a shift-28 boundary witness")
    for family in (zero_family,positive_family,second28):
        n,c,d=witness_at(family,0)
        K.verify(P.representation(n,family["a"],family["b"],c,d))

    rejected={}
    wrong=deepcopy(native29)
    wrong["ap"]["step"]=27
    rejected["coarse_period_crosses_into_square"]=reject(wrong)
    K.verify(P.representation(83,9,0,0,0))
    need(83==29+2*27,"Wrong coarse-period countercontrol")

    wrong=deepcopy(delayed)
    wrong["rows"][0]["at"]=0
    rejected["anchor_before_activation"]=reject(wrong)
    wrong=deepcopy(delayed)
    wrong["rows"][0]["at"]=2
    rejected["valid_residue_at_wrong_later_anchor"]=reject(wrong)
    wrong=deepcopy(singleton)
    wrong["ap"]["last_index"]=2
    rejected["single_active_target_extended"]=reject(wrong)
    K.verify(P.representation(18,1,3,1,1))

    growth=menu_growth(19,9,1)
    need(growth==[dict(label=[0,2],shift=26,at=1),
                  dict(label=[1,2],shift=28,at=1),dict(label=[3,0],shift=28,at=1)],
         "Unexpected authentic menu boundary")
    zero_at_boundary=dict(schema=NEGATIVE,claim="RESTRICTED_NO_WHEN_ACTIVE",
                         ap=dict(first=19,step=9,last_index=1),declared_labels=[[1,2],[3,0]],
                         rows=[dict(at=1,row=dict(c=c,d=d,kind="ODD_PART_3",v2=0))
                               for c,d in ((1,2),(3,0))],prime_proofs={})
    rejected["zero_at_first_activation"]=reject(zero_at_boundary)

    # The whole genuine old menu at height 3 consists of shift 2. Its
    # valid transported failure on 8+9t cannot replace the growing menu.
    old=sorted(active_menu(3))
    need(old==[(0,0)],"Wrong frozen inventory")
    freeze=tagged(P,8,9,None,old)
    invalid=deepcopy(freeze)
    invalid["claim"]="ORIGINAL_COUNTEREXAMPLE_AP"
    del invalid["declared_labels"]
    invalid["ap"]["last_index"]=0
    need({(x["row"]["c"],x["row"]["d"]) for x in invalid["rows"]}==active_menu(3),
         "Naive frozen-menu test did not pass")
    K.verify(P.representation(8,0,0,1,1))
    rejected["frozen_old_menu_promoted"]=reject(invalid)
    wrong=deepcopy(invalid)
    wrong["ap"]["last_index"]=None
    rejected["infinite_original_menu_with_finite_rows"]=reject(wrong)

    bad_family=dict(schema=WITNESS,first=2,step=6,a=0,b=0,c0=0,d0=0,dc=1,dd=1)
    residue_samples=[witness_at(bad_family,k)[0] for k in range(3)]
    need(residue_samples==[2,8,34] and all(n%6==2 for n in residue_samples[:2]),
         "Two-point adversary incorrect")
    rejected["only_two_initial_congruences"]=reject(bad_family)

    # A CRT obstruction for the full *fixed* snapshot at height 28;
    # both 28 labels share the same certified inert prime.
    frozen28=[list(cd) for cd in sorted(active_menu(28))]
    distinct=sorted({shift(tuple(cd)) for cd in frozen28})
    primes=[7,11,19,23,31,43,47,59]
    need(len(distinct)==len(primes),"Wrong frozen-28 menu")
    Lucas={}
    for p in primes:
        P.add_prime(p,Lucas)
    hole=fixed_menu_hole(19,9,frozen28,dict(zip(distinct,primes,strict=True)),Lucas)
    need(len(hole["rows"])==9 and len(distinct)==8,"Lost a fixed-menu label")
    subfirst,substep=(int(hole["ap"][k]) for k in ("first","step"))
    need(subfirst>=19 and subfirst%9==19%9 and substep%9==0,"Wrong CRT subprogression")
    need({r["row"]["p"] for r in hole["rows"] if shift((r["row"]["c"],r["row"]["d"]))==28}
         =={"59"},"Wrong shared shift-28 prime")

    fixtures={"authentic_29":native29,"boundary_ap":anchor,"delayed_activation":delayed,
              "bounded_single_active":singleton,"zero_family":zero_family,
              "positive_family":positive_family,"second_zero_28":second28,
              "frozen_scope":freeze,"fixed_menu_hole":hole,"invalid_frozen_menu":invalid}
    accepted={name:verify(cert) for name,cert in fixtures.items() if name!="invalid_frozen_menu"}
    report=dict(accepted=accepted,rejected=rejected,activation_growth=growth,
                boundary_target=28,boundary_zero_labels=[[1,2],[3,0]],
                shortcut_counterexample=8,two_point_false_sample=residue_samples,
                fixed_menu_num_labels=9,fixed_menu_distinct_shifts=8)
    return report,fixtures

def main():
    p=ArgumentParser()
    p.add_argument("--expect",type=Path)
    p.add_argument("--emit",type=Path)
    opts=p.parse_args()
    report,fixtures=build()
    raw=body(report)
    if opts.emit:
        opts.emit.mkdir()
        for name,cert in fixtures.items():
            (opts.emit/(name+".json")).write_bytes(body(cert))
        (opts.emit/"expected.json").write_bytes(raw)
    if opts.expect:
        need(opts.expect.read_bytes()==raw,"Parametric replay receipt differs")
    print(raw.decode(),end="")

if __name__ == "__main__":
    main()
