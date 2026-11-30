from math import gcd, prod

P = (103,127,131,151)
R = (prod(P)+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
w = (144286289948397245918406549136188,34988628622988049320263127280834)
z = (117424167441119228366651193045402,86947497549478999955904560046216)
v = (894638594720447364298301180423551688904999384649281061385271219657792,
     727244062576617574060849592332410062537062267365297741989665710341562)

def gaps(m):
    return tuple(tuple((pow(b,C,m)-pow(b,C-step*j,m))%m for j in idx)
                 for b,step,idx in ((3,U,(R-1,R)),(5,V,(R,R-1))))

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return dot(a,a)
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def add(a,b): return tuple(x+y for x,y in zip(a,b))

q = V//U
assert C==U*(q*R+1) and V==q*U and q==224128326
D = 2*det(w,z)
for a in ((0,0),w,z):
    A,B = norm(w)-2*dot(w,a),norm(z)-2*dot(z,a)
    s = B-A
    M = abs(D*A*B*s*R*(R-1)*V)
    d,_ = gaps(M)
    assert M.bit_length()<=953 and gcd(M,d[0]-A,d[1]-B)==36
    assert gcd(A,B)==180 and A%8==B%8==4 and s%8==0 and R%2==1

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
    return (norm(add(a,b))%m,
            ((norm(a)+d[1])*(norm(b)+e[1])-dot(a,b)**2)%m)

tests = ((2,9),(3,5),*((p,3) for p in P))
base = [read(p,k,w,z) for p,k in tests]
assert base[:2]==[(128,144),(198,81)]
for (p,k),(f,Q),h,t in zip(tests[:2],base,(8,9),(2,1)):
    assert f%h==0 and (pow(3,C,h)+pow(5,C,h)+f)%h==t
    a,u = vu(Q,p)
    assert a==4 and u%(8 if p==2 else 3)==1
for p,(f,Q),off,readout,u in zip(
    P,base[2:],(0,127**2,0,0),((85,40),(1,122),(15,70),(30,36)),
    (1,19,58,36)
):
    assert f==off and Q==p*p*u and pow(u,(p-1)//2,p)==1
    assert tuple((f+a+b)%p**3//p**2 for a,b in zip(*gaps(p**3)))==readout

N = 2**32*3**24*prod(p**12 for p in P)
for p,cols in ((163,((2978402,0),(374915,1),(163,0))),
               (487,((487,0),(88223126,0),(13859274,1))),
               (811,((268702476,2),(189023220,0),(811,0)))):
    m = p**3
    d,e = gaps(m)
    a,b,c = cols
    assert tuple((norm(x)-norm(a))%m for x in (b,c))==d
    def lift(old,col):
        return tuple(x+N*((y-t-x)*pow(N,-1,m)%m)
                     for x,y,t in zip(old,col,a))
    w1,z1 = lift(w,b),lift(z,c)
    assert det(w1,z1)%p and first(p,3,w1,z1)==a
    assert [read(l,k,w1,z1) for l,k in tests]==base
    f = norm(first(p,1,w,z))
    assert all((f+t)%p for t in (0,*d))
    L = [vu(norm(x)%m,p) for x in cols]
    if p in (163,811):
        assert [n for n,u in L]==[0,0,2]
        assert pow(L[0][1]*L[1][1]%p,(p-1)//2,p)==p-1
        assert vu(e[0],p)[0]==1
        assert (vu(e[1],p)[0],pow(5,V,p)==1)==(
            (1,True) if p==163 else (0,False))
    else:
        assert [n for n,u in L]==[2,0,0]
        assert pow(L[1][1]*L[2][1]%p,243,p)==486
        assert vu((pow(5,V,m)-1)%m,p)[0]==1

# Local even-depth control at p=7 with F=7**4.
d,e = gaps(7**3)
assert [vu(x,7)[0] for x in d+e]==[2,2,2,2]
assert [x//49%7 for x in d+e]==[4,5,3,1]
# Scaled (x,y,z,s1,s2)=(1,2,1,2,3).
assert [(u*(1+4+t))%7 for u,t in ((4,3),(5,1))]==[2**2%7,3**2%7]
print("PASS: Cramer exclusions, six original markings, native depth controls")
