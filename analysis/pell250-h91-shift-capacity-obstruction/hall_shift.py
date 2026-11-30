from math import gcd
from runpy import run_path

s = run_path("verify_nine.py")
R, M, power = s["R"], s["M"], s["power"]
forms, rows = s["forms"], s["ROWS"]
positive = set(s["coordinates"](1,0))
for b,d in ((6,-3),(1,7)):
    assert 20**2+10**2 == 500 and 2*(20*b+10*d) == 180
    positive.add(b*b+d*d)

remaining = {a for a in range(-29,30)
             if not any(c==1 and d+a in positive for c,d in forms)}
assert remaining == {0,24,25,27,28,29}

def val(n,p):
    if n==0:
        return 999
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

small = (3,7,11,19,23,31)
def maybe_small(c,d):
    e=val(d,2)
    if e+2 > 6+(c==2) or d//2**e%4==3:
        return True
    return any((e:=val(d,p))>=4 or e%2==1 for p in small)

for a in (24,28):
    assert sum(not maybe_small(c,d+c*a) for c,d in forms) == 26

tags = [2*d//c for c,d in forms]
big = {p for _,_,p,*_ in rows}
assert len(set(tags))==47 and max(tags)-min(tags)==120
assert len(big)==24 and min(big)==151

assert gcd(61,3*7*11*19*23*31)==1 and 61%4==1
assert all((61*c-d)%p for c,d,p,*_ in rows)
assert all((1,61-a) in forms for a in (25,27,29))

p=4259
y,w=power(R,p*p)
Z=2*y*w % (p*p)
assert power(M,p*p)==(1,0)
assert (2*(500*Z**4+180*Z*Z)+73)%(p*p)==p*4017
print("remaining",sorted(remaining),"Hall",26,24,"e73",p*4017)
