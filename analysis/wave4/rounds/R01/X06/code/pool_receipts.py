"""Reconcile the two archived pool receipt streams without running author code."""
from fractions import Fraction
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json

ZIP_FILES=Path("code/pool_receipt_inputs")
LIMIT=473899
FIELDS=("spectral_budget","relative_variance","largest_atom_to_mean")
COUNTS=("quotients","parent_quotients","skew_parent_quotients","sharp_union_intervals")


def inert_primes():
    selected=bytearray(b"\1")*(LIMIT+1)
    for value in range(2,isqrt(LIMIT)+1):
        if selected[value]:
            selected[value*value::value]=bytes((LIMIT-value*value)//value+1)
    return [p for p in range(7,LIMIT+1,4) if selected[p]]


def main():
    raw=(ZIP_FILES/"pool_cross.txt").read_bytes()
    assert sha256(raw).hexdigest()=="25ea3b6d5ced02fe40c91504c52feea3db30051344df2fad6324ddc82b862233"
    groups={}
    primes=[]
    for line in raw.splitlines():
        p,*row=map(int,line.split())
        primes.append(p)
        if row==[0]:
            continue
        assert len(row)==34
        groups.setdefault((p-1)//10000,[]).append((p,row))
    assert primes==inert_primes() and len(primes)==19789
    totals=[0]*5
    for batch in range(48):
        start=batch*10000+1
        finish=min(start+9999,LIMIT)
        claimed=json.loads((ZIP_FILES/f"{start}-{finish}.json").read_text())
        assert claimed["low"]==start and claimed["high"]==finish
        batch_rows=groups[batch]
        sums=[sum(row[i] for _,row in batch_rows) for i in range(4)]
        observed=sums+[len(batch_rows)]
        assert dict(zip(COUNTS+("primes_with_quotient_top_checked_once",),observed))==claimed["counts"]
        totals=[a+b for a,b in zip(totals,observed)]
        for i,key in enumerate(FIELDS):
            rows=[(p,row[4+10*i:14+10*i]) for p,row in batch_rows]
            entries=[(Fraction(v[0],v[1]),[p,*v[2:]]) for p,v in rows if v[1]]
            score,witness=max(entries,key=lambda entry: entry[0])
            assert score==Fraction(*claimed["maxima"][key])
            assert witness==claimed["witness"][key]
    assert totals==[339196,19451274,12915868,283720086,15389]
    print(json.dumps(dict(primes=len(primes),shards=48,first_witness_matches=144,
                          counts=dict(zip(COUNTS,totals)),eligible=totals[-1])))


if __name__=="__main__":
    main()
