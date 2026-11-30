import sys
from hashlib import sha256
from pathlib import Path

if len(sys.argv)<3:
    raise SystemExit("usage: next_chart.py replay9_p15.py evidence771 [--cert]")
b=Path(sys.argv.pop(1)).read_bytes()
assert sha256(b).hexdigest()=="3185bc88d1d852e8daa880a48f6e56a2c58be12055be41ca49b244a608aa06a5"
source=b.decode()
target=(4,1)+(0,)*7
fingerprint="8f1395c58b6703dc5a82c5271ea54a15b4d16d1b8cfbe71b143b27883131e194"
tag="        fourteenth(Q,X,V,B,D,H,A,shifted,q,N1,chi,raw,F,a,ctl,ev)"
def patch(a,b):
    global source
    assert source.count(a)==1,a
    source=source.replace(a,b)
anchor="needle='    ctl"
t="        if q0==target and r.digest(tuple(sorted(P.items())))==fingerprint: "+tag.strip()
def inject(a,b):
    return ("s=s.replace("+repr(a)+","+repr(b)+")").replace("\\","\\\\")+"\n"
cnt="    n=0\n    for q,N1,*_ in blocks(gate,d,P,m):"
rec='    ctl["stats"][B.rank,D.rank,H.rank,d,deg,n]+=1'
patch(anchor,inject(tag,t)+inject(cnt,cnt.replace("    n=0","    n=0\n    parts13=0")+"\n        parts13+=1")
      +inject(rec,"    record13(q0,P,n,parts13,B,D,H,d)\n"+rec)+anchor)
patch("    assert q==(a+b+3)*(a+4*b-3)%p","    packet.append((q0,q,tuple(sorted(P.items())),tuple(sorted(G.items()))))")
patch("    old14.append((typ,q0,tuple(sorted(P.items()))))","    old14.append((typ,q0,tuple(sorted(P.items()))))")
i=source.index("\ndef finish(")
j=source.index("\nexec(s)",i)
source=source[:i]+r'''
def finish(a,X,origin,n,w):
    assert (a,X,origin)==((1,47,9,0),(41,32,3,0,5),target)
    assert n*w==p**33 and len(old14)==len(packet)==len(new15)==121
    assert len({ab for _,_,ab in new15})==121
    assert all(c==(u+v+8)*(u+4*v)%p for _,c,(u,v) in new15)
    assert sum(t[-2]*t[-1] for t,_,_ in old14)==p**36
    C=sorted((u,v,c) for _,c,(u,v) in new15)
    print("PAIR15",r.digest(C),flush=True)
    print("NEW-CHART15",r.digest(packet),r.digest([(q,c) for q,c,*_ in packet]),
          sum(c==0 for _,c,_ in new15)*p**37,flush=True)
    for v,c in [((435253187520,512550433,95951353,18717116,120727304),0),
                ((348124770034,703894267,131771225,25705229,358319),3)]:
        _,x=raw(a,v,15)
        f=F(x,p**15)
        assert len(f)==33 and not any(t%p**14 for t in f)
        assert f[28]==c*p**14
        if not c: assert not any(f)
        print("CONTROL15",r.digest(x),[(i,t//p**14) for i,t in enumerate(f) if t],x,flush=True)
    old14.clear()
'''+source[j:]
packet=[]
charts13=[]

def record13(q0,P,n,parts,B,D,H,d):
    if n:
        wt=p**(25-3*B.rank-2*D.rank-H.rank)
        charts13.append((q0,r.digest(tuple(sorted(P.items()))),
                         (B.rank,D.rank,H.rank,d,max(map(sum,P)),parts),n,wt))

source=source.replace('raise AssertionError("missing sheet")',r'''
assert len(charts13)==len({c[:2] for c in charts13})==211
assert len(packet)==121
print("CENSUS13",Counter(c[2:] for c in charts13),
      sum(c[-2]*c[-1] for c in charts13),r.digest(sorted(charts13)))
''')
exec(source)
