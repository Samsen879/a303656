from math import gcd, isqrt

J = 441*39929
A,B = 3**113,5**200
U,V = 3**427,5**70
c = 7986363
a,b = A*U,B*V
R = a+b-A-B
C,rem = divmod(R+c,J)
D = a*(U-1)+b*(V-1)
D2 = a*(U-1)**2+b*(V-1)**2
p = 467

assert rem == 0 and C.bit_length() == 832 and c == 3*449*77**2
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert gcd(p,2*J*c*a*b*(a+b)*(U-1)*(V-1)) == 1
assert C%p == 79 and gcd(C,D) == 1
assert D%p == 0 and D//p%p == 364 and D2%p == 89
assert (R+c*168**2)%p == 0 and (2*c*168)%p != 0

for e,t in ((1,7295068548433),(2,23801850587316817)):
    N,rem = divmod(R+c*t*t,J)
    assert rem == 0 and t%(16*J) == 1
    assert N.bit_length() == 832 and N%16 == C%16
    assert N%p**e == 0 and N//p**e%p == 143
    g = gcd(N,D)
    assert g%p == 0 and g%p**2 != 0
    k = N.bit_length()
    S = gcd(N,pow(g,k,N))
    B = S//gcd(S,pow(N//g,k,S))
    assert S%p**e == 0 and S%p**(e+1) != 0
    assert (B%p == 0) == (e == 1)
print('PASS literal no-hit and equal-raw-hit opposite target valuations')
