from hashlib import sha256
from pathlib import Path
import sys

patch = Path(sys.argv[2]).read_bytes()
assert sha256(patch).hexdigest() == (
    "ee1f6e20b215b1cf5517673d28381069f7451e8655054b8bbedcdee00e856e86"
)
tail = 'exec(compile(src, "refined_367_replay.py", "exec"))'
init = patch.decode("utf-8").rstrip("\n")
assert init.endswith(tail)
ns = {}
exec(init[:-len(tail)], ns)  # Also checks the pinned #367 source.
src = ns["src"]

changes = [
    ("def up_score(x):", """def convex_marker_inverse(V,ell,H,n):
    if ell==1:
        return F(1)
    p=43
    b=1+V/(1-ell)
    d=(p-1)*n
    B,D=b.numerator,b.denominator
    live=Counter(p*(n-int(h)) for h in H)
    weighted=F(0)
    for a,k in live.items():
        excess=a*D-d*B
        if excess>0:
            weighted+=F(k*excess*excess)*(1-ell*F(d,a))
    answer=sharp_inverse(V,ell)-weighted/(p*ell*(d*B)**2)
    assert answer>=1
    return answer

def up_score(x):"""),
    ("(len(T),8)", "(len(T),9)"),
    ("q[good[j]]=first+extra+[final]",
     """convex_J=K5*convex_marker_inverse(V,ell,H43[j],7*k)/m
        convex_final=up_score(envelope(m,convex_J))
        assert convex_J<=J2 and convex_final<=final
        if i==5 and row==[69,57,66,66,54,69,69,57,69,66,57,66,69,57,69,69,54,66,66,57,69]:
            assert (final,convex_final)==(23274095035629925,23274090531659224)
        q[good[j]]=first+extra+[final,convex_final]"""),
    ("vals=[0]*8", "vals=[0]*9"),
    ("for col in range(8):", "for col in range(9):"),
    ("if col<4: assert frac==(",
     "if col==7: assert frac==(224883859964835,227576361000963)\n"
     "        if col<4: assert frac==("),
]
for old, new in changes:
    assert src.count(old) == 1, old
    src = src.replace(old, new)
assert sha256(src.encode()).hexdigest() == (
    "94648055352c34ede4fb87ce04ece9bab9ebc72db5f8165c079aece0983d4f4d"
)
if "--check" not in sys.argv:
    exec(compile(src, "convex_43.py", "exec"))
else:
    print("source hash verified")
