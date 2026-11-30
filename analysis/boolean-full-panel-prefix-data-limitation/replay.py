from math import isqrt

X,R,T,j = 442368,432,256,8
lo,hi = X//4,X//2
N = hi-lo
assert N == R*T
b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

raw = [int(b[w] and w%4==1 and w%3==2) for w in range(lo+1,hi+1)]
new = [0]*N
peak = 0
for v in range(R):
    m = sum(raw[v::R])
    F, prev = 0,0
    for k in range(T):
        sign = 1 if (2*j*k//T+v)%2 == 0 else -1
        F += m*(4+sign)
        z = F//(4*T)
        new[v+k*R] = z-prev
        assert new[v+k*R] in (0,1)
        peak = max(peak,abs(z*T-m*(k+1)))
        prev = z
    assert prev == m and sum(new[v::R]) == m

P,root = 331777,125
assert all(P%d for d in range(2,isqrt(P)+1))
assert pow(root,N,P)==1 and pow(root,N//2,P)!=1 and pow(root,N//3,P)!=1
nu = (R//2)*T+j
z = pow(root,-nu,P)
def evaluate(a):
    value = 0
    for c in reversed(a):
        value = (value*z+c)%P
    return value

print(N,R,T,j,sum(raw),sum(new),peak,T)
print(nu,evaluate(raw),evaluate(new))
