import json
from pathlib import Path
from runpy import run_path
import sys,time

writes={}
def capture(path, data, *args, **kwargs):
    writes[path.name]=data
    return len(data)
Path.write_text=capture
mode=sys.argv[1]
if mode=="geometry":
    time.monotonic=lambda:0
    run_path("archive/agent_endpoint/independent_extension35803_check.py",run_name="__main__")
    result=json.loads(writes["independent_extension35803_check.json"])
    assert result["all_rows_verified"]==3802
else:
    from fractions import Fraction as F
    audits=((2,2,F(7,20)),(3,2,F(31,100)),(10,10,F(2869,600)))
    for r,k,bound in audits:
        sys.argv=["root_uniform_moment_audit.py",str(r),str(k)]
        run_path("archive/root_uniform_moment_audit.py",run_name="__main__")
        output=json.loads(writes[f"root_uniform_moment_r{r}_k{k}.json"])
        assert F(int(output["K_coupon_upper_ticks"]),int(output["rounding_grid"]))<bound
        print("dense exact moment verified",r,k)
