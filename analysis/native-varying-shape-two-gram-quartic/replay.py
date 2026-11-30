from math import prod

P = (103,127,131,151)
R = (prod(P)+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
w = (144286289948397245918406549136188,34988628622988049320263127280834)
z = (117424167441119228366651193045402,86947497549478999955904560046216)
v = (894638594720447364298301180423551688904999384649281061385271219657792,
     727244062576617574060849592332410062537062267365297741989665710341562)

def gaps(m):
    return (
        [(pow(3,C,m)-pow(3,C-U*j,m))%m for j in (R-1,R)],
        [(pow(5,C,m)-pow(5,C-V*j,m))%m for j in (R,R-1)])

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def vu(n,p):
    assert n
    d = 0
    while n%p==0:
        d,n = d+1,n//p
    return d,n

def divide(n,d,p,k):
    e = vu(d,p)[0]
    assert n%p**e==0
    return (n//p**e)*pow(d//p**e,-1,p**k)%p**k

def solve(w,z,f,g,p,k):
    d = 2*det(w,z)
    return tuple(divide(n,d,p,k)
                 for n in (f*z[1]-g*w[1],w[0]*g-z[0]*f))

def first(p,k):
    d,_ = gaps(p**(k+vu(2*det(w,z),p)[0]))
    return solve(w,z,d[0]-dot(w,w),d[1]-dot(z,z),p,k)

def pair(p,k,T=0):
    b = add(v,tuple(T*x for x in w))
    L = k+vu(2*det(w,b),p)[0]
    a = first(p,L)
    _,e = gaps(p**L)
    c = solve(w,b,-2*dot(add(a,w),b),e[0]-dot(b,b),p,k)
    return first(p,k),c

def data(p,k,T=0):
    a,c = pair(p,k,T)
    m = p**k
    d,e = gaps(m)
    F,B,G = dot(a,a),dot(c,c),dot(a,c)
    return dot(add(a,c),add(a,c))%m,((F+d[1])*(B+e[1])-G*G)%m

M0 = 2**16*3**11*prod(p**7 for p in P)
for p,k,uval,vval,off,rootunit in zip(
    (2,3)+P,(9,5,3,3,3,3),(3,2,0,0,0,0),(4,2,1,1,1,1),
    (0,0,0,127**2,0,0),(1,1,1,19,58,36)
):
    assert vu(2*det(w,z),p)[0]==uval
    assert vu(2*det(w,v),p)[0]==vval
    f,Q = data(p,k)
    assert f%(8 if p==2 else 9 if p==3 else p**3)==off
    h,u = vu(Q,p)
    assert h==(4 if p in (2,3) else 2)
    assert u%(8 if p==2 else p)==rootunit
    assert (u%8==1 if p==2 else pow(u%p,(p-1)//2,p)==1)
    assert data(p,k,M0)==(f,Q)

for p,off,read in zip(P,(0,127**2,0,0),
                      ((85,40),(1,122),(15,70),(30,36))):
    d,e = gaps(p**3)
    assert tuple((off+d[i]+e[i])%p**3//p**2
                 for i in (0,1))==read

a,c = pair(3,5)
assert vu(det(a,c),3)[0]==2
assert vu(dot(a,w),3)[0]==vu(det(a,w),3)[0]==2

def f17(t):
    return -t**4-7*t**3-6*t*t+7*t-6

def df17(t):
    return -4*t**3-21*t*t-12*t+7

for t in range(5):
    assert data(17,1,t)[1]==f17(t)%17
for t in range(17):
    A,B = 7*t*t-t+3,-6*t**3-6*t*t+6*t-7
    assert (A*f17(t)+B*df17(t))%17==1
assert pow(f17(0)%17,8,17)==16 and f17(1)%17==4
assert data(17,1,M0*pow(M0,-1,17))[1]==4

for p,m,n,ds,es,chi in (
    (11,2,1,(4,10),(4,6),1),(31,1,2,(11,21),(4,8),-1)
):
    d,e = gaps(p**5)
    assert [vu(x,p)[0] for x in d+e]==[m,m,n,n]
    assert tuple(x//p**m%p for x in d)==ds
    assert tuple(x//p**n%p for x in e)==es
    for units in (ds,es):
        u = (ds[1]-ds[0])*(es[0]-es[1])*prod(units)%p
        assert pow(u,(p-1)//2,p)==chi%p
print("PASS: original six marked sites, exact two-Gram family, 17 contrast, 11/31")
