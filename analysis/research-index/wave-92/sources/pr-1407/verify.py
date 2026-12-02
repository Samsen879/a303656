R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def pell(m, p):
    def mul(a, b):
        y, z = a
        x, w = b
        return (y*x+250*z*w) % p, (y*w+x*z) % p
    a, b = (1, 0), beta
    while m:
        if m & 1:
            a = mul(a, b)
        b = mul(b, b)
        m //= 2
    return a

def data(a, b):
    L, C = 4*a*a+25*b*b, a*a+5*b*b
    F = L*C-9*a*a*b*b
    return L, C, F, (250*C-L)**2+9000*a*a*b*b

L,C,F,_ = data(6,1)
r = (13+18) % 26
assert r == 5 and F+36*r-r*r == 2*L*r*4
assert L*4**2-36*4+C == 51**2
assert 348**2+99**2 == 500*4**4+180*4**2+25

assert data(1,4) == (404,81,32580,394007716)
assert pell(M,25) == (1,0)
y,w = pell(R,25)
assert 2*y*w % 25 == 8
assert (404*8**2-24*8+81) % 25 == 20

B = 10**20
assert 29*B**2 < 10**42 and 6*B**2 < 10**41
assert (12*10**42+3)*66 < 10**45
assert 2*30**6*3**5*16*3 < 10**14
m0 = 10**116
assert R > m0 and 10**108 < m0
assert 2*m0 > 87*3+10**108*(1+118*3)
assert 2**25 < beta[0] and beta[0]+16*beta[1] < 2**27
assert pell(R,4) == pell(M,4) == (1,0)

q = 4259**2
assert pell(M,q) == (1,0)
y,w = pell(R,q)
Z = 2*y*w % q
assert (2*(500*Z**4+180*Z*Z)+73) % q == 4259*4017
print("sharp Z cutoff 4; resultant 394007716; native box 10^20; e73 verified")
