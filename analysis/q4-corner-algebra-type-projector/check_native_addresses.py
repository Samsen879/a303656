from itertools import permutations, product

p, B = 1009, 65
inv = lambda x: pow(x % p, -1, p)
chi = lambda x: {0: 0, 1: 1, p-1: -1}[pow(x % p, (p-1)//2, p)]
A = (0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
alpha = tuple(-4*inv(864*B*B)**2*B*h % p for h in (260,520))
assert alpha == (303,606) and chi(-303) == chi(-1) == 1
ratios = {(z-x)*inv(y-x)%p for x,y,z in permutations((0,1,3,4),3)}
assert all((z-x)*inv(y-x)%p not in ratios for x,y,z in permutations(A,3))
inner = list(product([j for j in range(16) if j.bit_count()==2], repeat=2))

def address(d,i,j):
    x = [d*t%p for t in A]
    D = (x[j]-x[i])%p
    w, z = 16*303*D%p, (D-x[i])%p
    u,v = inv(4), -inv(2)
    assert (u*u*w-303*D)%p == (v*v*w-1212*D)%p == 0
    assert (u*inv(D)+v*inv(2*D))%p == 0 and 4*(u+v)%p == p-1
    C = [chi(a*(t-x[i])*inv(w)) for k,t in enumerate(x) if k!=i for a in alpha]
    S = [chi(a*(t+z)*inv(w)) for t in x for a in alpha]
    e,f = (chi(a*inv(w))==-1 for a in alpha)
    assert 0 not in C+S
    fixed = lambda e,f: sum((u^(15*e),v^(15*f))==(u,v) for u,v in inner)
    tc = 12*(fixed(e,f)-fixed(not e,not f)) if -1 not in C else 0
    ts = chi(2*w)*576 if -1 not in S else 0
    plus = (1008+tc+ts)//2
    return w,z,C.count(-1),S.count(-1),plus,1008-plus

rows = [address(d,i,j) for d in (1,11) for i,j in ((0,1),(1,0))]
assert rows == [(812,1,0,20,720,288), (197,1007,16,12,504,504),
                (860,11,0,20,288,720), (149,987,16,12,504,504)]
assert all((a[0]+b[0])%p == 0 and chi(a[0]*b[0]) == 1
           for a,b in zip(rows[::2],rows[1::2]))
assert [(a,b,a*b,t) for a,b,t in product((1,-1),repeat=3)
        if a*t == b*t == 1] == [(1,1,1,1),(-1,-1,1,-1)]
print(rows)
