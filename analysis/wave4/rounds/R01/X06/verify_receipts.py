"""Verify the R01 evidence index and the exact concatenation of sandbox results."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def main():
    archived=json.loads((HERE/"review.json").read_text())
    reviews={row["check"]:row for row in archived}
    rows=[json.loads(line) for line in (HERE/"REPLAY.jsonl").read_text().splitlines()]
    receipts={row["check"]:row for row in rows}
    assert len(archived)==len(reviews)==len(rows)==len(receipts)
    assert set(reviews)==set(receipts)
    for check,receipt in receipts.items():
        assert all(receipt[k]==v for k,v in reviews[check].items())
        assert receipt["image"].endswith("5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016")
        for name,digest in receipt["files"].items():
            path=HERE/name
            if path.is_file():
                assert sha256(path.read_bytes()).hexdigest()==digest

    def passed(name):
        receipt=receipts[name]
        assert receipt["exit"]==0 and not receipt["stderr"],name
        return receipt["stdout"]

    def structured(prefix):
        return [json.loads(passed(name)) for name in sorted(reviews) if name.startswith(prefix)]

    def ceiling(x):
        return -(-(x*10**6).numerator//(x*10**6).denominator)

    coarse=structured("coarse-")
    divisor=structured("divisor-fixed-")
    assert tuple(sum(row[k] for row in coarse) for k in ("count","rounds","pairs"))==(332397,77648,53393428)
    assert tuple(sum(row[k] for row in divisor) for k in ("count","rounds"))==(332397,77648)
    assert ceiling(sum(Fraction(row["totals"][0],10**18) for row in coarse))==892035
    assert ceiling(sum(Fraction(row["numerator"],row["denominator"]) for row in divisor))==981198
    for n,count in enumerate((7429,6350,6350,7417)):
        row=json.loads(passed(f"s1-prefix-class-{n}"))
        assert row["min_survivors_by_prefix"][-1]==count and row["assignments"]==662501

    wronskian=Counter()
    for shard in structured("wronskian-scan-"):
        wronskian.update(shard["counts"])
    assert wronskian==dict(orders=1554,order_degrees=19350,nonempty_coset_pairs=1916091,
                           degree_cell_checks=34051653)
    names=[k for k in reviews if k.startswith(("cubic-head-","cubic-full-")) and k!="cubic-full-0000"]
    grids=[line for k in names for line in passed(k).splitlines()]
    grids.sort(key=lambda line:json.loads(line)[0])
    primes=[json.loads(line)[0] for line in grids]
    assert len(primes)==len(set(primes))==3547 and sum(p-2 for p in primes)==802823279
    payload="".join(line+"\n" for line in grids).encode()
    assert sha256(payload).hexdigest()=="82f26cc63f03d27b30d3cddd966621f7c9c299cdf92c146cf0ebd878e217a89a"

    matrix=json.loads(passed("mixed315-known"))["residual"]
    block_count=0
    for name in sorted(k for k in reviews if k.startswith(("mixed315-9-","mixed315-25-"))):
        row=json.loads(passed(name))
        matrix=[a-b for a,b in zip(matrix,row["costs"])]
        block_count+=row["blocks"]
    assert block_count==19
    assert matrix==[118,118,118,3,118,7,42,115,63,79,61,53,80,52,
                    116,48,91,51,70,81,63,119,55,10,119,5,119,119]

    catalogues=structured("catalogue-full-")
    assert [n for row in catalogues for n in range(row["start"],row["end"]+1,2)]==list(range(1,32768,2))
    panels=[{tuple(item) for row in catalogues for item in row[label]} for label in ("forward","reverse")]
    expected=("128f5f5679e3adcb7e7111d44965f7e5c0ceaff9cb9553aa06b179ae6b8563ac",
              "8e76c00745edc15206a5e0da236e8830cb8a57dc999c357626d42645732e4047")
    assert (*map(len,panels),len(panels[0]&panels[1]),len(panels[0]|panels[1]))==(3147,3140,2493,3794)
    for panel,digest in zip(panels,expected):
        contents="".join(" ".join(map(str,row))+"\n" for row in sorted(panel)).encode()
        assert sha256(contents).hexdigest()==digest

    unions=structured("b0-unions-")
    assert sum(row["assignments"] for row in unions)==7800716
    expected_unions=((1205,38417,43790),(1673,48713,52878),
                     (1701,49329,53739),(1398,42663,48657))
    for parity,expected_scores in enumerate(expected_unions):
        part=[row for row in unions if row["parity"]==parity]
        assert sorted(row["z7"] for row in part)==list(range(7))
        assert tuple(max(row["scores"][i] for row in part) for i in range(3))==expected_scores
        sharp=[row for row in part if row["scores"][2]==expected_scores[2]]
        assert sum(row["ties"][2] for row in sharp)==(21,18,1,7)[parity]
        if parity==2:
            assert [row["five_witness"] for row in sharp]==[[0,6,0,23,0]]
    shapes=structured("b0-shape-")
    assert tuple(sum(row[k] for row in shapes) for k in ("nine","ten","confined"))==(313600,8780800,216)
    assert min(row["minimum"] for row in shapes)==10

    for name in reviews:
        if name.startswith(("pin-","frozen-n2a-","b0-")) or name in (
            "distortion_controls","coverage_head","incidence_attainments","ordered_collisions",
            "cubic_samples","mixed315-zero","wronskian-witness","memo_controls","memo_divisors",
            "memo-odd-million","memo-chen-six","pool-receipts","sharp-endpoint-assembly",
            "s1-first-round","s3-first-exception","s3-named-residuals","b0_rows","b0_lifts",
        ):
            passed(name)
    print(f"PASS: exact R01 aggregates and {len(receipts)} indexed attempts")
    print("Attempt exit counts",dict(Counter(row["exit"] for row in rows)))


if __name__=="__main__":
    main()
