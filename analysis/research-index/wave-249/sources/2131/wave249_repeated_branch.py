from wave245_affine_plane import *

rows=[(53,-23,16,3,31),(173,80,126,145,107),(173,-80,126,91,113),
      (18541,-6526,10997,0,2146),(18541,-6526,10997,0,3738)]
for p,i,r,a,b in rows:
    assert any(veto(f,H.set_modulus(p),p) for f in pair(p,i,1,(a-b*r)%p,b))

p=53; rr=16
i0=hp(P([1,0,1]),p,9,23)
r=hp(J,p,9,rr)
def val(u):
    k=0
    assert u
    while u%p==0:u//=p;k+=1
    return k
assert val((U-i0*V).eval(r))==0 and val((W+i0*Z).eval(r))==1
assert r*G.eval(r)*J.diff().eval(r)%p
def record(f):
    return {(tuple(int(t)%p for t in q.all_coeffs()),m,int(c.TC())%p) for q,m,c in square_reads(f,H.set_modulus(p),p)}
n,d=pair(p,23,1,31,43)
assert record(n)=={((1,37),1,0),((1,15,41),1,1)}
assert record(d)=={((1,37),2,0),((1,27,49),1,1)}
def square(z,j):
    h=H.eval(z)
    assert val(h)==j
    return pow(int(h//p**j)%p,(p-1)//2,p)==1
n,d=integral_pair(i0,1,448883308913,43)
assert [val(d.eval(r)),val(d.diff().eval(r)),val(d.diff().diff().eval(r)//2)]==[1,1,0]
assert square(hp(n,p,8,rr),2)
n,d=integral_pair(i0,1,168601969327,910537990919)
assert square(hp(n,p,8,rr),5)
z1,z2=r+2*p*p,r+8*p*p
assert val(z1-z2)==2 
for z in [z1,z2]:
    assert d.eval(z)%p**6==0 and val(d.diff().eval(z))==2 and square(z,2)
print("All six repeated sectors and exact local controls passed.")
