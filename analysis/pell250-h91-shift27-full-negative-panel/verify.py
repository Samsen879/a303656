from math import isqrt
from runpy import run_path

s = run_path("verify_nine.py")
R, M = s["R"], s["M"]
K, H = 192202593880212558302, 759393183556142237551901
assert K%41 == 7 and H%41 == 0

# Returns (3+sqrt(10))^n in the basis (1,sqrt(10)).
def power(n,q):
    a,b = 1,0
    for bit in bin(n)[2:]:
        a,b = (a*a+10*b*b)%q, (2*a*b)%q
        if bit=="1":
            a,b = (3*a+10*b)%q, (a+3*b)%q
    return a,b

assert power(10,10**10)==(39480499,5*2496966)

def tmod(k,q):
    _,z = power(20*(R+M*k),q)
    z = z*pow(5,-1,q)%q
    return (500*z**4+180*z*z)%q

# Original integral Pell coordinates give 64 | t.
assert R%2==M%2==0
assert power(10*R,9)==power(10*M,9)==(1,0)

# p=2 entries mean 2^e * 3 mod 2^(e+2).
# Odd-p entries mean p^e * r mod p^(e+1).
direct = {
    24:(2,0,3),     27:(2,1,3),    28:(2,0,3),     30:(3,1,1),
    31:(2203,1,410),32:(2,0,3),    34:(83,1,42),   36:(2,0,3),
    37:(439,1,405), 38:(1283,1,1022),39:(3,1,1),   40:(2,0,3),
    41:(1319,1,962),42:(3,1,2),    43:(2,1,3),     44:(2,0,3),
}
assert set(direct)==set(s["D"])
for d,(p,e,r) in direct.items():
    if p==2:
        assert e+2<=6 and (d+27)%2**(e+2)==2**e*r
    else:
        assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
        assert e%2==1 and 0<r<p
        q=p**(e+1)
        assert power(10*M*H,q)==(1,0)
        assert (tmod(K,q)+27+d)%q==p**e*r

assert len(s["E"])==31 and all((54+e)%4==3 for e in s["E"])

p=4259
assert power(10*M*H,p*p)==(1,0)
assert (2*tmod(K,p*p)+73)%(p*p)==p*4017
print("shift 27: 16+31 negative; K,H", K,H,"original e73",p*4017)
