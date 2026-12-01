from math import gcd, isqrt, prod

P,A,B,Q = 39929,1327,2287,389178389
C,k = divmod(3**540+5**270+7986363-3**113-5**200,441*P)
T = P*C
M = T-isqrt(T)**2
L = 3*A*B*Q
R,h = divmod(M,L)
assert k == h == 0 and gcd(M,T) == gcd(L,R) == 1
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (A,B,P,Q))
assert R.bit_length() == 372 and R%8 == 7
assert pow(2,R-1,R) != 1  # exact compositeness witness

def bit(n,p):
    u = pow(n%p,(p-1)//2,p)
    assert u in (1,p-1)
    return int(u != 1)

def tags(n):
    return tuple(bit(n,p) for p in (3,A,B,P,Q))

assert tags(R) == (0,0,0,1,1)
assert tags(C) == (1,1,1,1,0)

def residual(primes,mask,a):
    delta = prod(p for i,p in enumerate(primes) if mask>>i&1)
    comp = prod(primes)//delta
    t3,tA,tB,tP,tQ = tags(delta)
    eta = (-1)**(1^tP^tB)
    E = 1^tP^tB^tA^tQ
    b,c,j = a^t3^tA, tB^t3^tQ, tQ^t3^tA
    D = 3**a*A**b*B**c*Q**j
    G = eta*P**E
    return tuple(bit(-G*(L//D)*comp if mask>>i&1 else G*D*delta,p)
                 for i,p in enumerate(primes))

for p,expected in ((3947,0),(6899,1)):
    ps = (5,p)
    assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in ps)
    assert all(bit(T,q) == 0 for q in ps)
    assert tags(5*p) == tags(R) and 5*p%8 == R%8
    assert all(residual(ps,m,a) == (expected,)*2
               for m in (1,2) for a in (0,1))
    assert all(residual(ps,m,a) == (0,0)
               for m in (0,3) for a in (0,1))
    u = residual(ps,0,0)
    columns = tuple(tuple(i^j for i,j in zip(residual(ps,1<<k,0),u))
                    for k in range(len(ps)))
    assert columns == ((expected,expected),)*2
    print(ps, columns)
