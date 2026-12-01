from math import isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))

def power(n,m):
    x,z,a,b = 1,0,39480499,2496966
    while n:
        if n&1:
            x,z = (x*a+250*z*b)%m,(x*b+z*a)%m
        a,b = (a*a+250*b*b)%m,2*a*b%m
        n //= 2
    return x,z

assert 39480499**2-250*2496966**2 == 1
for n in (-44,50000,48576,50000*48576):
    assert not any(n*d >= 0 and isqrt(n*d)**2 == n*d
                   for d in (1,10,-1,-10))

assert E%2 == S%2 == 0
assert power(E,25) == (1,8) and power(S,25) == (1,0)
p = 197
assert prime(p) and power(E,p) == (79,132)
assert power(S,p) == (70,171) and power(7*S,p) == (1,0)
ratios = [power(E+t*S,p)[1]*pow(132,-1,p)%p for t in range(7)]
assert ratios == [1,141,39,0,158,56,196]
assert [pow(z,98,p) for z in ratios] == [1,196,1,0,1,196,1]
assert power(7*S,p*p) == (1,p*97)
assert power(E+3*S,p*p) == (1,p*111)
assert -111*pow(97,-1,p)%p == 74

# Both sides have degree at most six.
A,B = -367949,2299102
for x in range(7):
    P = x**3+2*x*x+6426*x-12148
    assert P*P-100*(x+2)*(-A*x-B) == (
        (x**4+352*x*x+48576)*(x*x+4*x+12504))
p = 130267
delta = B*B-4*A*A
assert prime(p) and delta%p == 0 and delta//p%p == 75507
assert pow(A,(p-1)//2,p) == p-1 and pow(10,(p-1)//2,p) == 1

# Original e=73 replay, separate from chart rationality.
p = 4259
assert power(S,p*p) == (1,0)
z = power(E,p*p)[1]
assert (1000*z**4+360*z*z+73)%(p*p) == p*4017
print("OK")
