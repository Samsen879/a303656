from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import product
from json import loads
from math import ceil
from pathlib import Path
from runpy import run_path
import builtins
import sys

old = loads(Path("baseline-1454-slices.json").read_text())
assert [row["slice"] for row in old]==list(range(216))
pre = 7,19,31,11,71
marks = 43,127,883,211
candidates = defaultdict(dict)
slice_rows = {}

@cache
def coordinates(c,d,p,length):
    return ([pow(3,c+2*u,p) for u in range(315)],
            [pow(5,d+18*v,p) for v in range(length)])

def literal_rows(phase,target):
    c,d = phase
    source=[coordinates(c,d,p,5) for p in pre]
    tag=[coordinates(c,d,p,35) for p in marks]
    live=[]
    for u,v in product(range(315),range(5)):
        if any((a[u]+b[v])%p==t for (a,b),p,t in zip(source,pre,target)):
            continue
        for j in range(7):
            live.append(tuple((a[u]+b[v+5*j])%p for (a,b),p in zip(tag,marks)))
    return live

def audit_candidate(i,u,rv,s3,s4,dec,room,rows,k,phase,LL,RR):
    address=int(u),int(rv)
    assert i not in candidates[address]
    assert dec==s3-min(s3,s4)>0 and dec<=room and s4>=0
    target=LL[u]+RR[rv]
    actual=literal_rows(phase,target)
    assert len(actual)==7*k and Counter(actual)==Counter(map(tuple,rows.tolist()))
    candidates[address][i]=(s3,s4,dec)

def audit_slice(j,winner,vals,kscores,ri):
    total=0
    affected=0
    for (l,r),phase_values in candidates.items():
        c=int(ri[r])
        i=max(j,key=lambda a:(int(kscores[a][l,c]),-a))
        assert int(winner[l,c])==i
        if i in phase_values:
            s3,s4,dec=phase_values[i]
            assert dec==s3-s4
            total += s3-s4
            affected += 1
    assert total==vals[11]-vals[12]
    assert j not in slice_rows
    slice_rows[j]=vals[11],vals[11]-total,total,affected

def audit_finish(js,M):
    assert sum(map(len,candidates.values()))==156 and M==3220063
    assert len(js)==216 and len(slice_rows)==114
    all_rows=[]
    for r,j in enumerate(js):
        before,after,dec,n = slice_rows[j]
        assert before==int(old[r]["new"])
        all_rows.append((r,before,after,dec,n))
    assert sum(row[3]>0 for row in all_rows)==159
    assert sum(row[3] for row in all_rows)==13513706914306
    total=sum(row[2] for row in all_rows)
    largest=max(row[2] for row in all_rows)
    assert total==15641421317531544207558399 and largest==73280987802786772131906
    assert [r[0] for r in all_rows if r[2]==largest]==[35,143]
    assert all_rows[23][2]==all_rows[131][2]==73280987666011697411998
    caps=ceil(Fraction(total,216*100*M)),ceil(Fraction(largest,100*M))
    assert caps==(224883760290295,227576254883171)
    print("Independent literal aggregation",len(candidates),sum(map(len,candidates.values())),
          len(slice_rows),len(all_rows),*caps)
    for r,before,after,dec,n in all_rows:
        print("SLICE",r,before,after,dec,n)

def compile_hook(src,name,mode,*args,**kwargs):
    if name=="quad216":
        tail='exec(compile(src,"screen1440","exec"),{})'
        addon=r'''
from __main__ import audit_candidate,audit_slice,audit_finish
edit("        quad_rows[i].append((u,rv,dec))",
     "        quad_rows[i].append((u,rv,dec))\n"
     "        audit_candidate(i,u,rv,s0,s4,dec,room,rows,k,phase,LL,RR)")
edit("        out[j]=vals",
     "        audit_slice(j,winner,vals,kscores,ri)\n        out[j]=vals")
edit('    print("quad",up(sum(qq),100*216*M),up(max(qq),100*M))',
     '    print("quad",up(sum(qq),100*216*M),up(max(qq),100*M))\n    audit_finish(js,M)')
exec(compile(src,"screen1440","exec"),{
    "audit_candidate":audit_candidate,"audit_slice":audit_slice,"audit_finish":audit_finish})
'''
        assert src.count(tail)==1
        src=src.replace(tail,addon)
    return builtins.compile(src,name,mode,*args,**kwargs)

if __name__=="__main__":
    overlay=sys.argv[1]
    sys.argv=sys.argv[1:]
    run_path(overlay,init_globals={"compile":compile_hook})
    assert len(slice_rows)==114
