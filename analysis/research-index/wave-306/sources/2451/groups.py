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
t24 = make(g24,[32*j-1 for j in range(24,60)]+[943,960,966,1855,1887,1925])
t5 = make(h24,[637,888,904])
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


old=(t20,t24,t5)
t20 = {
    639: 872745251510, 671: 872902502383,
    703: 873120431226, 735: 873163281470,
}
t24 = dict(zip(range(767, 1568, 32), (
    797649712709, 797685834074, 797972502404, 798173998515,
    798304221440, 798399627521, 798423334454, 798616025752,
    798802220491, 798957791566, 799098410328, 799182636539,
    799200189912, 799431454818, 799586630445, 799727877970,
    799883111135, 799953946228, 799960230788, 800216482669,
    800330504453, 800513196903, 800596890589, 800667788892,
    800756067149, 800940851244,
)))
t24.update({
    943: 798423334454, 960: 798423334454, 966: 798423334454,
    1855: 802102096680, 1887: 802131219569, 1925: 802315982894,
})
t5 = {637: 797075124460, 888: 798285436894, 904: 798364172054}
spec = {
    61: (2**59, 27554, 15092),
    62: (2**60, 32768, 17947),
    63: (18*2**57, 35000, 1000),
}


assert all(old[0][i]==n for i,n in t20.items()) and all(old[1][i]==n for i,n in t24.items()) and all(old[2][i]==n for i,n in t5.items())
print("all 61/62/63 native order-group values and exact terminal budgets match")
