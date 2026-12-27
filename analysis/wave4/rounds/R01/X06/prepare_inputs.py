"""Stage reproducibly pinned inputs for the R01 review, without code execution."""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import zipfile

HERE=Path(__file__).resolve().parent
ROUND=HERE.parent
WAVE=HERE.parents[2]
N2A="eb24e40d765d1a0129b92f494878d22613a6d346"


def prepare(root):
    code=root/"code"
    code.mkdir(parents=True,exist_ok=False)
    for path in (HERE/"code").iterdir():
        shutil.copyfile(path,code/path.name)
    census=WAVE/"codex/X00/periods_10000000.tsv"
    assert hashlib.sha256(census.read_bytes()).hexdigest()=="7c94c7a797a83574c09f9a090661590589db394baa9396d492583bee33eefc69"
    # Match GNU gzip -n, which created the approved input.
    with (code/"periods.tsv.gz").open("wb") as out:
        subprocess.run(["gzip","-n","-c",str(census)],stdout=out,check=True)
    with census.open() as rows, (code/"cubic_primes.txt").open("w") as out:
        next(rows)
        for line in rows:
            p,h,k,top,_,_=map(int,line.split())
            if p>473899:
                break
            if p%12==7 and top!=3 and h==k==(p-1)//2:
                print(p,file=out)
    n2a=subprocess.check_output(["git","-C",str(WAVE),"show",
                                 f"{N2A}:analysis/wave3/N2a/n2a_replay.py"])
    assert hashlib.sha256(n2a).hexdigest()=="308b607019a92fbd90a9e534e086c7d2135f4b9e1af2017cd07860343ce8a57f"
    (code/"n2a_replay.py").write_bytes(n2a)
    pins=code/"pins"
    pins.mkdir()
    with zipfile.ZipFile(ROUND/"S1-A-D-CRIT/code/replay.zip") as z:
        for name in ("orbit_round_table","orbit_upper","exact_small","exterior",
                     "mixed_projection","round_replay"):
            path=f"{name}.json"
            (pins/path).write_bytes(z.read(f"receipts/{path}"))
    pool=code/"pool_receipt_inputs"
    pool.mkdir()
    with zipfile.ZipFile(ROUND/"S2-A-D-INC/code/replay.zip") as z:
        for order in (49,81):
            (pins/f"factors{order}.json").write_bytes(z.read(f"W4_R01_S2_factors{order}.json"))
            (pins/f"norms{order}.txt").write_bytes(z.read(f"norms/norms{order}.txt"))
        (pool/"pool_cross.txt").write_bytes(z.read("receipts/pool_cross.txt"))
        for start in range(1,473900,10000):
            name=f"{start}-{min(start+9999,473899)}.json"
            (pool/name).write_bytes(z.read(f"receipts/pool_shards/{name}"))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root",type=Path)
    prepare(parser.parse_args().root)
