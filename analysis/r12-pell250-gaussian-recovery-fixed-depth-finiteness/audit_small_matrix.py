from math import isqrt
from hashlib import sha256

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def mul(z, w, d=-1):
    x, y = z
    u, v = w
    return x*u+d*y*v, x*v+y*u

def power(z, e, d, mod=None):
    def step(a, b):
        out = mul(a, b, d)
        return out if mod is None else tuple(v % mod for v in out)
    a = (1, 0)
    while e:
        if e & 1:
            a = step(a, z)
        z = step(z, z)
        e //= 2
    return a

def norm(z):
    return sum(t*t for t in z)

def conj(z):
    return z[0], -z[1]

def divide(z, w, rounded=False):
    n = norm(w)
    a, b = mul(z, conj(w))
    if rounded:
        return (2*a+n)//(2*n), (2*b+n)//(2*n)
    if a % n == b % n == 0:
        return a//n, b//n

def ggcd(z, w):
    while norm(w):
        a, b = mul(w, divide(z, w, rounded=True))
        z, w = w, (z[0]-a, z[1]-b)
    return z

def recover(q, a):
    T, N, B = 5*a, 2*q-1, 5*q*q*a-4
    E = (q-1)*T-1
    delta = N*T*T+(N-5)*T-1
    L = isqrt(delta)
    assert E*E + delta == 5*a*B
    if L*L != delta:
        return None, set()
    pi = (-1, 2)
    gamma, = [(E, l) for l in (L, -L) if divide((E, l), pi) is not None]
    total = divide(gamma, pi)
    pair = tuple(3*q*t for t in total)
    assert norm(pair) == 9*q*q*a*B
    g = ggcd((a, 0), gamma)
    assert norm(g) == a
    pairs = set()
    for u in ((1,0), (0,1), (-1,0), (0,-1)):
        gz = mul(u, g)
        z, w = conj(gz), conj(divide(total, gz))
        x, y = z
        if w == (q*x+(10-2*q)*y, (2*q-2)*x+(q+4)*y):
            assert norm(z) == a and norm(w) == B
            pairs.add((z,w))
    return pair, pairs


hits=0
for q in range(17,100,2):
 for a in range(1,400,2):
  if a%5==0:continue
  B=5*q*q*a-4
  pair,actual=recover(q,a)
  direct=set()
  for x in range(-isqrt(a),isqrt(a)+1):
   y0=isqrt(a-x*x)
   if x*x+y0*y0!=a: continue
   for y in {y0,-y0}:
    w=(q*x+(10-2*q)*y,(2*q-2)*x+(q+4)*y)
    if norm(w)==B:direct.add(((x,y),w))
  assert actual==direct
  if pair:hits+=1
print("PASS: independent matrix enumeration, scalar hits",hits)
