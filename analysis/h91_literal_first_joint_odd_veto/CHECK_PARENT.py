"""Check the lower bound before discarding any next-depth child."""
from itertools import product
from pathlib import Path
from runpy import run_path

m=run_path(str(Path(__file__).with_name("h91_first_joint_odd_veto.py")))
E,S=m["E"],m["S"]
primes=(10079,161263,1523)
depths=(1,3,3)
periods=(5039,10079,761)
classes=[]
for p,depth,period in zip(primes,depths,periods):
    roots=m["row"](p,period)
    for e in range(1,depth+1):
        modulus=period*p**(e-1)
        assert m["pell"](S*modulus,p**e)==(1,0)
        for a in roots:
            assert m["read"](a,p,e)==0
            f,g=(m["read"](a+i*modulus,p,e+1) for i in (0,1))
            unit=(g-f)//p**e%p
            assert unit
            for i in (-2,2,3,p-1,p+2):
                assert m["read"](a+i*modulus,p,e+1)==(f+i*(g-f))%p**(e+1)
        if e<depth:
            roots=[m["child"](p,a,modulus,e) for a in roots]
    classes.append([(a,period*p**(depth-1)) for a in roots])
for chart,expected,n in [
  ((0,1),244732807847005285990161410,8),
  ((43494,811*1621),303215627873511341087450521959539,8),
  ((1191514535713,1516993464461),97490515554791269670454631645805380,4),
]:
    parents=set()
    for chosen in product(*classes):
        state=chart
        for c in chosen:
            state=m["join"](state,c)
            if state is None: break
        if state is not None: parents.add(state)
    assert len(parents)==n and min(a for a,_ in parents)==expected
    assert tuple(m["v_unit"](expected,p)[0] for p in primes)==depths
    print("all parents, no child deletions",chart,n,expected)
