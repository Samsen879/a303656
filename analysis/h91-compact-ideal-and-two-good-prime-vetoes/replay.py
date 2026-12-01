from math import gcd, isqrt

w = 145136801226917022041956472894336429954
v = 145143196559569287228686761269362984834

def data(e):
    a = 11000*e*e + 35600*e - 15989
    b, c = 40000*e*e - 492800, -640000
    J = 9*a*b - 2*a**3 - 27*c
    D = a*a*b*b - 4*b**3 - 4*a**3*c - 27*c*c + 18*a*b*c
    return a, b, c, J, D

def g(e, x):
    a, b, c, _, _ = data(e)
    return ((x+a)*x+b)*x+c

def U(e):
    return 1000*e*e + 4895*e + 7921

def L(e):
    return 391600*e + 782401

# Polynomial identities. Degrees are at most (2,4) in (e,x)
# for the square identity, and at most four in e for the norm.
for e in range(5):
    a, b, c, _, _ = data(e)
    t, u = b+81-11*a, 440-40*a+c
    assert u*u-11*t*u+40*t*t == 64000*U(e)**2
    assert (-40)**3+11*a*40**2-121*b*40+1331*c == 1600*L(e)
    for x in range(5):
        M = x*x+(11-200*e)*x+3600
        P = x*x+11*x+40
        assert M*M-1000*(500-(11*e*e+36*e-16)*x)*P == (x+11)*g(e,x)

for e in (w, v):
    a, b, c, J, D = data(e)
    assert gcd(U(e), D) == 3 and U(e) % 9 == 3 and gcd(U(e), 10) == 1
    assert gcd(b+81-11*a, 440-40*a+c) == 120
    r = 7285
    assert g(e,r) % 32768 == 0 and (3*r*r+2*a*r+b) % 2 == 1
    assert (a+r) % 32 == 0 and (b+r*(a+r)) % 2048 == 1024
    assert ((a+r)**2-4*(b+r*(a+r))) % 32768 == 12288
    assert (g(e,2)%27, (12+4*a+b)%9, (a+6)%3) == (18,3,1)
    assert a%5 == 1 and b%125 == 75 and c%3125 == 625
    assert D % 5**7 == 5**6
    A0 = (11*e*e+36*e-16)//4
    assert g(e,8)%11 == 0 and (192+16*a+b)%11 == 9
    assert (125-8*A0)%11 == 2 and pow(2,5,11) == 10

a, b, c, J, D = data(w)
assert gcd(J,D) == 2 and gcd(L(w),D) == 3 and gcd(J,L(w)) == 1
assert all(p%d for p in (13,571) for d in range(2,isqrt(p)+1))
assert D%13 == 9 and J%169 == 104 and L(w)%13 == 11
assert g(w,6)%13 == 0 and (3*6+a)%13 == 0
assert D%571 == 251 and L(w)%571**2 == 139*571 and J%571 == 51
assert g(w,204)%571 == 0 and (11*204+40)%571 == 0

assert L(w)%5 and (64*L(w)*pow(11,-3,5))%5 in (1,4)
assert 11*L(w)%5 in (1,4)
print("Compact ideal and independent good-prime veto controls passed")
