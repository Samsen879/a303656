import sys
from pathlib import Path
from hashlib import sha256

if len(sys.argv)!=2:
    raise SystemExit("usage: cover12.py evidence771")
D=Path(sys.argv[1]).resolve()
b=(D/"thirteenth.py").read_bytes()
assert sha256(b).hexdigest()=="f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916"
s=b.decode().split("\nh12,h13=",1)[0]
lo=s.index("\ndef thirteenth(")
hi=s.index("\nx=cut(s12,",lo)
s=s[:lo]+"\ndef thirteenth(*args): return 0\n"+s[hi:]

def patch(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)

patch('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)','groups=(2,)')
patch('    for j in (range(1) if mode=="--probe14" else range(p)):','    for j in (9,):')
patch('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
      '                    tracked(Q,B,v1,raw,F,a,ctl,H2,units,checked8)')
patch('    print("controls",g,{k:ctl[k] for k in "+-"},ctl["stats"],flush=True)','    pass')

cover12_rows=[]
def tracked(Q,B,v1,raw,F,a,ctl,H2,units,checked8):
    prev=ctl["n12"]
    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)
    key=tuple(t%p for t in v1)
    i,j,u,v,e=key
    c=(i+j)%p
    assert (u,v)==((3*j-i+2*e+4)%p,(7-5*i-2*j+4*e)%p)
    wanted=(0 if c==4 else p**33 if c==7 else p**30) if e==5 else (
             21*p**33 if e==9 and c==5 else 0)
    n=ctl["n12"]-prev
    assert n==wanted,(key,n,wanted)
    cover12_rows.append((key,n))

sys.argv=["thirteenth.py",*[str(D/f) for f in
          "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py tenth.py eleventh.py base205".split()]]
exec(s)
assert len(cover12_rows)==len({k for k,_ in cover12_rows})==p**3
h=r.digest(sorted(cover12_rows))
assert h=="d3ae1b9b31104c8c0352d89cfc3ebb03333825e4914f8187ad9533fd9cd92cc2"
print("COVER12", h, Counter(n for _,n in cover12_rows), sum(n for _,n in cover12_rows))
