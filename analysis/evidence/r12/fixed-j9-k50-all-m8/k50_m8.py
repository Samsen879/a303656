# k50_m8.py
from pathlib import Path
import sys
from collections import Counter

prior, ancestor, stack = sys.argv[1:4]
g = int(sys.argv[4]) if len(sys.argv)>4 else -1
groups = (((31,52),(31,49),(102,11)),
          ((102,35),(63,43),(63,15)),
          ((24,3),(95,25),(95,36)),
          ((56,37),(56,47),(17,54)),
          ((88,37),(49,55),(10,8)))
assert -1 <= g < 5
keys = set(sum(groups,())) if g==-1 else set(groups[g])

src = Path(prior).read_text()
end = src.index("\nspan(\"    ('nodes((1,)+(2,)*5,12)\"")
sys.argv = [prior,ancestor,stack]
old = {}
exec(compile(src[:end],prior,"exec"),old)
s = old["s"]
reader = old.get("reader",old.get("cut_code"))

def patch(a,b):
    global s
    assert a in s, a
    s = s.replace(a,b,1)

def span(a,b,new):
    global s
    i = s.index(a)
    j = s.index(b,i)
    s = s[:i]+new+s[j:]

needle = "(296,162,28,5,5))"
assert needle in reader
reader = reader.replace(needle,"(296,162,28,5,5),(41,32,3,0,5))")
mask = old["mask"].replace(
    "    if len(parts)!=11:return",
    "    if len(parts)!=121 or any(len(K)!=8 for _,K,*_ in parts):return\n"
    "    if (anc[-4][0],anc[-1][0]) not in M8_KEYS:return")
span("    ('nodes((1,)+(2,)*5,12)", "    ('items())%p**8", "")
patch("s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')\n","")
patch("def inspect13(",reader+"def inspect13(")
span("    if anc[-1]!=", "    assert all(sum(", mask)

gate = r'''        assert m==12 and len(q)==11
        z=(0,)*m
        assert all(not any(c[2:]) and (e==z or not c[1]) for e,c in G.items())
        c=val(G,z,5)[1]
        tab.append((q,c))
        n,t0=0,z
        if not c:
            quad={e:(c[0],) for e,c in G.items() if sum(e)==2 and c[0]}
            assert quad and max(map(sum,G))==2
            Hess=[r.jacobian(quad,r.unit(m,j),1)[0] for j in range(m)]
            l=r.jacobian(G,z,5)[0]
            direction=next(v for v in r.Frame(Hess,m).right if r.dot(l,v)%p)
            t0=r.add(z,direction,-val(G,z,5)[0]*pow(r.dot(l,direction)%p,-1,p)%p)
            assert not any(val(G,t0,5))
            n=p**11
'''
span("        def g(e,j):", "        for positive in", gate)
patch("        for positive in (False,True):",
      "        for positive in (False,True):\n            t=t0")
span("    row=(q0,h", "\nsys.argv=",old["receipt"])
s = s[:s.index("\npatch('exec(mid)'")]+"\nexec(s)\n"
env = {"M8_KEYS":keys}
sys.argv = [ancestor,stack]
exec(compile(s,"<K5(0) m8>","exec"),env)

r, hi, lo = env["r"], env["led14"], env["led13"]
assert len(hi)==len({(a,q) for a,q,*_ in hi})==11*len(keys)
assert len({a for a,*_ in hi})==len(keys)
for row in hi:
    a = row[0]
    exceptional = (a[-4][0],a[-1][0])==(88,37)
    assert row[-2] == (121 if exceptional else 11)*11**11
N = sum(row[-2] for row in hi)*11**23
H14,H13 = r.digest(sorted(hi)),r.digest(sorted(lo))
if g==-1:
    assert N==25*11**36
    assert H14=="572addd790fdf3d79581b486a2563af9d0ad93e35f2f074065f38eafb346b715"
    assert H13=="9a244daec927d9a24b719c8f02d16aafcf8238ec6545231c55f4c52ccebf2f6f"
print("M8",len(hi),N,H14,H13)
