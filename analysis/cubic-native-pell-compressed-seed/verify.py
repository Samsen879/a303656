from math import isqrt

def cf(d):
    a0 = isqrt(d)
    assert a0*a0 < d
    m,t,a = 0,1,a0
    p0,p1,q0,q1 = 0,1,1,0
    while True:
        p0,p1 = p1,a*p1+p0
        q0,q1 = q1,a*q1+q0
        yield p1,q1
        m = t*a-m
        t = (d-m*m)//t
        a = (a0+m)//t

def unit(d):
    return next((p,q) for p,q in cf(d) if p*p-d*q*q == 1)

def compressed(d, delta, xmax):
    ymax = isqrt((xmax*xmax+delta*delta)//d)
    S = isqrt(delta**4//d)+1
    out = set()
    seq = cf(d)
    h,k = 1,0
    p,q = next(seq)
    blocks = tests = 0
    while q <= ymax:
        pp,qq = next(seq)
        assert abs(p*k-q*h) == 1
        if q < qq:
            A,B = p*p-d*q*q, p*h-d*q*k
            blocks += 1
            for b in range(-S,S+1):
                tests += 1
                D = d*b*b-A*delta*delta
                if D < 0:
                    continue
                t = isqrt(D)
                if t*t != D:
                    continue
                for z in {t,-t}:
                    if (z-b*B)%A:
                        continue
                    a = (z-b*B)//A
                    x,y = a*p+b*h,a*q+b*k
                    if 0 <= x <= xmax and q <= y < qq and y <= ymax:
                        assert x*x-d*y*y == -delta*delta
                        out.update({(x,y),(-x,y)})
        h,k,p,q = p,q,pp,qq
    return sorted(out),blocks,tests

def old_bound(d,delta):
    return delta*(isqrt(2*unit(d)[0])+1)//2+1

for d,delta in ((5,12),(61,13),(65,8)):
    lim = old_bound(d,delta)
    direct = []
    for x in range(-lim,lim+1):
        y = isqrt((x*x+delta*delta)//d)
        if x*x-d*y*y == -delta*delta:
            direct.append((x,y))
    assert compressed(d,delta,lim)[0] == direct

def mul(a,b,d,q):
    x,y = a
    u,v = b
    return (x*u+d*y*v)%q, (x*v+y*u)%q

def power(a,n,d,q):
    b = (1,0)
    while n:
        if n&1:
            b = mul(b,a,d,q)
        a = mul(a,a,d,q)
        n //= 2
    return b

J = 78013467072450
d,C,delta = 661,149,70
assert 41*d-C*C == delta**2
eps = unit(d)
lim = old_bound(d,delta)
seeds,blocks,tests = compressed(d,delta,lim)
assert (lim,len(seeds),blocks,tests) == (200581810479580825296,10,40,15320)

# theta/delta < 3*d*5**J and eps > 2**h give this upper bound.
h = eps[0].bit_length()-1
cap = 1+(3*J+(3*d).bit_length())//h
assert cap == 1902767489573
P1 = next(k for k in range(1,26) if power(eps,k,d,5) == (1,0))
edge = []
for seed in seeds:
    P,q = P1,5
    state = [n for n in range(P)
             if mul(seed,power(eps,n,d,q),d,q)[0] == C%q]
    for j in range(2,22):
        if not state:
            break
        q *= 5
        state = [t for n in state for k in range(5)
                 if (t := n+k*P) <= cap
                 and mul(seed,power(eps,t,d,q),d,q)[0] == C%q]
        P *= 5
        if j == 20 and state:
            edge.append((seed,state))
    assert not state

assert edge == [((52731,2051),[1072298738041])]
assert mul(edge[0][0],power(eps,edge[0][1][0],d,5**21),d,5**21)[0] == C+4*5**20
print("PASS", len(seeds), blocks, tests, cap)
