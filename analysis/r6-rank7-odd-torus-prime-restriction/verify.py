from hashlib import sha256
from math import gcd, isqrt

P = 39929
C, rem = divmod(3**540+5**270+7986363-3**113-5**200,441*P)
T = P*C
r = isqrt(T)
M = T-r*r
y = 2072952934635086270894065231365460160524961817344215977440181424
z = -26426022805358889314941679985477414359124970748762360781955655
assert rem == 0 and C.bit_length() == 832
assert y*y+P*z*z == M and gcd(C,2*P*M*r*y*z) == 1
assert P%4 == 1 and pow(C%P,(P-1)//2,P) == P-1

def mul(g,h):
    a,b = g
    c,d = h
    return (a*c-P*b*d)%C, (a*d+b*c)%C

inv = pow(r,-1,C)
beta = y*inv%C,z*inv%C
E = C*C-1
E //= E & -E
assert E.bit_length() == 1657 and E.bit_count() == 840
w = (1,0)
for bit in bin(E)[2:]:
    w = mul(w,w)
    if bit == "1":
        w = mul(w,beta)
a,b = w
assert (a*a+P*b*b)%C == C-1
assert tuple(gcd(C,k) for k in (b,a,P*z*b-y*a,z*a+y*b)) == (1,1,1,1)
assert sha256(f"{a},{b}".encode()).hexdigest() == (
    "50277b6811819213ec30b09f92a22eba1c871a87750ad78608a170c4c6dc6881"
)
print('PASS literal ring certificate; the four gcds equal 1')
