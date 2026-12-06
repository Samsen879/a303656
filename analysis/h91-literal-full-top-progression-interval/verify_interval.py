from math import gcd, isqrt

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E,S)
d, rem = divmod(S,657*275*g)
assert (g,rem,d%13) == (600836544,0,0)

def D(n,t,M):
    a,b = 2,t
    for bit in bin(n)[2:]:
        mid = (a*b-t)%M
        a,b = (mid,(b*b-2)%M) if bit=='1' else ((a*a-2)%M,mid)
    return a

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

B,K = 20736*55*d,16384
blocked = bytearray(K+1)
for r in range(2,4097):
    if B%r and prime(r):
        for j in range((-pow(B,-1,r))%r,K+1,r):
            blocked[j] = 1

tested = 0
for j in range(1,K+1):
    if not blocked[j]:
        tested += 1
        assert D(15*g*d,38,1+B*j) != 1
assert tested == 8452

p = 2073601
assert prime(p) and 327884**2%p == 10
lam = pow(3+327884,2,p)
assert pow(lam,10368,p) == 1
assert all(pow(lam,10368//q,p) != 1 for q in (2,3))
assert pow(p-11,(p-1)//2,p) == p-1
for n in (15*g*d,1728*d,1728*(d//13)):
    assert gcd(p*p,D(n,38,p*p)-1) == p
print("PASS literal progression and coarse physical control")
