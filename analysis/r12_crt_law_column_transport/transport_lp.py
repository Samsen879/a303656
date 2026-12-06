"""Small exact max-min LP, with independently checked primal and dual."""
from fractions import Fraction as F
from itertools import combinations


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def solve_square(A,b):
    """Exact Gauss-Jordan; return None for a singular system."""
    N=len(b)
    X=[[F(x) for x in r]+[F(t)] for r,t in zip(A,b,strict=True)]
    for j in range(N):
        i=next((i for i in range(j,N) if X[i][j]),None)
        if i is None:
            return None
        X[j],X[i]=X[i],X[j]
        z=X[j][j]
        X[j]=[x/z for x in X[j]]
        for i in range(N):
            if i!=j and X[i][j]:
                z=X[i][j]
                X[i]=[a-z*b for a,b in zip(X[i],X[j])]
    return tuple(r[-1] for r in X)


def verify(rows,certificate):
    x,z,y=certificate
    assert sum(x)==1 and min(x)>=0
    assert all(dot(r,x)>=z for r in rows)
    assert y and all(0<=i<len(rows) and v>0 for i,v in y.items())
    assert sum(y.values())==1
    assert all(sum(v*rows[i][j] for i,v in y.items())<=z for j in range(len(x)))


def reduced(rows):
    k=len(rows[0])
    eq=(1,)*k+(0,)
    normals=[tuple(-v for v in r)+(1,) for r in rows]
    normals += [tuple(-int(i==j) for i in range(k+1)) for j in range(k)]
    for active in combinations(range(len(normals)),k):
        A=[eq]+[normals[i] for i in active]
        q=solve_square(A,(1,)+(0,)*k)
        if q is None or any(dot(c,q)>0 for c in normals):
            continue
        y=solve_square(tuple(zip(*A)),(0,)*k+(1,))
        if y is None or min(y[1:])<0:
            continue
        return q[:-1],q[-1],{i:a for i,a in zip(active,y[1:]) if i<len(rows) and a}
    raise AssertionError("finite reduced LP has no optimal basis")


def maximize(rows):
    # A single target-state dual often settles the exact matrix.
    k=len(rows[0])
    bounds=[min(r[j] for r in rows) for j in range(k)]
    j=max(range(k),key=bounds.__getitem__)
    i=min(range(len(rows)),key=lambda r:max(rows[r]))
    if bounds[j]==max(rows[i]):
        ans=tuple(F(int(t==j)) for t in range(k)),F(bounds[j]),{i:F(1)}
        verify(rows,ans)
        return ans
    active=[i]
    while True:
        x,z,y=reduced([rows[i] for i in active])
        worst=min(range(len(rows)),key=lambda i:dot(rows[i],x))
        if dot(rows[worst],x)>=z:
            ans=x,z,{active[i]:a for i,a in y.items()}
            verify(rows,ans)
            return ans
        assert worst not in active
        active.append(worst)


if __name__=='__main__':
    A=((3,0),(0,1))
    ans=maximize(A)
    assert ans==((F(1,4),F(3,4)),F(3,4),{0:F(1,4),1:F(3,4)})
    try:
        verify(A,(ans[0],ans[1],{0:F(1)}))
    except AssertionError:
        pass
    else:
        raise AssertionError("bad dual accepted")
    print('LP regression: rational mixed optimum 3/4, bad dual rejected')
