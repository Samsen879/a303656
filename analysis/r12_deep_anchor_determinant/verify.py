from math import isqrt

def witness(k):
    c, d = 8+42*k, 14+84*k
    s0, s2, s6 = (3**(c+i)+5**(d+i) for i in (0,2,6))
    assert (s0%49,s2%49,s6%49) == (13,13,20)
    assert (s2-s0)%98 == 0
    X = 5**(2*d+12)
    K = (s2-s0)//98+1
    j = (K+isqrt(2*((X-s0)//49)-K*K))//2
    u = next(x for x in range(j+1,j+8)
             if (x*x+(K-x)**2)%7 and ((x-1)**2+(K-x-1)**2)%7)
    v = K-u
    n = s0+49*(u*u+v*v)
    assert s6<X<n<2*X
    assert n-s2 == 49*((u-1)**2+(v-1)**2)
    assert (n-s6)%49 == 42
    return n, (s0,s2,s6), X

assert pow(3,42,49) == pow(5,42,49) == 1
delta = ((3**2-1)*(5**6-1)-(5**2-1)*(3**6-1))//8
assert delta == 13440 and delta%49 == 14
n, (s0,s2,s6), X = witness(0)
assert n == 9094947017729720974579799787
z = isqrt((X-s6)//49)+1
other = s6+49*z*z
assert other == 9094947017729949951176657978
assert X<other<2*X and (other-n)%7 == 0
assert (other-s0)%49 == (other-s2)%49 == 7
for k in (1,2,32,256):
    witness(k)
print("PASS")
