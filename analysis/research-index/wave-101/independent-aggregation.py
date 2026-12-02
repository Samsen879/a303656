from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from json import dumps, loads
from math import ceil
from runpy import run_path
import builtins
import sys

baseline = loads(Path("baseline-1447-slices.json").read_text())
assert [row["slice"] for row in baseline] == list(range(216))
right_addresses = {}
phase_profiles = {}
tested = {}
audit_rows = {}

assert all(pow(9,63,p)==1 and pow(5,126,p)==1 for p in (43,127,883))

def audit_right(i, bi, ri):
    right = defaultdict(list)
    for r, (shape,target) in enumerate(zip(bi,ri)):
        right[int(shape)].append(int(target))
    # Repeated target classes represent distinct literal RR addresses.
    assert sum(map(len,right.values())) == len(ri) == 24211
    right_addresses[i] = right

def audit_candidate(i,r,s0,d2,s3,d3):
    key = i,int(r)
    assert key not in tested and 0<=d2<=s0 and s3>=0
    s2 = s0-d2
    snew = min(s2,s3)
    assert d3>0 and d3==s2-snew and d2+d3==s0-snew
    tested[key] = (s0,s2,s3,snew,d3)

def audit_phase(i,inv,back,more,nb):
    left = defaultdict(list)
    for a,s in enumerate(inv):
        left[int(s)].append(a)
    assert sum(map(len,left.values()))==len(inv)==133
    records = []
    for at,r in enumerate(back):
        d = int(more[r])
        if d:
            _,_,_,_,verified = tested[i,int(r)]
            assert verified==d
            l,h = divmod(at,nb)
            records.append((left[l],right_addresses[i][h],int(r),d))
    phase_profiles[i] = records

def audit_slice(js, winner, vals, kscores, np):
    correction = 0
    tested_mass = defaultdict(int)
    for i in js:
        for left,targets,r,d in phase_profiles[i]:
            address = np.ix_(left,targets)
            expected = np.full((len(left),len(targets)),js[0],dtype=np.uint8)
            high = kscores[js[0]][address].copy()
            for j in js[1:]:
                scores = kscores[j][address]
                better = scores>high
                high[better] = scores[better]
                expected[better] = j
            assert np.array_equal(expected,winner[address])
            mult = int(np.count_nonzero(expected==i))
            tested_mass[i,r] += mult
            correction += mult*d  # exact Python ints, no NumPy dot product
    assert correction==vals[10]-vals[11]
    audit_rows[js] = vals[10],vals[10]-correction,correction,sum(tested_mass.values())

def audit_finish(js, M):
    assert len(tested)==416
    assert len(audit_rows)==114 and len(js)==216 and M==3220063
    results = []
    for r,j in enumerate(js):
        old,new,d,n = audit_rows[j]
        assert old==int(baseline[r]["new"])
        results.append((r,old,new,d,n))
    n_total = sum(row[2] for row in results)
    n_max = max(row[2] for row in results)
    assert sum(row[3]>0 for row in results)==159
    assert [row[0] for row in results if row[2]==n_max]==[35,143]
    assert sum(row[3] for row in results)==318483976772193280
    bounds = ceil(Fraction(n_total,216*100*M)),ceil(Fraction(n_max,100*M))
    assert bounds==(224883760290489,227576254883743)
    print("Independent literal aggregation",len(tested),len(audit_rows),len(results),*bounds)
    for r,old,new,d,n in results:
        print("SLICE",r,old,new,d,n)

def compile_hook(src,name,mode,*args,**kwargs):
    if name == "screen416":
        tail = 'exec(compile(src,"screen1440","exec"),{})'
        addon = r'''
from __main__ import audit_right, audit_candidate, audit_phase, audit_slice, audit_finish
edit("    right_profiles.append(ub)", "    right_profiles.append(ub)\n    audit_right(i,bi,ri)")
edit("            more[r]=max(0,s2-up_score(envelope(m,J3)))",
     "            s3=up_score(envelope(m,J3))\n"
     "            more[r]=max(0,s2-s3)\n"
     "            audit_candidate(i,r,int(out[r]),int(cuts[r]),s3,int(more[r]))")
edit("    triple_counts.append((tested,int((more>0).sum())))",
     "    triple_counts.append((tested,int((more>0).sum())))\n"
     "    audit_phase(i,inv,back,more,keys[i][5])")
edit("        out[j]=vals", "        audit_slice(j,winner,vals,kscores,np)\n        out[j]=vals")
edit('    print("triple",*nums)', '    print("triple",*nums)\n    audit_finish(js,M)')
exec(compile(src,"screen1440","exec"),{
    "audit_right":audit_right,"audit_candidate":audit_candidate,"audit_phase":audit_phase,
    "audit_slice":audit_slice,"audit_finish":audit_finish})
'''
        assert src.count(tail)==1
        src=src.replace(tail,addon)
    return builtins.compile(src,name,mode,*args,**kwargs)

if __name__ == "__main__":
    overlay = sys.argv[1]
    sys.argv = sys.argv[1:]
    run_path(overlay,init_globals={"compile":compile_hook})
    assert len(audit_rows)==114
