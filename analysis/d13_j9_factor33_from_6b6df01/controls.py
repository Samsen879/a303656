#!/usr/bin/env python3
"""Cold omission, duplicate and exact checkpoint-prefix controls."""
from argparse import ArgumentParser
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
from json import loads
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from checkpoint import authenticate,canonical,digest,emit,need


def reject(func,text):
    try:
        func()
    except ValueError as error:
        need(str(error)==text,f"unexpected rejection: {error}")
        return str(error)
    raise ValueError(f"did not reject: {text}")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--prior",type=lambda v:Path(v).resolve(),required=True)
    p.add_argument("--round24",type=lambda v:Path(v).resolve(),required=True)
    p.add_argument("--next32",type=lambda v:Path(v).resolve(),required=True)
    p.add_argument("--after3001",type=lambda v:Path(v).resolve(),required=True)
    p.add_argument("--last",type=lambda v:Path(v).resolve(),required=True)
    p.add_argument("receipts",nargs="+",type=Path)
    a=p.parse_args()
    old,state=authenticate(a)
    paths=sorted(a.receipts)
    need(len(paths)>=2,"need at least two actual seals")
    full=old.fold(paths,state)
    dropped=min(paths,key=lambda q:(loads(q.read_bytes())["addresses"],q.name))
    r=loads(dropped.read_bytes())
    lane=str(r["x_mod17"])
    omitted=old.fold([q for q in paths if q!=dropped],state)
    need(full["covered_count"]-omitted["covered_count"]==r["addresses"] and
         omitted["remaining_addresses"]-full["remaining_addresses"]==r["addresses"] and
         all(full["lanes"][k]==omitted["lanes"][k] for k in full["lanes"] if k!=lane) and
         {i:v for i,v in full["tile_sha256"].items() if i!=str(r["tile"])}==omitted["tile_sha256"] and
         full["whole_branch_gcd"] is omitted["whole_branch_gcd"] is None,
         "omission changed more than one actual tile")
    duplicate=reject(lambda:old.fold([*paths,dropped],state),"duplicate or noncanonical receipt")
    bad=deepcopy(r)
    seam=bad["primary"]["seams"][1]
    h=seam["product_sha256"]
    seam["product_sha256"]=("1" if h.startswith("0") else "0")+h[1:]
    mutation=reject(lambda:old.inspect(state,bad),"wrong scalar seam")
    padded=None
    if r["addresses"] < old.WIDTH:
        bad=deepcopy(r)
        bad["quarters"][0]["addresses"]+=1
        padded=reject(lambda:old.inspect(state,bad),"wrong exact class endpoints")
    part=min(17,len(paths)-1)
    with TemporaryDirectory() as directory:
        dest=Path(directory)
        for src in paths[:part]:
            (dest/src.name).write_bytes(src.read_bytes())
        need(old.verified_prefix(state,dest)==part,"resume read wrong prefix")
        lease=dest/"lease.json"
        boot=Path("/proc/sys/kernel/random/boot_id").read_text().strip()
        lease_raw=canonical(dict(boot_id=boot,end_monotonic_ns=1,initial_seconds=900,
                                 plan_sha256=digest(canonical(state[-1]))))
        lease.write_bytes(lease_raw)
        output=StringIO()
        with redirect_stdout(output):
            old.run_batch(SimpleNamespace(out=dest,lease=900,binary=None),state)
        guard=[loads(line) for line in output.getvalue().splitlines()]
        need(len(guard)==2 and guard[0]["start"]==part and guard[1]==dict(
            stop="guard",first_unsealed=part,cursor=state[-1]["slots"][part])
            and lease.read_bytes()==lease_raw and old.verified_prefix(state,dest)==part,
            "expired lease was renewed or the resume cursor moved")
        (dest/paths[0].name).unlink()
        prefix_reject=reject(lambda:old.verified_prefix(state,dest),
                             "resume receipts are not an exact canonical schedule prefix") if part>=2 else None
    emit(dict(omitted_file=dropped.name,omitted_addresses=r["addresses"],x_mod17=r["x_mod17"],indices=r["indices"],
              omitted_receipt_sha256=digest(dropped.read_bytes()),omitted_fold_sha256=digest(canonical(omitted)),
              duplicate_rejection=duplicate,mutation_rejection=mutation,padded_retile_rejection=padded,
              resume_prefix_tiles=part,resume_cursor=state[-1]["slots"][part],missing_prefix_rejection=prefix_reject,expired_guard_stop=guard[1],
              expired_lease_bytes_unchanged=True))
