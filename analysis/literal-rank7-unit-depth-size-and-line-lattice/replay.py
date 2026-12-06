from math import gcd, isqrt

def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))

def width(M,F,S):
    return isqrt(M*S)//F

def phase_zero(a,b,F):
    return a*b*(a*a-b*b)%F == 0

assert prime(7817) and 61**2+64**2 == 7817
assert phase_zero(61,-64,125) and 125**2 <= 2*7817 < 2*125**2

F = 125
assert prime(2237) and 11**2+46**2 == 2237
assert 46*2+11*3 == F and gcd(2,3) == 1
assert width(13,F,13) == width(1013,F,13) == 0
assert (-116)**2+125**2 == 2237*13
assert 22**2+23**2 == 1013 and (1013-13)%F == 0
assert gcd(2237,1013) == 1 and 1013%13 != 0
assert (2237*133)%49 != 0 and (2237*133)%7 == 0

# Exact lift of the inert-scaling countercontrol to 5**8.
P = 5**8
q = 13*pow(1013,-1,P)%P
e = 0
for j in range(7):
    m = 5**(j+1)
    u = q*pow(81,-e,5*m)%(5*m)
    assert (u-1)%m == 0
    e += 5**j*((u-1)//m)
assert e == 48350 and 1013*pow(81,e,P)%P == 13

N = 3**540+5**270-3**113-5**200+7986363
C,rem = divmod(N,441*39929)
assert rem == 0 and C.bit_length() == 832
S = 39929
assert prime(S) and 100**2+173**2 == S and gcd(C,S) == 1
assert 273**2+73**2 == 2*S and gcd(273,73) == 1
assert 173*100+100*(-173) == 0

caps = []
for h in range(86,91):
    F = 5**h
    k = 0
    while F**(2*(k+1)) <= C*2**(k+1):
        k += 1
    caps.append(k)
assert caps == [2,2,2,2,1]

F = 5**90
assert F > S and width(C,F,S).bit_length() == 215
assert isqrt(2*S*C)//F**2 == 68
assert isqrt(4*S*C)//F**2 == 97
print("zero-weight caps:", caps, "conditional h=90 widths: 68, 97")
