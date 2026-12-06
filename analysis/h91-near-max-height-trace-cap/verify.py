R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def mul(a, b, q):
    x, y = a
    z, w = b
    return (x*z + 250*y*w) % q, (x*w + y*z) % q

def power(n, q):
    a, b = (1, 0), (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, b, q)
        b = mul(b, b, q)
        n //= 2
    return a

period = 41*103*17923
for j, p, c in [(1,83,57), (2,17923,14280), (3,11,1), (4,19,1)]:
    q = p*p
    assert power(4*M*period, q) == (1, 0)
    z = power(2*(R + 18*M), q)[1]
    assert ((10*j-4)*z*z + j*j+j-1) % q == p*c

rows = [(25,8,21,0), (23,0,12,3), (31,0,27,5)]
for q, z, c, x in rows:
    assert power(2*M, q) == (1, 0)
    assert power(2*R, q)[1] == z
    assert (92*z*z+58) % q == c
    assert (x*x+39**2-c) % q == 0

survivors = [
    d for d in range(1, 40, 2)
    if all(any((x*x+d*d-c) % q == 0 for x in range(q))
           for q, _, c, _ in rows)
]
assert survivors == [39]
q = 4259**2
assert power(M, q) == (1, 0)
z = power(2*R, q)[1]
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017
print("First four joint vetoes checked. First local d:", survivors[0])
