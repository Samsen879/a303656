from hashlib import sha256
from math import gcd

def val(f, x, m=None):
    y = 0
    for a in reversed(f):
        y = y*x+a
        if m is not None:
            y %= m
    return y

t = 5**10
G = [3**540-3**113+7986363]+[0]*26+[1]
G[20] = -1
J = [
    5381284837157576493968095334131490299256700951879210,
    -229608164970562433477333547624,
    115317583173713826811253039696,
    -37901072305583309832938956677457113765162456,
    90522836455120946958258013249,
    419896848249333107808546023793,
    5381284837157576560703925766973939987866125002085904,
]
assert sha256(",".join(map(str,J)).encode()).hexdigest() == (
    "4d1fadf79a04c3c2ac9f8b868b710caa9c2dc778646a87be547367a0b553ec46"
)
assert J[-1] == 73357241204652568100409148**2
N = val(G,t)
C,r = divmod(N,441*39929)
assert r == 0 and C.bit_length() == 832 and C%7 == 1
assert gcd(C,val(J,t)) == 1

assert N%343 == 98
assert (27*pow(t,26,7)-20*pow(t,19,7))%7 == 5
assert val(J,t,7) == 1
assert 5 not in {d*d%7 for d in range(7)}
for u in range(1,7):
    x = t+7*u
    assert val(J,x,49)*val(G,x,49)%49 == 35*u%49

# Same fixed quotient, next-depth positive control.
x = t+49
assert val(J,x,343)*val(G,x,343)%343 == 0
assert (14**2+21**2+49)%343 == 0
assert 2*2%7 != 0  # Hensel derivative for P/7 at 2.
print("same J*: all six first-depth classes fail; t+49 lifts")
