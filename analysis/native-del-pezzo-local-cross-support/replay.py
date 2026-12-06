from math import prod

P = (103,127,131,151)
R = (prod(P)+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
w = (144286289948397245918406549136188,34988628622988049320263127280834)
z = (117424167441119228366651193045402,86947497549478999955904560046216)
v = (894638594720447364298301180423551688904999384649281061385271219657792,
     727244062576617574060849592332410062537062267365297741989665710341562)
M = 2**32*3**24*prod(p**12 for p in P)

def gaps(m):
    return tuple(tuple((pow(b,C,m)-pow(b,C-step*j,m))%m for j in idx)
                 for b,step,idx in ((3,U,(R-1,R)),(5,V,(R,R-1))))

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def det(a,b): return a[0]*b[1]-a[1]*b[0]

def vu(x,p):
    assert x
    e = 0
    while x%p==0:
        x //= p
        e += 1
    return e,x

def solve(w,z,f,g,p,k):
    e,h = vu(2*det(w,z),p)
    num = (f*z[1]-g*w[1],w[0]*g-z[0]*f)
    assert all(t%p**e==0 for t in num)
    return tuple((t//p**e)*pow(h,-1,p**k)%p**k for t in num)

def first(p,k,w,z):
    e,_ = vu(2*det(w,z),p)
    d,_ = gaps(p**(k+e))
    return solve(w,z,d[0]-norm(w),d[1]-norm(z),p,k)

def read(p,k,w,z):
    L = k+vu(2*det(w,v),p)[0]
    a = first(p,L,w,z)
    _,e = gaps(p**L)
    b = solve(w,v,-2*dot(add(a,w),v),e[0]-norm(v),p,k)
    m = p**k
    d,e = gaps(m)
    Q = ((norm(a)+d[1])*(norm(b)+e[1])-dot(a,b)**2)%m
    return norm(add(a,b))%m,Q

tests = ((2,9),(3,5),*((p,3) for p in P))
reads = [read(p,k,w,z) for p,k in tests]
assert reads[:2]==[(128,144),(198,81)]
for (p,k),(f,q) in zip(tests[:2],reads):
    h = 8 if p==2 else 9
    assert f%h==0 and (pow(3,C,h)+pow(5,C,h)+f)%h==(2 if p==2 else 1)
    assert vu(q,p)[0]==4 and vu(q,p)[1]%(8 if p==2 else 3)==1
for p,(f,q),off,units,targets in zip(
    P,reads[2:],(0,127**2,0,0),(1,19,58,36),
    ((85,40),(1,122),(15,70),(30,36))
):
    assert f==off and q==p*p*units and pow(units,(p-1)//2,p)==1
    assert tuple((f+x+y)%p**3//p**2 for x,y in zip(*gaps(p**3)))==targets

def changed(a,b,p):
    m = p**3
    inv = pow(M,-1,m)
    return tuple(x+M*((y-x)*inv%m) for x,y in zip(a,b))

for p,cols,old in (
    (163,((2978402,0),(374915,1),(163,0)),(52,160,97)),
    (487,((487,0),(88223126,0),(13859274,1)),(450,303,326))
):
    m = p**3
    a,b,c = cols
    d,e = gaps(m)
    assert tuple((norm(y)-norm(a))%m for y in (b,c))==d
    w1,z1 = changed(w,sub(b,a),p),changed(z,sub(c,a),p)
    assert det(w1,z1)%p and first(p,3,w1,z1)==a
    assert [read(q,k,w1,z1) for q,k in tests]==reads
    f0 = norm(first(p,1,w,z))
    assert tuple((f0+x)%p for x in (0,*d))==old
    rows = [(r,u%p) for r,u in (vu(norm(y)%m,p) for y in cols)]
    if p==163:
        assert [r for r,u in rows]==[0,0,2]
        assert pow(rows[0][1]*rows[1][1]%p,81,p)==162
        assert d[0]%p and vu(e[0],p)[0]==1
    else:
        assert [r for r,u in rows]==[2,0,0]
        assert pow(rows[1][1]*rows[2][1]%p,243,p)==486
        assert vu((e[0]-e[1])%m,p)[0]==1
print("PASS: six original markings; type II fails at 163; type I fails at 487")
