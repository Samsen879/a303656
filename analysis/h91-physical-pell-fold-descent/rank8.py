from collections import namedtuple
from math import gcd

Ring = namedtuple("Ring", "zero one add sub mul scale")

def ints(M):
    return Ring(0, 1, lambda a,b: (a+b) % M, lambda a,b: (a-b) % M,
                lambda a,b: a*b % M, lambda k,a: k*a % M)

def quadratic(R, b, c):
    # The new generator satisfies z*z - b*z + c = 0.
    def mul(v, w):
        a, z = v
        t, u = w
        zu = R.mul(z, u)
        return (R.sub(R.mul(a, t), R.mul(c, zu)),
                R.add(R.add(R.mul(a, u), R.mul(z, t)), R.mul(b, zu)))
    return Ring((R.zero,R.zero), (R.one,R.zero),
                lambda v,w: tuple(R.add(a,b) for a,b in zip(v,w)),
                lambda v,w: tuple(R.sub(a,b) for a,b in zip(v,w)),
                mul, lambda k,v: tuple(R.scale(k,a) for a in v))

def D(R, n, t):
    two = R.scale(2, R.one)
    a, b = two, t
    for bit in bin(n)[2:]:
        c = R.sub(R.mul(a,b), t)
        if bit == "1":
            a, b = c, R.sub(R.mul(b,b), two)
        else:
            a, b = R.sub(R.mul(a,a), two), c
    return a

def trace_sum(R, t, length):
    A = quadratic(R, t, R.one)
    z = (R.zero, R.one)
    power, total = A.one, A.zero
    for bit in bin(length)[2:]:
        total, power = A.add(total,A.mul(power,total)), A.mul(power,power)
        if bit == "1":
            total, power = A.add(total,power), A.mul(power,z)
    return R.add(R.scale(2,total[0]), R.mul(t,total[1]))

def match(M, R, X, Y, length, guard, J):
    c = R.mul(X,Y)
    e = R.sub(R.add(R.mul(X,X),R.mul(Y,Y)), R.scale(4,R.one))
    A = quadratic(R,c,e)
    S = trace_sum(A,(R.zero,R.one),length)
    u, v = R.mul(guard,R.add(R.scale(2,S[0]),R.mul(c,S[1])))
    return (2*u-356*v)*pow(4*J*length,-1,M) % M

def phases(M, d, h, m, n=11, a=1, b=1, J=11):
    assert M > 1 and d % h == 0 and d//h > 1
    assert gcd(M,6*d*J) == 1
    R = quadratic(ints(M),-356,49284)
    T, Tp = (0,1), (-356,-1)
    G = trace_sum(R,D(R,9*d*m,T),J)
    X, Y = D(R,h*m*a,T), D(R,h*n*b,Tp)
    q1, q3, q9 = (match(M,R,D(R,j,X),D(R,j,Y),9*(d//h)//j,G,J)
                  for j in (1,3,9))
    return q1, (q3-q1) % M, (q9-q3) % M

def ninth_indices(M, d, m, n=11, J=11):
    R = quadratic(ints(M),-356,49284)
    T, Tp = (0,1), (-356,-1)
    G = trace_sum(R,D(R,9*d*m,T),J)
    Y = D(R,d*n,Tp)
    return tuple(match(M,R,D(R,d*m*t,T),Y,9,G,J) for t in (1,4,7))

p = 8566145281
d = int("124886984013317879722942091957552664314968475245668489273114216888918528554656"
        "899355011818276602946376280616697887180395725447156606173982191752267237061"
        "348865154705901088575912436309035881247710157288528519555618133335557671877")
assert gcd(p*p,D(ints(p*p),15*600836544*d,38)-1) == p
for a,b,order in ((1,1,0),(22,16,1),(4,13,3),(16,22,9)):
    assert phases(p,d,d//37,4032*a,63360*b,J=110) == tuple(
        int(order == j) for j in (1,3,9))
assert ninth_indices(p,d,4032,63360,J=110) == (0,0,1)

print("PASS binary rank-eight assigned-order and ninth-index checks")
