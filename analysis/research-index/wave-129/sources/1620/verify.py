from hashlib import sha256

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out

def val(f, x):
    y = 0
    for v in reversed(f):
        y = y*x+v
    return y

def pack(v):
    return sum((x&1)<<i for i,x in enumerate(v))

def det(rows):
    a = [r[:] for r in rows]
    n = len(a)
    last = sign = 1
    for k in range(n-1):
        r = next((i for i in range(k,n) if a[i][k]),None)
        if r is None:
            return 0
        if r != k:
            a[k],a[r] = a[r],a[k]
            sign = -sign
        v = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a[i][j],res = divmod(v*a[i][j]-a[i][k]*a[k][j],last)
                assert res == 0
            a[i][k] = 0
        last = v
    return sign*a[-1][-1]

def matrix(polys, k):
    return [[0]*i+f+[0]*(k-i) for f in polys for i in range(k+1)]

def binary_solve(cols, rhs):
    basis = {}
    for i,v in enumerate(cols):
        tag = 1<<i
        while v and v.bit_length() in basis:
            a,b = basis[v.bit_length()]
            v ^= a
            tag ^= b
        if v:
            basis[v.bit_length()] = v,tag
    tag = 0
    while rhs:
        a,b = basis[rhs.bit_length()]
        rhs ^= a
        tag ^= b
    return len(basis),tag

t = 5**10
G = [3**540-3**113+7986363]+[0]*26+[1]
G[20] = -1
C,r = divmod(val(G,t),441*39929)
assert r == 0 and C.bit_length() == 832

def residual(P,Q,D,J):
    pp,qq,dd = [mul(a,a)+[0] for a in (P,Q,D)]
    return [pp[i]+qq[i]-t*dd[i]+(dd[i-1] if i else 0)-g
            for i,g in enumerate(mul(J,G))]

P = [1,4,3,2,2,0,2,7,1,4,7,1,7,2,2,5,4]
Q = [3,4,7,2,6,0,6,3,1,6,1,7,7,2,0,0,5]
D = [0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,1,4]
J = [10,0,0,0,1,1,0]
assert all(v%16 == 0 for v in residual(P,Q,D,J))
assert (pack(D),pack(P),pack(Q)) == (36868,40325,73093)
assert Q[-1]%2
assert binary_solve(list(map(pack,matrix((D,P,Q),7))),0)[0] == 24

cols = [pack(f)<<i for f in (P,Q,mul([1,1],D)) for i in range(17)]
cols += [pack(G)<<i for i in range(7)]
for k in range(4,77):
    f = residual(P,Q,D,J)
    assert all(v%(1<<k) == 0 for v in f)
    rank,tag = binary_solve(cols,pack([v>>k for v in f]))
    assert rank == 34
    for z,off,step in ((P,0,k-1),(Q,17,k-1),(D,34,k-1),(J,51,k)):
        for i in range(len(z)):
            z[i] += ((tag>>(off+i))&1)<<step
assert det(matrix((P,Q),15))%8 == 4 and D[-1]%8 == 4

P3 = [41913,20912,27075,12250,11450,2800,28250,27275,43225,
      5600,44475,16025,30475,5650,4650,38025,45400]
Q3 = [18659,20384,23875,2650,41050,18400,38650,15675,43025,
      38250,33425,33875,47275,45250,9200,46400,18225]
D3 = [6976,10200,825,24400,41400,27000,10800,14400,27600,
      13200,42000,12000,47025,46800,42200,16425,22600]
J3 = [44850,35400,12200,34200,25,21225,22600]
assert det(matrix((P3,Q3),15))%9 == 3
assert det(matrix((D3,P3,Q3),7))%3 != 0
assert P3[-1]%3 == D3[-1]%3 == 1

m = 1<<77
M = 27*m
K = [(v+m*((w-v)*pow(m,-1,27)%27))%M for v,w in zip(J,J3)]
K[0] -= M*(val(K,t+1)//M+1)
assert all(v%m == 0 for v in residual(P,Q,D,K))
assert all(v%27 == 0 for v in residual(P3,Q3,D3,K))
assert val(G,t+1) > 0
assert val(K,t+1) == -1249921365823188009402374
digest = sha256(",".join(map(str,K)).encode()).hexdigest()
assert digest == "157d31a80f19ce9e22b7f992b7fd6ef7fa05a5c2c870a36540d9871acc6aa2fd"
print("Jacobian valuations: 38, 1")
print("J(t+1):", val(K,t+1))
print("J coefficient SHA-256:", digest)
