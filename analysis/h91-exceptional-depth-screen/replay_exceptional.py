from pathlib import Path
f=Path(__file__).resolve().with_name("replay_triangle.py")
exec(compile(f.read_bytes(),str(f),"exec"))
X = q*q
a = bytearray(b"\1")*(X+1)
a[:2] = b"\0\0"
a[4::2] = b"\0"*((X-4)//2+1)
for r in range(3,isqrt(X)+1,2):
    if a[r]:
        a[r*r::2*r] = b"\0"*((X-r*r)//(2*r)+1)

def U(n,m):
    u,v = 0,1
    for bit in bin(n)[2:]:
        x,y = u*(2*v-38*u)%m, (v*v-u*u)%m
        u,v = (x,y) if bit=="0" else (y,(38*y-x)%m)
    return u

hits, tested = [], 0
for r in range(7,X+1,4):
    if not a[r] or r%11 not in (1,3,4,5,9):
        continue
    tested += 1
    chi = 1 if (r%8 in (1,7)) == (r%5 in (1,4)) else -1
    n, m = r-chi, r*r
    zero = power((19,6),n,m)==(1,0)
    assert zero == (U(n,m)==0)
    if zero:
        hits.append(r)
assert (tested,hits)==(616371,[191,643])

Dbound = 19*107*53*Dstar
assert [vv(ne,r) for r in (191,643,19,107)]==[33,625,18,34]
assert all(power(B(r),Dbound,r)==(1,0) for r in (191,643,19,107))
assert [vv(ne+Dbound,r**3) for r in (p,q)]==[182*p*p,687*q*q]
assert tuple(residue(j,ne+Dbound,m)[0] for m in mods)==vals

assert all(power(B(r*r),o,r*r)==(1,0) for r,o in ((191,19),(643,321)))
assert all(power(B(r**3),o,r**3)!=(1,0) for r,o in ((191,19),(643,321)))
assert all((2*p*q*S)%o for o in (19,321))
print("PASS bounded double implementation",X,tested,hits)
