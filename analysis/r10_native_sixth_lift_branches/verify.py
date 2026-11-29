from ramified import residual, k

def F(x, q):
    rows = [[k[i]] + x[8*i:8*i+8] for i in range(4)]
    return residual(rows, q, twist=1) + [(x[0]-1) % q]

w = [1,1328004,865173,515169,411079,743428,1186944,1613964,
     192757,231404,820869,544098,74021,607405,1372448,1450482,
     1357220,261212,130935,219466,1045101,792722,1723227,
     602393,804917,8194,1718407,9004,585,73,66,55]
bad = [1,370,1211,611,471,829,682,990,1071,503,60,115,1157,
       931,528,704,1063,336,189,203,343,172,1254,1188,58,307,
       889,699,1267,106,44,99]
m = 11**3
assert not any(F(w, m*m))

for x, a, b, carry in [([t % m for t in w], 605, 242, 0),
                        (bad, 1210, 363, 968)]:
    f = F(x, m*m)
    assert all(t % m == 0 for t in f)
    def left(u):
        return a*u[24] + b*u[25] + u[28]
    assert left(f) % (m*m) == m*carry
    for j in range(32):
        y = x[:]
        y[j] += m
        assert (left(F(y, m*m)) - left(f)) % (m*m) == 0
from math import prod

def exact_affine_count(x, modulus):
    f=F(x,m*m)
    assert all(value%m==0 for value in f)
    b=[(-value//m)%modulus for value in f]
    columns=[]
    for j in range(len(x)):
        y=x[:]
        y[j]+=m
        g=F(y,m*m)
        assert all((u-v)%m==0 for u,v in zip(g,f))
        columns.append([((u-v)//m)%modulus for u,v in zip(g,f)])
    A=list(map(list,zip(*columns)))
    rows,cols=len(A),len(A[0])
    pivots=[]
    def scale(x):
        d=1
        while x%11==0:
            d*=11
            x//=11
        return d
    while len(pivots)<min(rows,cols):
        s=len(pivots)
        candidates=[(scale(A[i][j]),i,j) for i in range(s,rows) for j in range(s,cols) if A[i][j]]
        if not candidates:
            break
        d,i,j=min(candidates)
        A[s],A[i]=A[i],A[s];b[s],b[i]=b[i],b[s]
        for u in A:
            u[s],u[j]=u[j],u[s]
        k=pow(A[s][s]//d,-1,modulus)
        A[s]=[(t*k)%modulus for t in A[s]];b[s]=b[s]*k%modulus
        assert A[s][s]==d
        for i in range(s+1,rows):
            k,rem=divmod(A[i][s],d)
            assert not rem
            A[i]=[(u-k*v)%modulus for u,v in zip(A[i],A[s])]
            b[i]=(b[i]-k*b[s])%modulus
        for j in range(s+1,cols):
            k,rem=divmod(A[s][j],d)
            assert not rem
            for i in range(rows):
                A[i][j]=(A[i][j]-k*A[i][s])%modulus
        pivots.append(d)
    assert all(A[i][j]==(pivots[i] if i==j and i<len(pivots) else 0) for i in range(rows) for j in range(cols))
    if any(b[i]%d for i,d in enumerate(pivots)) or any(b[len(pivots):]):
        return pivots,0
    return pivots,prod(pivots)*modulus**(cols-len(pivots))

good=[i%m for i in w]
for x in [good,bad]:
    ds5,n5=exact_affine_count(x,11**2)
    assert ds5==[1]*25 and n5==11**14
    ds6,n6=exact_affine_count(x,11**3)
    assert ds6==[1]*25+[121]*3
    assert n6==(11**18 if x==good else 0)
    print("selected x mod 11^3:",x,"N5=",n5,"N6=",n6)

