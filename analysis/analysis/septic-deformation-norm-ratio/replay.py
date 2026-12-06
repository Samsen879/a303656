from fractions import Fraction
from math import comb, isqrt
from sympy import Poly, Symbol

t = 5**10
A = 3**540 - 3**113 + 7986363
G = [A] + [0]*26 + [1]
G[20] = -1
J = [1262378016842056331057095518900, 11537212789122740103355209,
     96681450538372321944, 73537484158587515568781932781316410294422,
     1112708390335816053880288912559075518, 3232120046333129426631037033169,
     5381284837157576560703925766973939987866125002085904]

X = Symbol("X")

def degrees(f,p):
    return sorted(q.degree() for q,e in
                  Poly.from_list(f[::-1],X,modulus=p).factor_list()[1]
                  for _ in range(e))

assert degrees(J,73) == [6]
assert isqrt(J[6])**2 == J[6]
# The two proper factor-degree sets for monic G are disjoint.
assert degrees(G,2) == [8,19] and degrees(G,5) == [10,17]

def ev(f,x):
    y = 0
    for a in reversed(f):
        y = y*x+a
    return y

def v7(n):
    assert n
    v = 0
    while n%7 == 0:
        n //= 7
        v += 1
    return v

assert t%7 == 2 and v7(ev(G,t)) == 2
assert ev([i*G[i] for i in range(1,28)],t)%7 == 5
assert list(map(v7,J)) == [16,8,8,5,0,0,0]
assert J[4]%7 == 5 and pow(-25,3,7) == 6
H = lambda x: (t-x)*ev(G,x)*ev(J,x-t)
assert [H(x)%7 for x in range(7)] == [5,4,0,0,1,3,6]
assert [ev(J,x-t)%7 for x in (1,3,4)] == [6,5,5]

def shifted(a,b,k):
    s = [comb(7,j)*t**(7-j) for j in range(8)]
    s[0] -= k
    s[1] += 7*a
    s[2] += 7*b
    return s

def right_segment(s):
    slopes = [(Fraction(v7(s[j]),7-j),j)
              for j in range(7) if s[j]]
    m,j = min(slopes)
    assert sum(q==m for q,_ in slopes) == 1
    return m,7-j

w = t**7
cases = [(2,0,w+7),(2,0,w+49),(6,0,w+49),(6,2,w+49)]
assert [right_segment(shifted(*c)) for c in cases] == [
    (Fraction(1,n),n) for n in (7,6,5,4)
]

for a,b,k in [(2,0,8),cases[-1]]:
    low = [-7*a*t+7*b*t*t-k, 7*a-14*b*t, 7*b]
    assert all(c%2==0 for c in low) and low[0]%4==2

assert 8%7==1 and H(1)%7==4 and ev(J,1-t)%7==6
print("Four ramified branches verified; non-binomial ordinate/norm control verified.")
