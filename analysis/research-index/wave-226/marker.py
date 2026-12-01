"""Rebuild all 43-target minimum refunds directly from the native exponent grid."""
from itertools import product
from json import loads
from pathlib import Path
import numpy as np

def labels(p,c,d,u,v):
    a=np.array([pow(3,c+2*j,p) for j in range(u)],dtype=np.int32)
    b=np.array([pow(5,d+18*j,p) for j in range(v)],dtype=np.int32)
    return (a[:,None]+b)%p

def native(c,d):
    target11=np.repeat(np.arange(11),71)
    target71=np.tile(np.arange(71),11)
    z11=labels(11,c,d,315,5)
    z71=labels(71,c,d,315,5)
    base=((z11[None,:,:]!=target11[:,None,None])
          &(z71[None,:,:]!=target71[:,None,None])).sum(axis=2,dtype=np.int32)
    row19=labels(19,c,d,315,1).ravel()
    row31=labels(31,c,d,315,1).ravel()
    choices19=[-1]+np.unique(row19).tolist()
    choices31=[-1]+np.unique(row31).tolist()
    assert len(choices19)==10 and len(choices31)==16
    z43=labels(43,c,d,21,7)
    kernel=(z43[:,:,None]==np.arange(43)).sum(axis=1,dtype=np.int32)
    ell,b=(958000,1004000) if (c+d)%2==0 else (934000,1002500)
    best=2**63
    total=0
    for q,r in product(choices19,choices31):
        old=base*((row19!=q)&(row31!=r))
        k=old.sum(axis=1)
        good=k>=1095
        total+=np.count_nonzero(good)
        if not np.any(good):
            continue
        reduced=old[good,:].reshape(-1,15,21).sum(axis=1,dtype=np.int32)
        hits=reduced@kernel
        n=7*k[good,None]
        assert np.array_equal(hits.sum(axis=1),n.ravel())
        means=43*10**6*(n-hits)//(42*n)
        gap=np.maximum(means-b,0)
        assert int(means.max())**3<2**63
        score=((means-ell)*gap**2//np.maximum(means,1)).sum(axis=1)
        best=min(best,int(score.min()))
    return best,total

rows=loads(Path("data/independent_all_marker_refund.json").read_text())
for row in rows:
    c,d=row["phi"]
    witness,count=native(c,d)
    assert witness==row["integer_v2"], (c,d,witness,row["integer_v2"])
    print(c,d,witness,count)
print("36 native minima match, physical choice weights remain separately pinned")
