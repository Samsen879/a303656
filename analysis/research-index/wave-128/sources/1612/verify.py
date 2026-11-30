from math import gcd

def mul(a, b):
    z = [0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            z[i+j] += u*v
    return z

def add(a, b):
    z = [0]*max(len(a),len(b))
    for w in (a,b):
        for i,u in enumerate(w):
            z[i] += u
    return z

def rem(a, f):
    n = len(f)-1
    a = [v%3 for v in a]+[0]*max(0,n-len(a))
    for i in range(len(a)-1,n-1,-1):
        u = a[i]%3
        for j,v in enumerate(f[:-1]):
            a[i-n+j] -= u*v
    return [v%3 for v in a[:n]]

def power(a, n, f):
    a,z = rem(a,f),[1]
    while n:
        if n&1:
            z = rem(mul(z,a),f)
        a = rem(mul(a,a),f)
        n //= 2
    return z

def val(a, x):
    y = 0
    for u in reversed(a):
        y = y*x+u
    return y

t = 5**10
A = 3**540-3**113+7986363
G = [A]+[0]*26+[1]
G[20] = -1
C,r = divmod(val(G,t),441*39929)
assert r == 0 and C.bit_length() == 832 and gcd(C,3) == 1
assert A%9 == 6 and val(G,t)%27 == 9
alpha = 13
assert val(G,alpha)%27 == 0 and t%27 == 22
assert sum(i*u*alpha**(i-1) for i,u in enumerate(G) if i)%3 == 1
assert ((t-alpha)//9)%3 == 1

F = [1]*7
assert [x%3 for x in mul([0]*20+[-1,1],F)] == [x%3 for x in G]
assert [pow(3,i,7) for i in range(1,7)] == [3,2,6,4,5,1]

a = [3,2,1,6,3,5,7,0,7]
b = [0,6,6,2,2,4,7,2]
c = [0,6,5,0,4,6,6,1]
assert tuple(sum((x&1)<<i for i,x in enumerate(z))
             for z in (a,b,c)) == (373,64,132)
assert all(val(z,1)%3 for z in (a,b,c))
assert tuple(next(i for i,u in enumerate(z) if u%3)
             for z in (a,b,c)) == (1,3,2)

delta = mul([1,-1],add(mul(b,b),mul(c,c)))
k = (3**6-1)//2
assert rem(delta,F) == [0,1,2,0,2,0]
assert power(delta,k,F) == [2,0,0,0,0,0]
assert any(rem(a,F))
unit_delta = add(delta,[-x for x in mul(a,a)])
assert rem(unit_delta,F) == [2,2,2,2,0,2]
assert power(unit_delta,k,F) == [1,0,0,0,0,0]

# Same G, opposite local control (a,b,c)=(1,1,X), s=3.
assert (2*((t-alpha)//9)-1)%3 == 1
assert power(mul([1,-1],[1,0,1]),k,F) == [1,0,0,0,0,0]
assert (t-9)%3 == 1
print("native slope class: empty; opposite control passes all three factors")
