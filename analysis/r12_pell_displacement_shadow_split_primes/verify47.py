from math import gcd, isqrt, lcm

D, d = 2396217167350200, 2662463519278
K = 1776202894214605029591072187094433950599921752
H = 10506256912702922159396711569052628046016814686520
J = 1668949335538734107925535452875
L = 3623338860914118004227343159737
n0, T0 = K + H*(J+L*516905), H*L*2308351
A = 588859559470424834447343322887548936
M = 39044343238366320752588458886673506477
n, T = n0+T0*A, T0*M

# e, p, tame order, k mod hp, (2t+e)/p mod p, seed
new = [
    (17,971,97,56,342,9), (25,2203,367,340,796,37),
    (29,2579,1289,831,1143,25), (45,13291,3323,1361,965,44),
    (61,151,19,18,90,25), (65,503,251,183,472,39),
    (89,311,31,14,81,26),
]
rows = [
    (1,32,2467,978), (2,9,163,133), (2,73,4259,4017),
    (2,13,331,183), (2,41,467,26), (2,53,751,488),
    (2,81,347,267), (1,34,103,63), (1,37,239,226),
    (2,37,1187,649), (1,36,463,305), (1,41,2963,164),
    (2,1,49627,43002), (2,5,383,18), (2,49,11383,1102),
    (1,40,263,247), (2,85,67,4),
]
rows += [(2,e,p,r) for e,p,h,a,r,z in new]
small = (3,7,11,19,23,31)
N = 30*lcm(84,81,*(p*p for p in small),
           *(p*p for _,_,p,_ in rows),5519,187303)

def mul(a,b,d,q):
    x,y = a
    u,v = b
    return (x*u+d*y*v)%q, (x*v+y*u)%q

def pw(a,k,d,q):
    z = (1,0)
    while k:
        if k & 1:
            z = mul(z,a,d,q)
        a = mul(a,a,d,q)
        k //= 2
    return z

s = isqrt(d)
m,Q,a = 0,1,s
x0,x,y0,y = 0,1,1,0
for j in range(150878):
    x0,x,y0,y = x,(a*x+x0)%N,y,(a*y+y0)%N
    m = Q*a-m
    Q,r = divmod(d-m*m,Q)
    assert r==0 and Q>0
    a = (s+m)//Q
    assert ((m,Q)==(s,1)) == (j==150877)
x,y = pw((x,y),3,d,N)
assert y%30==0 and D==900*d
g = x,y//30

def raw(yw,c,e,q):
    y,w = yw
    z = 2*y*w%q
    return (c*(500*z**4+180*z*z)+e)%q

def rootset(e,p,h):
    base = pw(g,4*n0,D,p)
    step = pw(g,4*T0,D,p)
    x,out = base,[]
    inv = pow(2*D,-1,p)
    for k in range(h):
        Q = (x[0]-1)*inv%p  # Q = Z^2
        if (1000*Q*Q+360*Q+e)%p==0:
            out.append(k)
        x = mul(x,step,D,p)
        assert (x==base)==(k==h-1)
    return out

seen = {}
for e,p,h,R in (
    (61,151,19,[14,18]), (61,5519,2759,[88,445]),
    (65,187303,31217,[361,18462]), (89,311,31,[14]),
):
    seen[p] = rootset(e,p,h)
    assert seen[p]==R
for p,m in ((151,19),(5519,31),(311,31)):
    assert {a%m for a in seen[p]}.isdisjoint(
        {a%m for a in seen[187303]})

mods = [p*h for _,p,h,_,_,_ in new]
assert all(gcd(a,b)==1 for i,a in enumerate(mods) for b in mods[:i])
assert 0<=A<M and M==lcm(*mods)
for e,p,h,a,r,z in new:
    assert (1000*z**4+360*z*z+e)%p==0
    assert A%(p*h)==a and a in rootset(e,p,h)
    assert pw(g,4*T0*h,D,p*p)!=(1,0)
    assert pw(g,4*T0*h*p,D,p*p)==(1,0)

assert pw(g,T,D,84)==(1,0)
assert all(pw(g,n+i*T,D,84)[1]==0 for i in range(4))
# 84|w gives 28224|t and v_3(t)>=4 for Z=2yw.
assert 500*168**4%28224==180*168**2%28224==0
assert 500*8**4%64==180*8**2%64==0
assert len({p for _,_,p,_ in rows})==24
for c,e,p,r in rows:
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    assert 0<r<p and gcd(4*D,p)==1
    q = p*p
    assert pw(g,4*T,D,q)==(1,0)
    assert all(raw(pw(g,n+i*T,D,q),c,e,q)==p*r for i in range(4))

forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
dynamic = {(c,e) for c,e,p,r in rows}
static = forms-dynamic
assert dynamic<=forms and len(dynamic)==len(rows)==24 and len(static)==23

def val(a,p):
    v = 0
    while a%p==0:
        a //= p
        v += 1
    return v

for c,e in static:
    a = val(e,2)
    if a+2<=6 and e//2**a%4==3:
        continue
    p = next(p for p in small if val(e,p)%2 and val(e,p)<4)
    q = p**(val(e,p)+1)
    base,step = pw(g,n,D,q),pw(g,T,D,q)
    z = base
    while True:
        assert raw(z,c,e,q)==e%q
        z = mul(z,step,D,q)
        if z==base:
            break
    assert all(raw(pw(g,n+i*T,D,q),c,e,q)==e%q for i in range(4))

# Integer +2 coordinates, as polynomials in U=w^2.
f = [1,748022920,151550056689912000]
b = [1,-748022560,151550103999024000]
def sq(f,k):
    return sum(f[i]*f[k-i] for i in range(3) if 0<=k-i<3)

assert [sq(f,k)+sq(b,k) for k in range(5)] == [
    2,720,8000+720*D,16000*D,8000*D*D,
]
print("PASS", len(forms), "negative gates, +2 identity, e=73", 4259*4017)
