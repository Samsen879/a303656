"""Adversarial subprocess tests, plus independent integer oracles."""
from copy import deepcopy
from itertools import product
import json
from math import gcd, prod
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
SOURCE = json.loads((ROOT/"samples.json").read_text())
PYTHON = [sys.executable, "-O", str(ROOT/"verify.py")]


def bad(name, mutate, message, flags=("--case","2158-37-41")):
    c = deepcopy(SOURCE)
    mutate(c)
    with tempfile.TemporaryDirectory() as d:
        file = Path(d)/"bad.json"
        file.write_text(json.dumps(c))
        r = subprocess.run(PYTHON+[str(file),*flags], capture_output=True, text=True, timeout=30)
    if not (r.returncode==1 and message in r.stderr):
        raise RuntimeError(f"{name}: {r.returncode}\n{r.stdout}\n{r.stderr}")
    print("REJECT OK",name,flush=True)


def fresh_period(data):
    stage = data["cases"][0]["stages"][0]
    stage["period"] = 132
    stage["lifts"] = list(range(11))


def oracle():
    # No verifier imports, orbit tables or masks.
    case = next(c for c in SOURCE["cases"] if c["id"]=="2161-small")
    bases = case["bases"]
    r = prod(SOURCE["factors"])
    C = (3**540+5**270+7986363-3**113-5**200)//(441*39929)
    n = 25000**2*49*39929*C

    def ratio(row,m):
        return prod(pow(p,a if j==0 else -a,m)
                    for j,(p,a) in enumerate(zip(bases,row)))%m

    rows = {}
    for d0 in case["allocations"]:
        d = bases[0]*d0
        e = r//d
        rows[d] = {row for row in product(range(12),repeat=3)
                   if (t:=ratio(row,112))%8==1 and t%7 in (3,5,6) and (d*t-e)%112==0}
    assert sum(map(len,rows.values()))==576

    # Brute force stage 12 and the complete Cartesian lift to 120.
    old = 12
    for stage in case["stages"][:2]:
        new = stage["period"]
        tests = [(m,{(2*v)**2%m for v in range(m)}) for m in stage["moduli"]]
        for d,kept in rows.items():
            e = r//d
            out = set()
            for row in kept:
                for full in product(*(range(a,new,old) for a in row)):
                    for m,ss in tests:
                        t = ratio(full,m)
                        if (4*n*t-(d*t-e)**2)%m not in ss:
                            break
                    else:
                        out.add(full)
            rows[d] = out
        assert sum(map(len,rows.values()))==stage["count"]
        old = new
    print("ORACLE OK #2161 seed, period 12 and full Cartesian lift to 120",flush=True)

    # Check the scaling identity on actual powers in every original allocation.
    p,q,s = bases
    for d0 in case["allocations"]:
        e0 = r//(p*q*s*d0)
        for left in product((False,True),repeat=3):
            exponents = (1,2,4)
            A = prod(f**(a+1) for f,a,L in zip(bases,exponents,left) if L)
            B = prod(f**(a+1) for f,a,L in zip(bases,exponents,left) if not L)
            X,Y = d0*A,e0*B
            k = prod(f**a for f,a in zip(bases,exponents))
            signed = [a if L==(j==0) else -a-2 for j,(a,L) in enumerate(zip(exponents,left))]
            assert X*Y==r*k and gcd(X,Y)==1
            for m in (16,49,112,15121):
                h = q*s*pow(B,-1,m)%m
                t = ratio(signed,m)
                d,e = p*d0,q*s*e0
                assert (t-k*h*h)%m==0
                assert (d*t-e-h*(X-Y))%m==0
                assert (4*n*t-(d*t-e)**2-h*h*(4*n*k-(X-Y)**2))%m==0
    print("ORACLE OK scaling on 64 signed allocations at 4 moduli",flush=True)


if __name__=="__main__":
    bad("period",fresh_period,"invalid period")
    bad("omitted lift",lambda d:d["cases"][0]["stages"][0]["lifts"].pop(1),"missing or invalid lift")
    bad("duplicate lift",lambda d:d["cases"][0]["stages"][0]["lifts"].__setitem__(1,0),"missing or invalid lift")
    bad("omitted allocation",lambda d:d["cases"][8]["allocations"].pop(),"allocation domain incomplete")
    bad("unproved symmetry",lambda d:d["cases"][0].__setitem__("symmetry","swap-bases"),"unsupported side symmetry")
    bad("symmetry applied to wrong domain",lambda d:d["cases"][8].__setitem__("symmetry","swap-u"),"allocation domain incomplete")
    bad("nonunit signed denominator",lambda d:d["cases"][8]["stages"][0]["moduli"].append(41),"nonunit denominator")
    bad("false count",lambda d:d["cases"][0]["stages"][0].__setitem__("count",0),"count 624 != 0")
    bad("truncated cover",lambda d:d["cases"][0]["stages"].pop(),"does not claim final emptiness")
    bad("bad persistent square",lambda d:d["obstructions"][0].__setitem__("root",0),"square witness")
    bad("missing prime proof",lambda d:d["pocklington"].pop(),"missing large-prime certificate")
    bad("missing named case",lambda d:d["cases"].pop(),"incomplete or altered sample-suite scope",("--suite",))
    oracle()
