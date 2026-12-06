from math import gcd, isqrt, prod
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)
def mul(a,b,m=None):
    x,y=a; u,v=b
    p,q=x*u+250*y*v,x*v+y*u
    return (p,q) if m is None else (p%m,q%m)
def pell(k,m=None):
    base=BASE; r=(1,0)
    for b in reversed(bin(k)[2:]):
        if b=='1':
            r=mul(r,base,m)
        base=mul(base,base,m)
    return r
def W(z):
    return 100*z**4+36*z*z+5
p, M = 1439, 2017
D = p*p*M
t, period = 957018684, 3030034285770047
assert E >= 2 and M == 44**2+9**2
assert all(q % a for q in (p, M, 46727) for a in range(2, isqrt(q)+1))
assert p % 4 == 46727 % 4 == 3
for q, value in ((p**3, 1232*p*p), (M*M, 1186*M)):
    assert pell(S*period, q) == (1, 0)
    assert W(pell(E+t*S, q)[1]) % q == value
assert W(pell(E+205*S, p*p)[1]) % (p*p) == 276*p

X1, Z1 = BASE
Z2 = 2*X1*Z1
assert Z2 == 197162927332068
assert 50*Z1**2+9 < 275*D**2 < 50*Z2**2+9
for q in (2**7, 3**3, 7**2, 23**2, 11):
    assert pell(E, q) == pell(S, q) == (1, 0)

mods = (2**16, 3**6, 7**4, 23**4)
squares = [{x*x % q for x in range(q)} for q in mods]

def old_sieve(h):
    return all((11+5*pow(D, -1, q)*h) % q in a
               for q, a in zip(mods, squares))

def K(h):
    return 25*D+4*h

assert old_sieve(142) and K(142) == 110407**2+303688**2
assert K(142) % 11**2 == 0 and K(142) % 11**3 != 0
assert old_sieve(262) and K(262) == 17*46727*131447
assert K(262) % 46727**2 != 0

a, L = 0, 1
for b, q in ((5, 2**18), (9, 3**6), (1, 7**4), (1, 23**4), (1, 5)):
    a += L*((b-a)*pow(L, -1, q) % q)
    L *= q
assert (a, L) == (305222152339849221, 642008767121326080)
h = (121*a*a-25*D)//4
assert h > 0 and K(h) == (11*a)**2 and old_sieve(h)
assert h*D % 5 == 3
assert W(Z2)//D > 4*h+100

z, d, u, h, r = 22, 1233, 19013, 2390, 6741
c, k = 50*z*z+9, 25*d+4*h
assert W(z) == d*u and r*r == 11+h*u
assert u == 97**2+98**2 and k == 193**2+56**2
assert (c, 2*r) == (97*193+98*56, 98*193-97*56)
assert 348**2+10821**2 == 5*W(z)
print("corrected height, represented-family exclusion and controls checked")