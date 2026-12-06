from itertools import product
from math import isqrt

ps, t = (3,7,11), 30
A,B,C = [3**(t+i)+5**(t+j) for i,j in ((3,0),(1,2),(7,1))]
rows = [[(0,b,c),(1,4+b%3,(c+1)%10+1),(2,b+3,c%10+1)]
        for b,c in product(range(1,4),range(1,11))]

def label(a,b,c):
    h = next(h for h in range(0,330,10)
             if (pow(5,t+1+h,9)-C)%9 == 3*a
             and (pow(3,t+7,121)+pow(5,t+1+h,121)-C)%121 == 11*c)
    E = next(E for E in range(0,210,5)
             if (pow(3,t+7+E,49)+pow(5,t+1+h,49)-C)%49 == 7*b)
    return 3**(t+7+E)+5**(t+1+h)

S = [[label(*v) for v in row] for row in rows]
assert len(set(sum(S,[]))) == 90
for row, values in zip(rows,S):
    for v,s in zip(row,values):
        assert all((s-C)%p**2 == p*d for p,d in zip(ps,v))
for d in product(range(1,3),range(1,7),range(1,11)):
    assert sum(all(any(x==y for x,y in zip(d,v)) for v in row)
               for row in rows) == 1

K, X = 1+(B-A)//2, 5**702
q = (K+isqrt(2*(X-A)-K*K))//2
assert max(A,B,C,*sum(S,[])) < X
for step,d,missing in [(10270,(1,1,2),[0]), (113758,(0,1,1),[])]:
    u,v = q+step,K-q-step
    n = A+u*u+v*v
    assert X < n < 2*X and n-B == (u-1)**2+(v-1)**2
    assert all((n-C)%p**2 == p*a for p,a in zip(ps,d))
    if not missing:
        assert (n-C)%27 == 9
    assert [i for i,row in enumerate(S) if not any(
        all((n-s)%p**2 in range(p,p**2,p) for p in ps)
        for s in row)] == missing

from itertools import combinations
from math import prod
axes=tuple(range(3))
for row in rows:
    assert all(len({r[i] for r in row})==3 for i in axes)
    for cut in combinations(axes,2):
        for digits in product(*(range(1,ps[i]) for i in cut)):
            assert any(all(a!=v[i] for a,i in zip(digits,cut)) for v in row)
M=prod(p*p for p in ps)
for omit in range(30):
    d=next(ds for ds in product(*(range(1,p) for p in ps))
           if all(any(x==y for x,y in zip(ds,v)) for v in rows[omit]))
    U=0
    for p,u,a in zip(ps,(0,0,5),d):
        f=A+u*u+(K-u)**2
        assert (f-C)%p==0 and (4*u-2*K)%p
        b=u+p*((C+p*a-f)//p*pow(4*u-2*K,-1,p)%p)
        m=M//p**2
        U+=b*m*pow(m,-1,p*p)
    u=q+1+(U-q-1)%M
    v=K-u
    n=A+u*u+v*v
    assert X<n<2*X and n-B==(u-1)**2+(v-1)**2
    assert [i for i,row in enumerate(S) if not any(
        all(p<=((n-s)%p**2)<p**2 and (n-s)%p==0 for p in ps)
        for s in row)]==[omit]
print("all 30 real targets and all projected phases independently reconstructed")
