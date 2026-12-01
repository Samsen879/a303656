from wave245_affine_plane import *
for p,i,n,R in [(5,2,2,{1,3}),(17,4,10,{3,6,8,9,10,12,13,15})]:
    pts=set(screen(p,i))&set(screen(p,-i))
    assert len(pts)==n and all(l==1 and a and b for l,a,b in pts)
    assert {pw(b,a*a,p) for _,a,b in pts}==R
p=5
bm=(W-2*Z).set_modulus(p)
ap=(U+2*V).set_modulus(p)
f=P([3,1]).set_modulus(p)
assert bm.eval(-3)==0 and bm.diff().eval(-3)!=0 and ap.eval(-3)!=0
assert pow(int(H.eval(-3))%p,2,p)==p-1 and f in veto(f*ap,H.set_modulus(p),p)
print("Rational split-place coupling and denominator veto verified.")
