from math import isqrt

K = 22610
B, C = 3**92378, 3**K
A, S = (B-C)//2, (B+C)//2
Q = 169*A*S
V = isqrt(2*B*B+25)
top = isqrt(169*(V*V-B*B))
m, q = 2*3**(K+1), 3**(K-1)
a, b = top//5+3, 7*top//11+1

E=(20748,45220,13260,184756,15708,20020,12540)
def gate(v,p,i):
    q=p*p
    marks=tuple(((j&i).bit_count()&1)!=0 for j in range(1,8))
    P=[pow(3,e,q) for e in E]
    def ok(u):
        return all((z:=(u*u-r)%q) and (z%p==0)==m
                   for r,m in zip(P,marks))
    left=(169+(S%q*pow(v,-1,q))**2)%q
    right=(169*v*v+A*A)%q
    for a in range(1,p):
        t=(left*a*a+right*pow(a*a,-1,q))*pow(26,-1,q)%q
        if (left*pow(a,4,p)-right)%p:
            if any(ok(t%p+p*k) for k in range(p)):return True
        elif ok(t):return True
    return False
masks={}
for p,i,want in ((29,3,16),(53,5,36)):
    got={v for v in range(1,p*p) if v%p and gate(v,p,i)}
    base={v%p for v in got}
    assert len(base)==want and len(got)==p*want
    masks[p]=base
def good(limb,x):
    for p,mask in masks.items():
        if x%p==0: return False
        v=(x*pow(169,-1,p) if limb else (A%p)*(S%p)*pow(x,-1,p))%p
        if v not in mask:return False
    return True

def ranks(lo, hi):
    dl, dh = (isqrt(r*r+4*Q) for r in (lo, hi))
    strips = ((lo, hi, dl, dh, m), (-hi, -lo, dh, dl, 2197*m),
              (-hi, -lo, dh, dl, m), (lo, hi, dl, dh, 2197*m))
    counts = []
    for idx,(l, u, rl, ru, stride) in enumerate(strips):
        left, right = (l+rl)//2, (u+ru)//2
        left += int(left*(left-l) < Q)
        assert (left-1)*(left-1-l) < Q <= left*(left-l)
        assert right*(right-u) <= Q < (right+1)*(right+1-u)
        keep = [j for j in range(-(-left//stride), right//stride+1)
                if j%13 and j%q and j%8 in (1, 3, 4, 5, 7)]
        keep=[j for j in keep if good(idx%2,j*stride)]
        assert all(Q%(j*stride) != 0 for j in keep)
        counts.append(len(keep))
    return counts

assert 0 < a <= a+96*m-1 < b <= b+49*m-1 <= top
rows=[ranks(a,a+96*m-1),ranks(b,b+49*m-1)]
assert [sum(rows[i][j] for i in range(2) for j in cols) for cols in ((0,1),(2,3))]==[23,9]
print(rows)

