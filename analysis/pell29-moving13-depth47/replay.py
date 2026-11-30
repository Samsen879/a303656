from math import isqrt

P = (
    (64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040,
     183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440),
    (65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340,
     773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240),
)

def pell(n, q):
    def mul(a, b):
        y, w = a
        u, z = b
        return (y*u+29*w*z)%q, (y*z+w*u)%q
    ans, base = (1, 0), (9801, 1820)
    while n:
        if n & 1:
            ans = mul(ans, base)
        base = mul(base, base)
        n //= 2
    return ans

def delta(w, k):
    return 1800*k*w*w-k*k+36*k-64

def value(i, k, a, b, q):
    r, m = P[i]
    w = pell(r+m*k, q)[1]
    return delta(w, K+a*pow(b, -1, q)*(w*w-w0*w0)) % q

p, w0, K = 47, 1820, 429399056
assert delta(w0, K) == 1541373104**2
assert 40500*w0**4+1620*w0*w0+13 == 251872962**2+617191837**2
for r, m in P:
    assert pell(r, 100)[1] % 10 == 0 and pell(m, 100) == (1, 0)
    q = 4259**2
    assert pell(m, q) == (1, 0)
    w = pell(r, q)[1]
    assert (2*(40500*w**4+1620*w*w)+73) % q == 4259*4017

r, m = P[1]
assert pell(r, p**3) == (8789, 54764)
assert pell(m, p**3) == (1, 35344)
assert 8789 % p == 0 and 8789 % (p*p)
assert 35344 == 16*p*p
assert pell(P[0][1], p*p) == (1, 0)
assert value(0, 0, 18, 1, p*p) == 1904
assert pow(1904, 23, p) == 1
assert value(1, 0, 18, 1, p*p) == 25*p
assert [a for a in range(18, p*p, p)
        if value(1, 0, a, 1, p*p) == 0] == [1945]
assert [a for a in range(1945, p**3, p*p)
        if value(1, 0, a, 1, p**3) == 0] == [90305]

a, b = 50861, 50
assert (a-90305*b) % p**3 == 0
a_mod = a*pow(b, -1, p) % p
k_mod = (K+a_mod*(81-w0*w0)) % p
assert (1800*81+36-2*k_mod)*(81-w0*w0) % p == 12
beta = ((1800-2*a_mod)*(K-a_mod*w0*w0)+36*a_mod) % p
alpha = a_mod*(1800-a_mod) % p
assert (4*alpha*9**3+2*beta*9) % p == 1
for num, den in ((18, 1), (a, b)):
    A = num*(1800*den-num)
    assert 0 < num < 1800*den
    assert all(isqrt(t*A)**2 != t*A for t in (1, 29))
assert value(1, 0, a, b, p**4) == 7*p**3
assert value(1, 21, a, b, p**5) == 5*p**4
assert value(1, 68, a, b, p**5) == 36*p**4
assert pow(5, 23, p) == p-1
print("18 -> 1945 -> 90305; deep chart: odd / even nonsquare / local square")
