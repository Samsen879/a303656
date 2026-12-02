"""Capture each completed native chart while preserving the exact upstream stdout."""
import ast
from hashlib import sha1
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
path=here/'sources/1148/k5pair15.py'
blob=path.read_bytes()
assert sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest()=='4df616aa144322821f23b304a6f690781f18ea4a'
s=blob.decode()
mode=sys.argv.pop(1)
side=Path(sys.argv.pop(1))
assert mode in ('full','resume','selected')
selection=set(sys.argv.pop(1).split(',')) if mode=='selected' else set()
done={}
shape=set()
rep={}
if mode=='resume':
    prior=Path(sys.argv.pop(1))
    for line in prior.read_text().splitlines():
        scan,last,_ = ast.literal_eval(line)
        done[scan[2]]=(scan,last)
        [(c,_)]=scan[6]
        if c:
            shape.add((c,scan[3]))
        else:
            rep.update({(scan[2],True):True,(scan[2],False):True})
    assert 0<len(done)<211

def patch(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)

patch("    m=p**11\n    eta2=",'''    if h in complete:
        return
    m=p**11
    eta2=''')
patch('    if all(c for c,k in H):return',
      '    if all(c for c,k in H):\n        capture(scans[-1],None)\n        return')
anchor='needle="    stats, bundle = Counter(), []"'
patch(anchor, '''old_note='    print("C14",row,flush=True)'
assert s.count(old_note)==1
s=s.replace(old_note,old_note+'\\n    capture(scans[-1],led15[-1])')
'''+anchor)
anchor='ns=dict(adapted=s,meta={},scans=[],byq={},native=native,original=original)'
patch(anchor,'''assert lift.count('raw15ctl=set()')==1
lift=lift.replace('raw15ctl=set()','raw15ctl=set(ordinary_seen)')
assert lift.count('led15=[]')==1
lift=lift.replace('led15=[]','led15=list(previous_terminal)')
ns=dict(adapted=s,meta={},scans=list(previous_scans),byq={},native=native,original=original,
        capture=capture,complete=complete,ordinary_seen=ordinary_seen,previous_terminal=previous_terminal,independent_gate=selection)
''')
if mode=='selected':
    patch(r'    meta[h]=(anc,q0)\n    if False:',
          r'    meta[h]=(anc,q0)\n    if h not in independent_gate:')
    s=s[:s.index("\nr,meta,scans,rows=")]
    s+='\nassert {x[2] for x in ns["scans"]}==selection\n'
    s+='assert {x[0] for x in ns["led15"]}==selection\n'
with side.open('w',buffering=1) as out:
    def capture(scan,last):
        sys.stdout.flush()
        print(repr((scan,last,sys.stdout.buffer.tell())),file=out,flush=True)
    exec(compile(s,str(path),'exec'),dict(
        capture=capture,complete=set(done),ordinary_seen=shape,selection=selection,
        previous_scans=[x for x,y in done.values()],
        previous_terminal=[y for x,y in done.values() if y is not None]))
