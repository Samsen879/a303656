from math import gcd, isqrt, lcm

D, d = 2396217167350200, 2662463519278
K = 1776202894214605029591072187094433950599921752
H = 10506256912702922159396711569052628046016814686520
J = 1668949335538734107925535452875
L = 3623338860914118004227343159737
n, T = K + H*J, H*L

old = {
    (1,32):(2467,978), (2,9):(163,133), (2,73):(4259,4017),
    (2,13):(331,183), (2,41):(467,26), (2,53):(751,488),
    (2,81):(347,267), (1,34):(103,63), (1,37):(239,226),
    (2,37):(1187,649),
}
new = (
    (1,36,463,11,1,305), (1,41,2963,1481,248,164),
    (2,1,49627,2757,1502,43002), (2,5,383,191,34,18),
    (2,49,11383,1423,576,1102),
)
primes = (3,7,11,19,23,31)
N = 30*lcm(84, 81, 5039**2, *(p*p for p in primes),
           *(p*p for p,r in old.values()),
           *(p*p for _,_,p,_,_,_ in new))

def mul(x, y, D, q):
    a,b = x
    c,f = y
    return (a*c+D*b*f)%q, (a*f+b*c)%q

def power(g, k, D, q):
    z = (1,0)
    while k:
        if k & 1:
            z = mul(z,g,D,q)
        g = mul(g,g,D,q)
        k //= 2
    return z

a0 = isqrt(d)
m,q,a = 0,1,a0
x0,x,y0,y = 0,1,1,0
for j in range(150878):
    x0,x,y0,y = x,(a*x+x0)%N,y,(a*y+y0)%N
    m = q*a-m
    q,r = divmod(d-m*m,q)
    assert r == 0 and q > 0
    a = (a0+m)//q
    assert ((m,q)==(a0,1)) == (j==150877)
x,y = power((x,y),3,d,N)
assert D == 900*d and y%30 == 0
g = x,y//30

def raw(yw,q,c,e):
    y,w = yw
    z = 2*y*w%q
    return (c*(500*z**4+180*z*z)+e)%q

def roots(c,e,p,h):
    base = power(g,4*K,D,p)
    step = power(g,4*H,D,p)
    z,out = base,[]
    for j in range(h):
        Q = (2*z[0]-2)*pow(4*D,-1,p)%p
        if (c*(500*Q*Q+180*Q)+e)%p == 0:
            out.append(j)
        z = mul(z,step,D,p)
        assert (z==base) == (j==h-1)
    return out

pool = (
    (1,36,463,11,[(1,305,306)]),
    (1,40,5039,2519,[(218,503,2736),(570,4380,1820),
                    (1872,1687,3219),(2224,364,2303)]),
    (1,41,2963,1481,[(248,164,171),(738,2753,2792)]),
    (2,1,49627,2757,[(1502,43002,39870),(1925,44729,9757)]),
    (2,5,383,191,[(34,18,136),(49,181,247)]),
    (2,49,11383,1423,[(576,1102,2144),(925,5740,9239)]),
    (2,85,11383,1423,[(82,3422,8112),(1419,243,3271)]),
)
for c,e,p,h,values in pool:
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    assert roots(c,e,p,h) == [a for a,_,_ in values]
    q = p*p
    A,B = power(g,4*H*h,D,q)
    assert A==1 and B%p==0 and B!=0
    assert power(g,4*H*h*p,D,q)==(1,0)
    for a,r,b in values:
        assert 0<b<p
        assert [raw(power(g,K+H*(a+u*h),D,q),q,c,e)
                for u in (0,1)] == [p*r,p*((r+b)%p)]
assert {a%11 for a in roots(1,40,5039,2519)} == {2,9}

assert L == lcm(*(p*h for _,_,p,h,_,_ in new))
rows = dict(old)
for c,e,p,h,a,r in new:
    assert J%(p*h)==a
    print("step",p,h,power(g,4*H*h,D,p*p)[1]//p)
    rows[c,e] = p,r

assert power(g,T,D,84)==(1,0)
assert all(power(g,n+j*T,D,84)[1]==0 for j in range(4))
# 84|w gives 28224|t, and v3(t)>=4.
assert (500*8**4)%64==0 and (180*8**2)%64==0
assert 500*168**4%28224==180*168**2%28224==0
for (c,e),(p,r) in rows.items():
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    assert 0<r<p and gcd(4*D,p)==1
    q = p*p
    assert power(g,4*T,D,q)==(1,0)
    assert all(raw(power(g,n+j*T,D,q),q,c,e)==p*r
               for j in range(4))

dynamic = {(1,e) for e in (32,34,36,37,40,41)} | {
    (2,e) for e in (1,5,9,13,17,25,29,37,41,45,49,53,61,65,73,81,85,89)}
forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
static = forms-dynamic
assert len(forms)==47 and len(static)==23 and len(rows)==15
assert rows.keys() <= dynamic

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
    p = next(p for p in primes if val(e,p)%2 and val(e,p)<4)
    q = p**(val(e,p)+1)
    base,step = power(g,n,D,q),power(g,T,D,q)
    z = base
    while True:
        assert raw(z,q,c,e)==e%q
        z = mul(z,step,D,q)
        if z==base:
            break
    assert all(raw(power(g,n+j*T,D,q),q,c,e)==e%q for j in range(4))

# +2 identity in U=w^2, with Z^2=4U+4DU^2.
def prod(f,g):
    out = [0]*(len(f)+len(g)-1)
    for j,a in enumerate(f):
        for k,b in enumerate(g):
            out[j+k] += a*b
    return out

f = [1,748022920,151550056689912000]
g2 = [1,-748022560,151550103999024000]
Z2 = [0,4,4*D]
assert [a+b for a,b in zip(prod(f,f),prod(g2,g2))] == [
    2*(k==0)+500*a+180*b
    for k,(a,b) in enumerate(zip(prod(Z2,Z2),Z2+[0,0]))
]
print("protected",len(static)+len(rows),"left",sorted(dynamic-rows.keys()))
