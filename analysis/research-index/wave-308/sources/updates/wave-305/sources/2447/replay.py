from array import array
from collections import defaultdict
from fractions import Fraction as F
from heapq import nlargest
from math import factorial, isqrt

N, D, G = 2**24, 10**24, 10**12
spf = array("I", range(N+1))
for r in range(2,isqrt(N)+1):
    if spf[r] == r:
        for q in range(r*r,N+1,r):
            if spf[q] == q:
                spf[q] = r

def factors(n):
    while n > 1:
        r = spf[n]
        yield r
        while n % r == 0:
            n //= r

def order(base,q):
    k = (q-1)//2
    assert pow(base,k,q) == 1
    for r in factors(k):
        while k % r == 0 and pow(base,k//r,q) == 1:
            k //= r
    return k

def groups():
    return defaultdict(lambda: defaultdict(lambda: F(1)))

def add(table,a,q):
    r = max(factors(a),default=1)
    if r == 1:
        return
    e = 0
    while a % r == 0:
        a //= r
        e += 1
    table[r][e] *= F(q-2,q-1)

g20,g24,h24 = groups(),groups(),groups()
count = 0
for q in range(35803,N,4):
    if spf[q] != q:
        continue
    count += 1
    a,b = order(9,q),order(5**18,q)
    add(g24,a,q)
    add(h24,b,q)
    if q < 2**20:
        add(g20,a,q)
assert (count,len(g20),len(g24),len(h24)) == (537193,10932,122724,122724)
assert order(9,39367) == 3**9

def ceil(x):
    return -(-x.numerator//x.denominator)

def neglog(t,upper=False):
    v = sum((t**j/j for j in range(1,5)),F())
    return v + (t**5/(5*(1-t)) if upper else 0)

def make(table,targets):
    cap = max(targets)
    bins = defaultdict(list)
    base = 0
    for r,skips in table.items():
        m = max(skips)
        mass = [F(0)]*(m+1)
        empty = F(1)
        for j in range(m,0,-1):
            f = skips.get(j,F(1))
            mass[j] = empty*(1-f)
            empty *= f
        mass[0] = empty

        val = sum((w/r**j for j,w in enumerate(mass)),F())
        z = D*neglog(1-val)
        base += z.numerator//z.denominator

        cost = (r**32).bit_length()-1
        if cost > cap:
            continue
        pre = mass[0]
        for j in range(1,m+1):
            new = pre + r*(val-pre)
            pre += mass[j]
            bins[cost].append(ceil(D*neglog(1-val/new,True)))
            val = new

    dp = [0]*(cap+1)
    for cost,weights in bins.items():
        for w in nlargest(cap//cost,weights):
            for j in range(cap,cost-1,-1):
                dp[j] = max(dp[j],dp[j-cost]+w)
    out = {}
    for c in targets:
        v = F(base-dp[c],D)
        assert v > 0
        out[c] = ceil(G/sum((v**j/factorial(j) for j in range(9)),F()))
    return out

t20 = make(g20,[32*j-1 for j in range(20,24)])
t24 = make(g24,[32*j-1 for j in range(24,60)]+[960])
t5 = make(h24,[904])
assert t24[1887] == 802131219569
assert t24[960] == 798423334454
assert t5[904] == 798364172054

def cutoff_table(A):
    g = {j:F((t20 if j<24 else t24)[32*j-1],G)
         for j in range(20,50)}
    g[50] = F(max(t24[1887],t24[960],t5[904]),G)
    assert g[23] >= g[50]
    C = {}
    for j in range(20,51):
        end = 23 if j<24 else 50
        C[j] = g[j]*A[j] + sum(
            (g[t]-g[t-1])*A[t] for t in range(j+1,end+1))
    assert all(C[j]>=C[j+1] for j in range(20,50))
    return C

# In the pinned replay, after A is built for each moment:
# C = cutoff_table(A)
# def cap(x):
#     return C[min(50,x.bit_length()-1)]


import contextlib
import io
import json
import sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import isqrt

wave, posterior = (Path(p).resolve() for p in sys.argv[1:3])

def read(path,digest):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest()==digest
    return raw.decode()

def edit(text,old,new):
    assert text.count(old)==1, old
    return text.replace(old,new,1)

src = read(wave,
    "751e4d6d3ce15c50ea6130bd817b0d1d2fd694ec388924d9ae9c3031b541eb22")
src = src.split("    for bh, expected in ",1)[0]
src = edit(src,"    for p,j in ((5,27),(17,15)):", """    for p in (5,17):
        j = 1
        while p**j <= Z:
            j += 1""")
src = edit(src,"    ns, nt =", """    a=edit(a,
        "return min(Dtest,F(31,100)*F(217,100)*(cs/k0)**2",
        "return min(Dtest,(cs/k0)**2*cap(x),F(31,100)*F(217,100)*(cs/k0)**2")
    b=edit(b,"return min(Dtest,z/sqrtq",
        "return min(Dtest,(cs/Q(8,225))**2*cap(x),z/sqrtq")
    a=edit(a,"512*C/(c*c*t*t)","7*C/(c*c*t*t)")
    b=edit(b,"512*C/(c*c*t*t)","7*C/(c*c*t*t)")
    ns, nt =""") + "    return ns, nt\n"
env = {"__file__":str(wave), "__name__":"hybrid", "edit":edit}
exec(compile(src,str(wave),"exec"),env)
ns,nt = env["gates"]()

data = json.loads(read(posterior,
    "17f42ebd535032243eadb2cb4e751f7b1312fae34f94d9911b84d2247015317a"))
assert data["cap_denominator"]==10**24
assert data["lambda_factor"]=="lambda^-2 excluded"

# Uniform coefficient-7 diagonal check at c >= 2^55.
assert F(20,9*2**55)*(55*F(7,10)+2)**2<F(1,10**12)
assert (1+F(1,10**12))*(32+F(240,2**55))*F(50,27)/F(157,50)**2<7

Y=35801
ps=[p for p in range(7,Y+1,4) if all(p%z for z in range(2,isqrt(p)+1))]
assert len(ps)==1913
U0=F(1)
for p in ps: U0*=F(p,p-1)
assert F(2484485958,10**9)<U0<F(2484485959,10**9)
U0=F(2484485959,10**9)
L2=sum(F(1,j*2**j) for j in range(1,121))

for col,expected in (
    ("caps_safe_K42_lt_2_over_3",(1177345991,)),
    ("caps_finite_K42_lt_277_over_1000",(1074534816,)),
):
    table = {int(j):F(v,10**24) for j,v in data[col].items()}
    assert set(table)==set(range(20,51))
    assert all(table[j]>=table[j+1] for j in range(20,50))

    A={j:table[j]*min(F(1),ns["root"](U0**2/(F(3,5)*j*L2))) for j in table}
    C = cutoff_table(A)
    def cap(x):
        return C[min(50,x.bit_length()-1)]

    ns["cap"]=nt["cap"]=cap
    cases = ((62,2**60,32768,17947,1458936283),
             (63,18*2**57,35000,1000,915887981),
             (62,2**60,32768,17947,0))
    for (s,Z,j3,j5,B),paid in zip(cases,expected):
        c = F(99,100)*F(693147,10**6)*2**s
        a,b = F(91,100)*c,F(621,1000)*c
        assert c>=2**55 and a>b
        assert ns["ln"](3)[1]*(a+4)+ns["ln"](4)[1]<c
        assert ns["ln"](5)[1]*(b+4)+ns["ln"](4)[1]<c
        for p in (5,17):
            e=0
            while p**(e+1)<=Z:
                e+=1
            assert (p-1)*p**e>max(j3**2,j5**2)

        ns["TEST_BH"]=F(B,10**24)
        with contextlib.redirect_stdout(io.StringIO()) as log:
            x=ns["gate"](s,Z,j3,j5)
        with contextlib.redirect_stdout(io.StringIO()):
            y=nt["run"](s,Z,j3**2,j5**2,BH=F(B,10**24),
                        assert_default=False)
        assert x==y["payment"]==paid
        assert str(y["ticks"]) in log.getvalue()
        assert y["cap"]==224201585006408+paid+2
        print(col,s,B,x,y["ticks"],y["cap"])

