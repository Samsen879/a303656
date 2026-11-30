from math import gcd
from hashlib import sha256

def engine(n):
    def trim(a):
        while a and not a[-1]:
            a.pop()
        return a

    def add(a,b,sign=1):
        c = [0]*max(len(a),len(b))
        for j,v in enumerate(a):
            c[j] = v
        for j,v in enumerate(b):
            c[j] = (c[j]+sign*v)%n
        return trim(c)

    def mul(a,b):
        if not a or not b:
            return []
        c = [0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i+j] += x*y
        return trim([v%n for v in c])

    def div(a,b):
        d = gcd(n,b[-1])
        if d != 1:
            raise ArithmeticError(d)
        inv = pow(b[-1],-1,n)
        c = a[:]
        q = [0]*max(0,len(a)-len(b)+1)
        while len(c) >= len(b):
            k = len(c)-len(b)
            q[k] = c[-1]*inv%n
            for j,v in enumerate(b):
                c[j+k] = (c[j+k]-q[k]*v)%n
            trim(c)
        return trim(q),c

    def power(a,e,q):
        a,r = div(a,q)[1],[1]
        while e:
            if e&1:
                r = div(mul(r,a),q)[1]
            a = div(mul(a,a),q)[1]
            e //= 2
        return r

    def bezout(a,b):
        x,y = a,b
        u,v,r,s = [1],[],[],[1]
        steps = 0
        while y:
            k,t = div(x,y)
            x,y = y,t
            u,r = r,add(u,mul(k,r),-1)
            v,s = s,add(v,mul(k,s),-1)
            steps += 1
        assert add(mul(u,a),mul(v,b)) == x
        return x,u,v,steps

    return add,mul,power,bezout

A = 3**540-3**113+7986363
t = 5**10
C,rem = divmod(t**27-t**20+A,441*39929)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
add,mul,power,bezout = engine(C)
Q = [(t**(26-j)-(t**(19-j) if j <= 19 else 0))%C
     for j in range(27)]
G = [A%C]+[0]*19+[C-1]+[0]*6+[1]
assert mul([(-t)%C,1],Q) == G

B = power([0,1],C,Q)
H = add(add(power(B,27,Q),power(B,20,Q),-1),[A%C])
g,U,V,steps = bezout(Q,H)
g0, = g
inv = pow(g0,-1,C)
U,V = mul([inv],U),mul([inv],V)
assert add(mul(U,Q),mul(V,H)) == [1]
z = pow(t,C,C)
assert gcd(C,pow(z,27,C)-pow(z,20,C)+A) == 1
assert [len(f)-1 for f in (Q,H,U,V)] == [26,25,24,25]
assert steps == 26

for n,want in [(65,5),(133,7),(161,1)]:
    z = pow(2,n,n)
    assert gcd(n,(z-1)*(z-2)) == want
assert 65 == 1**2+8**2 and 133%49 == 35 and 161%49 == 14
print("literal: Bezout verified on both components; C UNKNOWN")
