from fractions import Fraction as Q
from math import isqrt, prod

def square_intervals(lo, hi):
    if hi < max(0, lo):
        return []
    l = isqrt(max(0, lo))
    l += l*l < lo
    h = isqrt(hi)
    if l > h:
        return []
    return [(-h, h)] if not l else [(-h, -l), (l, h)]

def preimage(intervals, a, c):  # a*x+c in an integer interval
    for l, h in intervals:
        l, h = -((c-l)//a), (h-c)//a
        if l <= h:
            yield l, h

def clips(d, t, E, p, s):
    A = 1+s*s
    assert (t-A)%2 == 0
    C = (t-A)//2
    Y = preimage(square_intervals(A*(d+1)-C*C, A*E-C*C), A, -s*C)
    B = t-A-2*p*s
    J = B*B-4*A*(d+p*p)
    for l, h in Y:
        yield from preimage(square_intervals(J+8*A*p*l, J+8*A*p*h), 2*A, B)

def gate(d, t, p, s, k, rows):
    L = prod(m for m,_ in rows)
    A = 1+s*s
    q,r = divmod((d+k*t+k*(k-1)*A)%(10*p*L), p)
    if r or (q-p)%2 or q%5==0:
        return False
    V = (q-p)//2
    Y = p+V-k*s
    X = (t-A)//2-s*Y
    return all(((X+k)**2+V*V)%m == N for m,N in rows)

fixtures = (
    (((6,4),(5,0),(0,0)), 10, 2, -15, -14, -25, -6, 2364),
    (((4,7),(8,5),(1,4)), 60, 12, -10, -11, -30, 82, 102648),
)
for labels,p,s,good,bad,high,q0,n0 in fixtures:
    H,h1,h2 = [3**i+5**j for i,j in labels]
    d,t,E = (H-h1)//2,(h1-h2)//2,(2*H-h1)//2
    kk = {k for l,h in clips(d,t,E,p,s) for k in range(l,h+1)}
    assert good in kk and bad in kk and high not in kk
    assert not gate(d,t,p,s,bad,())
    assert gate(d,t,p,s,high,())
    assert [k for k in sorted(kk) if gate(d,t,p,s,k,())] == [good]
    k = good
    q = (d+k*t+k*(k-1)*(1+s*s))//p
    V = (q-p)//2
    Y = p+V-k*s
    X = (t-1-s*s)//2-s*Y
    n = h1+2*(X*X+Y*Y)
    assert (q,n) == (q0,n0) and H<n<=2*H
    assert n-H == 2*((X+k)**2+V*V)
    assert n-h2 == 2*((X+1)**2+(Y+s)**2)
    print(p,s,k,q,n)

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)
M = 5*G
H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
           for a,b in ((C,C),(K+U,U),(K,U+W))]
d,t = (H-h1)%M,(h1-h2)%M
assert d%G==t%G==0
d,t = d//G,t//G
assert (d,t)==(0,4)
for s in range(5):
    A = 1+s*s
    roots = [k for k in range(5) if (d+k*t+k*(k-1)*A)%5==0]
    assert len(roots)<=2 and all((t+(2*k-1)*A)%5 for k in roots)
assert Q(24,69)*2*Q(142,100)/Q(7,20)**3 < 25
assert 5**4 > 350
print("PASS")
