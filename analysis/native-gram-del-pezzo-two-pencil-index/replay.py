from math import prod

P = (103,127,131,151)
R = (prod(P)+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
w = (144286289948397245918406549136188,34988628622988049320263127280834)
z = (117424167441119228366651193045402,86947497549478999955904560046216)
v = (894638594720447364298301180423551688904999384649281061385271219657792,
     727244062576617574060849592332410062537062267365297741989665710341562)
M0 = 2**16*3**11*prod(p**7 for p in P)

def gaps(m):
    return tuple(tuple((pow(b,C,m)-pow(b,C-step*j,m))%m for j in idx)
                 for b,step,idx in ((3,U,(R-1,R)),(5,V,(R,R-1))))

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def norm(a):
    return dot(a,a)

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def vu(x,p):
    assert x
    e = 0
    while x%p == 0:
        x //= p
        e += 1
    return e,x

def solve(b,c,f,g,p,k):
    e,h = vu(2*det(b,c),p)
    num = (f*c[1]-g*b[1],b[0]*g-c[0]*f)
    assert all(t%p**e==0 for t in num)
    return tuple((t//p**e)*pow(h,-1,p**k)%p**k for t in num)

def first(p,k):
    e,_ = vu(2*det(w,z),p)
    d,_ = gaps(p**(k+e))
    return solve(w,z,d[0]-norm(w),d[1]-norm(z),p,k)

def frame(p,k,b=v,edge=True):
    e,_ = vu(2*det(w,b),p)
    a = first(p,k+e)
    _,g = gaps(p**(k+e))
    c = solve(w,b,-2*dot(add(a,w),b),
              (g[0] if edge else 0)-norm(b),p,k)
    return a,c

m = 2**24
a = first(2,24)
(d1,d2),(e1,e2) = gaps(m)
s,t = d2-d1,e1-e2
L = d2*(norm(a)+d1)*e1-d1*(norm(a)+d2)*e2
classes = (-d1*e1,-d2*e2,-d1*d2*s*L,-e1*e2*t*L,s*t)
assert [(e,u%8) for e,u in (vu(x%m,2) for x in classes)] == [
    (8,7),(8,3),(18,1),(21,1),(7,5)]

a = first(23,1)
d,_ = gaps(23)
Lw = (dot(a,w)**2+d[1]*norm(w))%23
assert Lw==20 and pow(Lw,11,23)==22
a,c = frame(17,1,edge=False)
d,_ = gaps(17)
Lv = (det(a,c)**2+d[1]*norm(c))%17
assert Lv==11 and pow(Lv,8,17)==16

def read(p,k,b):
    m = p**k
    a,c = frame(p,k,b)
    d,e = gaps(m)
    f = norm(add(a,c))%m
    q = ((norm(a)+d[1])*(norm(c)+e[1])-dot(a,c)**2)%m
    return f,q,tuple(x%m for x in add(a,c))

b1 = add(v,tuple(M0*x for x in w))
b2 = add(v,tuple(17*M0*x for x in z))
for p,k,h,anchor,coords in ((2,9,8,128,(168,344)),(3,5,9,198,(0,183))):
    f,q,ac = read(p,k,v)
    assert (f,ac)==(anchor,coords)
    assert f%h==0 and (pow(3,C,h)+pow(5,C,h)+f)%h==(2 if p==2 else 1)
    e,u = vu(q,p)
    assert e==4 and u%(8 if p==2 else 3)==1
    assert read(p,k,b1)==read(p,k,b2)==(f,q,ac)

for p,off,targets,y2 in zip(P,(0,127**2,0,0),
                           ((85,40),(1,122),(15,70),(30,36)),
                           (1,19,58,36)):
    f,q,ac = read(p,3,v)
    d,e = gaps(p**3)
    assert f==off and q==p*p*y2 and pow(y2,(p-1)//2,p)==1
    assert tuple((f+x+y)%p**3//p**2 for x,y in zip(d,e))==targets
    assert read(p,3,b1)==read(p,3,b2)==(f,q,ac)

print("PASS: independent 2/3 heads, reserves, pencil classes, index-2 bases")
