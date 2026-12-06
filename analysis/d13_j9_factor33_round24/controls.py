#!/usr/bin/env python3
"""Replay an actual receipt omission, seam mutation, duplicate and resume cursor."""
from argparse import ArgumentParser
from copy import deepcopy
from json import loads
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from round24 import authenticate,canonical,digest,emit,fold,inspect,need,verified_prefix


def rejected(f,expected):
    try:
        f()
    except ValueError as error:
        need(str(error)==expected,f"unexpected rejection: {error}")
        return str(error)
    raise ValueError(f"control did not reject: {expected}")


def main(args):
    state=authenticate(SimpleNamespace(prior=args.prior.resolve()))
    paths=sorted(args.receipts)
    need(len(paths)>=2,"controls require two actual seals")
    full=fold(paths,state)
    dropped=paths[0]
    r=loads(dropped.read_bytes())
    name=str(r["tile"])
    lane=str(r["x_mod17"])
    omitted=fold(paths[1:],state)
    need(full["covered_count"]-omitted["covered_count"]==r["addresses"]
         and omitted["remaining_addresses"]-full["remaining_addresses"]==r["addresses"]
         and all(full["lanes"][k]==omitted["lanes"][k] for k in full["lanes"] if k!=lane)
         and {i:v for i,v in full["tile_sha256"].items() if i!=name}==omitted["tile_sha256"]
         and full["whole_branch_gcd"] is omitted["whole_branch_gcd"] is None,
         "omission altered more than the real selected tile")
    q=deepcopy(r)
    seam=q["primary"]["seams"][1]
    old=seam["product_sha256"]
    new=("0" if old[0]!="0" else "1")+old[1:]
    seam["product_sha256"]=new
    mutation=rejected(lambda:inspect(state,q),"wrong scalar seam")
    duplicate=rejected(lambda:fold([*paths,dropped],state),"duplicate or noncanonical receipt")

    part=min(11,len(paths)-1)
    with TemporaryDirectory() as temp:
        dest=Path(temp)
        for path in paths[:part]:
            (dest/path.name).write_bytes(path.read_bytes())
        need(verified_prefix(state,dest)==part,"actual prefix failed resume preflight")
        (dest/paths[0].name).unlink()
        if part>=2:
            prefix_reject=rejected(lambda:verified_prefix(state,dest),
                                   "resume receipts are not an exact canonical schedule prefix")
        else:
            prefix_reject=None
    emit(dict(omitted_file=dropped.name,indices=r["indices"],x_mod17=r["x_mod17"],
              omitted_receipt_sha256=digest(dropped.read_bytes()),omitted_fold_sha256=digest(canonical(omitted)),
              mutated_last_scalar_sha256=[old,new],mutation_rejection=mutation,duplicate_rejection=duplicate,
              resume_prefix_tiles=part,resume_cursor=state[-1]["slots"][part],missing_prefix_rejection=prefix_reject))


if __name__=="__main__":
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("--prior",required=True,type=Path)
    ap.add_argument("receipts",nargs="+",type=Path)
    main(ap.parse_args())
