"""Verify the complete compact two-sign receipt, optionally refolding all raw spools."""
from argparse import ArgumentParser
from hashlib import sha256
from collections import Counter
from math import gcd, isqrt, prod
import json
from pathlib import Path
import runpy

PLAN = "d1ce9d2799bf08099566708fb4e156ea6e99f9558d91d4892ba7a76c9cea0450"
ORDERED = {(1, 1): (1778, 310876106), (1, 17): (1778, 310870792)}
THIS = Path(__file__).resolve().parent

def digest(raw):
    return sha256(raw).hexdigest()

def check_support(rank, stock, rows):
    total=prod(stock.values())
    orders={idx:order for idx,order,_,_ in rank["residual_blocks"]}
    assert set(stock)==set(orders)=={29,30,31,32,33,35}
    assert total.bit_length()==35505 and stock[31].bit_length()==3635
    for idx,order in orders.items():
        r=stock[idx]
        assert gcd(total//r,r)==1 and pow(3,order,r)==1
        for p in range(2,order+1):
            if order%p==0 and all(p%q for q in range(2,isqrt(p)+1)):
                assert gcd(pow(3,order//p,r)-1,r)==1
        if idx!=31:
            assert order%9==0
    for id_,residue in (((1,1),4),((1,17),5)):
        row=rows[id_]
        assert row["cover"]["blocks"]==[31]
        assert row["native"][0]%9==residue and row["native"][1]%9==0

def independent(parts, batch, rows, stock, report):
    modulus=stock[31]
    files={}
    for part in parts:
        assert part.is_dir()
        for p in part.glob("*.clip.json"):
            raw=p.read_bytes()
            ident, row, atoms=batch["check_receipt"](raw,PLAN,rows,stock)
            assert ident not in files, "duplicate clip scope"
            files[ident]=raw,row,atoms
    assert len(files)==3556
    for published in report["windows"]:
        key=tuple(published["key"]); row=rows[key]; a,b,n=row["native"]
        start=0
        u_end=e_end=None
        count=Counter()
        values={}
        visits=[0]*4
        commit=[]
        whole=1
        for i in range(1778):
            raw,rec,atoms=files[(key,i)]
            a0,a1=rec["index"]
            assert a0==start and a1>=a0
            if i:
                assert rec["u"][0]==u_end+b and rec["e"][0]==e_end+batch["F"]*b
            start=a1+1;u_end,e_end=rec["u"][1],rec["e"][1]
            whole=whole*int(rec["product"],16)%modulus
            for t,(c,z) in atoms.items():
                count[t]+=c
                values[t]=values.get(t,1)*z%modulus
            visits=[a+b for a,b in zip(visits,rec["visits"],strict=True)]
            commit.append([i,digest(raw),rec["stream_sha256"][0]])
        assert start==n and u_end==a+b*(n-1) and e_end==batch["F"]*u_end
        assert visits==row["visits"]==published["visits"]
        assert dict(count)=={t:z for t,_,_,_,z in row["masks"] if z}
        assert published["atoms"]==[[t,c,format(values[t],"x")] for t,c in sorted(count.items())]
        assert sum(count.values())==published["terminal"]
        assert whole==prod(values.values())%modulus==int(published["whole_product"],16)
        assert gcd(whole,modulus)==1
        assert digest(batch["canonical"](commit))==published["clip_commitment_sha256"]


def main():
    assert __debug__, "enable assertions"
    p = ArgumentParser(description=__doc__)
    p.add_argument("--budget", type=Path, required=True)
    p.add_argument("--batch", type=Path, required=True)
    p.add_argument("--spools", type=Path, nargs="+")
    a = p.parse_args()
    batch = runpy.run_path(str(a.batch))
    plan_raw = (THIS / "plan.json").read_bytes()
    assert digest(plan_raw) == PLAN
    rank, windows, _ = batch["pinned_budget"](a.budget)
    rows, stock = batch["validate_plan"](batch["read_json"](plan_raw), rank, windows)
    check_support(rank, stock, rows)
    raw = (THIS / "merged.json").read_bytes()
    report = batch["read_json"](raw)
    assert report["plan_sha256"] == PLAN and report["unique_clips"] == 3556
    assert {tuple(w["key"]) for w in report["windows"]} == set(ORDERED)
    for w in report["windows"]:
        assert (w["clips"], w["terminal"]) == ORDERED[tuple(w["key"])]
        assert w["clips"] == w["expected_clips"] and w["terminal"] == w["expected_terminal"]
        assert w["complete"] and w["whole_gcd"] == "1" and w["status"] == "excluded"
        assert w["missing"] == [] and w["cover"] == [31]
        assert sum(n for _, n, _ in w["atoms"]) == w["terminal"]
    if a.spools:
        independent(a.spools,batch,rows,stock,report)
        refolded = batch["merge"](PLAN, rows, stock, a.spools)
        assert batch["canonical"](refolded) == raw
    print("J11_S1_COMPLETE", digest(raw), 3556, sum(v[1] for v in ORDERED.values()), "1", "1")

if __name__ == "__main__":
    main()
