from math import comb, isqrt
import rank7_theta_good_reduction as m
c = m.c

def ev(f, x, p):
    z = 0
    for b in reversed(f):
        z = (z*x+b) % p
    return z

def h(p, x):
    d = x-c.t
    return -d*ev(c.G,x,p)*ev(c.J,d,p) % p

def evalmod(f, x, u, p):
    v = []
    for b in reversed(f):
        v = (c.remainder(c.mul(v,x),u,p) if v else []) or [0]
        v[0] += b
        v = c.trim(v,p)
    return v

def curve_value(u, p):
    return c.remainder(c.mul([c.t,-1],c.mul(
        evalmod(c.G,[0,1],u,p), evalmod(c.J,[-c.t,1],u,p))),u,p)

def quotient(u, b, p):
    u = u[:]
    q = [0]*(len(u)-len(b)+1)
    for j in range(len(q)-1,-1,-1):
        q[j] = u[j+len(b)-1] % p
        for i,a in enumerate(b):
            u[j+i] -= q[j]*a
    assert not c.trim(u,p)
    return q

def word(u, p):
    w = 0
    for j,b in enumerate(m.factors[p]):
        if not c.remainder(u,b,p):
            u = quotient(u,b,p)
            w ^= m.expect[p][1][j]
    return w ^ sum(m.character(u,b,p)<<j for j,b in enumerate(m.factors[p]))

mu = [x for x in range(1,29) if pow(x,7,29)==1]
assert len(mu)==7
cosets = [{r*x%29 for x in mu} for r in (1,2,4,8)]
assert len(set.union(*cosets))==28
assert [sum(pow(h(29,x),14,29)==28 for x in s)
        for s in cosets] == [4,5,5,3]
assert h(29,0)==23 and pow(23,14,29)==1 and h(37,0)==0

cubics = ([36,8,9,1],[36,28,29,1])
assert all(c.degrees(f,37)==[3] for f in cubics)
assert m.product(cubics,37)==[1]*7
rows = {}
for p in (29,37):
    a = -m.F[0] % p
    z = a*pow(-c.t,-1,p) % p
    out = {0:word([-z,1],p)}
    for k in range(1,p):
        if p==29:
            if any(pow(r,7,p)==k for r in range(1,p)):
                continue
            fs = [[-k]+[0]*6+[1]]
        else:
            r = pow(k,31,p)
            fs = [[-r%p,1]]+[[v*pow(r,3-i,p)%p for i,v in enumerate(f)]
                              for f in cubics]
        assert m.product(fs,p)==[-k%p]+[0]*6+[1]
        values = [curve_value(u,p) for u in fs]
        if all(c.power(v,(p**(len(u)-1)-1)//2,u,p) in ([],[1])
               for u,v in zip(fs,values)):
            u = c.trim([comb(7,i)*c.t**i*a**(7-i)-(k if i==7 else 0)
                        for i in range(8)],p)
            out[k] = word([v*pow(u[-1],-1,p)%p for v in u],p)
            if k==124%p:
                assert all(values)
    rows[p] = out

assert rows[29]=={0:27,2:27,3:24,4:23,6:5,7:15,8:6,9:18,10:24,
                  14:3,18:9,19:10,20:10,24:10}
assert rows[37]=={0:114,3:828,13:281,30:795,36:78}
keep = {p:{k for k,w in rows[p].items() if (w&m.expect[p][3]).bit_count()%2}
        for p in rows}
assert keep=={29:{0,2,3,4,6,8,10,18,19,20,24},37:{13,30}}
assert (rows[29][124%29],rows[37][124%37])==(6,281)

JX = [sum(comb(j,i)*c.J[j]*(-c.t)**(j-i) for j in range(i,7))
      for i in range(7)]

def determinant(A):
    sign, prev = 1, 1
    for k in range(len(A)-1):
        i = next((i for i in range(k,len(A)) if A[i][k]),None)
        if i is None:
            return 0
        if i!=k:
            sign = -sign
            A[i],A[k] = A[k],A[i]
        p = A[k][k]
        for i in range(k+1,len(A)):
            for j in range(k+1,len(A)):
                q,r = divmod(p*A[i][j]-A[i][k]*A[k][j],prev)
                assert r==0
                A[i][j] = q
        prev = p
    return sign*A[-1][-1]

def norm(k):
    A = [[0]*7 for _ in range(7)]
    for i in range(7):
        for j,v in enumerate(JX):
            A[(i+j)%7][i] += v*(k if i+j>=7 else 1)
    return (c.t**7-k)*(c.G[0]**7+k**20*(k-1)**7)*determinant(A)

ks = [k for k in range(1,1074) if all(k%p in keep[p] for p in keep)]
assert len(ks)==22 and ks[:2]==[87,124]
for k in ks:
    n = norm(k)
    assert n<0 or isqrt(n)**2!=n
print("Degree-six obstruction verified. All 22 degree-seven norms fail.")