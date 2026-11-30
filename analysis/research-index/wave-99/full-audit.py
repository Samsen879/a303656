import json
from math import ceil
from fractions import Fraction
from pathlib import Path
from runpy import run_path
import sys

def audit(frame, event, result):
    if (event != "return" or frame.f_code.co_name != "run"
            or frame.f_code.co_filename != "screen1440"):
        return
    sys.setprofile(None)
    data, g = frame.f_locals, frame.f_globals
    M, R = g["M"], g["R"]
    assert (M, R) == (3220063,10**20)
    old = [data["out"][j][9] for j in data["js"]]
    new = [data["out"][j][10] for j in data["js"]]
    delta = [a-b for a,b in zip(old,new)]
    assert len(old)==len(new)==216 and min(delta)==0 and sum(d>0 for d in delta)==159
    assert (sum(old),sum(delta),sum(new)) == (
        15641422393918328298680785,757889293612014800,15641421636029034686665985)
    assert sorted(set(old))[-2:]==[73280993619009639742620,73280996071006191054645]
    assert max(new)==73280989903780501662171
    assert [j for j in range(216) if new[j]==max(new)]==[23,131]
    assert delta[23]==delta[131]==6167225689392474
    before = [ceil(Fraction(sum(old),216*100*M)),ceil(Fraction(max(old),100*M))]
    after = [ceil(Fraction(sum(new),216*100*M)),ceil(Fraction(max(new),100*M))]
    assert before==[224883775765992,227576280560369]
    assert after==[224883764869477,227576261407869]
    assert [j for j,s in enumerate(old) if s>100*M*(before[1]-1)]==[23,131]
    final_candidates = [j for j,s in enumerate(old) if s>100*M*after[1]]
    assert len(final_candidates)>2
    bounds = [M*int(d.max()) for d in g["deltas"]]
    assert len(bounds)==36 and max(bounds)<2**63
    print("audit final strict candidates",final_candidates)
    print("audit maximum new dot-product guard",max(bounds))
    print("audit exact ceilings",before,after)
    print("audit 216 rows",json.dumps(list(zip(old,new)),separators=(",",":")))

screen = Path(sys.argv[1])
sys.argv = sys.argv[1:]
sys.setprofile(audit)
run_path(str(screen),run_name="__main__")
assert sys.getprofile() is None
