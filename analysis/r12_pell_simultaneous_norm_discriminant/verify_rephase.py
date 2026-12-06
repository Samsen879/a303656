from math import isqrt, lcm
from runpy import run_path

v = run_path("verify47.py")
D,d,n,T = (v[k] for k in ("D","d","n","T"))
pw,raw,rows = (v[k] for k in ("pw","raw","rows"))
S,r = divmod(T,67)
assert r==0 and S%(v["H"]*v["L"])==0
B,W = n+66*S,67*T
N = 30*lcm(67**3,479**3,3559**3,*(p*p for c,e,p,r in rows))

s = isqrt(d)
m,Q,a = 0,1,s
x0,x,y0,y = 0,1,1,0
for j in range(150878):
    x0,x,y0,y = x,(a*x+x0)%N,y,(a*y+y0)%N
    m = Q*a-m
    Q,r = divmod(d-m*m,Q)
    assert r==0 and Q>0
    a = (s+m)//Q
    assert ((m,Q)==(s,1))==(j==150877)
x,y = pw((x,y),3,d,N)
assert y%30==0 and D==900*d
g = x,y//30

def F(k,c,e,q):
    return raw(pw(g,B+W*k,D,q),c,e,q)

todo = (1,4,8,9,10,13,16,20,25)
assert [(a,p) for c,e,p,r in rows for a in todo
        if (c*a-e)%p==0] == [(9,67)]
for c,e,p,r in rows:
    if p!=67:
        assert pw(g,4*S,D,p*p)==(1,0)
        assert F(0,c,e,p*p)==p*r
assert F(0,2,85,67**2)==67
assert pw(g,4*W,D,67**3)==(1,0)

for e,p,a,r,b,f in (
    (4,479,437,420,10,141), (9,3559,159,1257,395,2128),
):
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    assert pw(g,4*W,D,p)==(1,0)
    assert pw(g,4*W*p,D,p*p)==(1,0)
    assert [F(i,1,e,p*p) for i in (0,1)]==[p*r,p*((r+b)%p)]
    assert (r+b*a)%p==0 and r!=0
    assert [F(i,1,e,p**3) for i in (a,a+p)]==[
        p*p*f,p*p*((f+b)%p)]
    assert F(a+p*(-f*pow(b,-1,p)%p),1,e,p**3)==0

k,L = 21513,479**2*3559**2
assert k%479==437 and k%3559==159
for e,p,f in ((4,479,102),(9,3559,939),(9,67,42)):
    assert pw(g,4*W*L,D,p**3)==(1,0)
    assert F(k,1,e,p**3)==p*p*f
print(k,L,[102,939,42])
