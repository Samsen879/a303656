# k50_quartic.py
from pathlib import Path
import sys

prior, ancestor, stack = sys.argv[1:4]
which = int(sys.argv[4])
bank = int(sys.argv[5]) if len(sys.argv)>5 else -1
assert which in (20,40) and -1<=bank<11
key = (20,0,2,0,0,0,0) if which==20 else (40,0,6,0,0,0,0)
q0 = ((2 if which==20 else 8),)+(0,)*8
old_hash = {
    20:"cfabb629808706e853869e07ed237be0fa24110efc5874fd7c8457a12c6f638c",
    40:"982d7b69acd9d4587113fda1045b6bcd28080fa6e96d7791beb8f7a6004df62f",
}[which]

prior_src=Path(prior).read_text()
prefix=prior_src.index("\nspan(\"    ('nodes((1,)+(2,)*5,12)\"")
sys.argv=[prior,ancestor,stack]
e={}
exec(compile(prior_src[:prefix],prior,"exec"),e)
s=e["s"]
reader=e.get("reader",e.get("cut_code"))

def patch(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b,1)

def span(a,b,new):
    global s
    i=s.index(a)
    j=s.index(b,i)
    s=s[:i]+new+s[j:]

needle="(296,162,28,5,5))"
assert needle in reader
reader=reader.replace(needle,"(296,162,28,5,5),(41,32,3,0,5))")
mask=e["mask"].replace(
    "    if len(parts)!=11:return",
    "    if len(parts)!=1331 or any(len(K)!=8 for _,K,*_ in parts):return\n"
    "    if anc[-1]!=Q_KEY:return")
mask=mask.replace("    assert n==p**10",
    "    assert n==p**11 and signature==(0,1,0,12,4,1331)\n"
    "    assert q0==Q0 and h==OLD_HASH")
span("    ('nodes((1,)+(2,)*5,12)", "    ('items())%p**8", "")
patch("s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')\n","")
patch("def inspect13(",reader+"def inspect13(")
span("    if anc[-1]!=", "    assert all(sum(",mask)

gate=r'''        assert m==12
        z=(0,)*m
        assert all(sum(e)<=1 and not any(c[2:]) and (e==z or c[1]==0)
                   for e,c in G.items())
        c0,c1,*_=val(G,z,5)
        L=tuple(G.get(r.unit(m,j),(0,)*5)[0] for j in range(m))
        tab.append((q,c1,L[-4:]))
        assert L[-4:]==(9,9,7,5)
        n=p**11 if c1==0 else 0
        t0=r.shift(z,[r.unit(m,11)],(-c0*pow(5,-1,p)%p,)) if n else z
'''
span("        def g(e,j):","        for positive in",gate)
patch("    for q,K,T in slices(tail+dirs[0],parts,d,4):",
      "    for ix,(q,K,T) in enumerate(slices(tail+dirs[0],parts,d,4)):\n"
      "        if BANK>=0 and ix//121 != BANK:continue")
patch("        for positive in (False,True):",
      "        for positive in (False,True):\n            t=t0")
receipt=r'''
    assert len(bundle)==(1331 if BANK<0 else 121)
    assert len({q for q,_,_ in bundle})==len(bundle)
    hist=Counter(c for _,c,_ in tab)
    header=(anc,q0,h,signature)
    if BANK<0:
        assert hist=={j:121 for j in range(p)}
        for j in range(11):
            b=bundle[121*j:121*(j+1)]
            print("BANK",j,sum(t[-1] for t in b),r.digest(b),flush=True)
    else:
        print("BANKDATA",repr((BANK,header,bundle,sorted(hist.items()))),flush=True)
    row=(*header,tuple(sorted(Counter(b[-1] for b in bundle).items())),
         sum(t[-1] for t in bundle),r.digest(sorted(bundle)))
    led14.append(row)
    if BANK<0:print("C14",row,flush=True)
'''
span("    row=(q0,h","\nsys.argv=",receipt)
s=s[:s.index("\npatch('exec(mid)'")]+"\nexec(s)\n"
env={"Q_KEY":key,"Q0":q0,"OLD_HASH":old_hash,"BANK":bank}
sys.argv=[ancestor,stack]
exec(compile(s,"<K5(0) quartic>","exec"),env)
r,hi,lo=env["r"],env["led14"],env["led13"]
assert len(hi)==len(lo)==1
if bank<0:
    assert hi[0][-2]==11**13
print("QUARTIC",which,bank,hi[0][-2]*11**23,r.digest(hi),r.digest(lo))
