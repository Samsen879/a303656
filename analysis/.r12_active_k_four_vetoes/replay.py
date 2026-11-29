from fractions import Fraction
from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = 39480499, 2496966
assert beta[0]**2 - 250*beta[1]**2 == 1 and 0 < R < M

def mul(U, V, q):
    y,w = U
    Y,W = V
    return (y*Y+250*w*W)%q, (y*W+w*Y)%q

def power(n, q, b=beta):
    g = (1,0)
    while n:
        if n&1:
            g = mul(g,b,q)
        b = mul(b,b,q)
        n //= 2
    return g

def state(k,q):
    return power(R+M*k,q)

def matrix_state(k,q):
    def mt(a,b):
        return tuple(tuple(sum(a[i][j]*b[j][l] for j in range(2))%q
                           for l in range(2)) for i in range(2))
    a,b = ((1,0),(0,1)),((beta[0],250*beta[1]),(beta[1],beta[0]))
    for bit in bin(R+M*k)[2:]:
        a=mt(a,a)
        if bit=="1":
            a=mt(a,b)
    return a[0][0],a[1][0]

K=176461474920910931941810569527860928370828363064621083539311483076163467530
for o,p,c,y,w in (
    (20,14411,8124,66439635,169306465),
    (10,29983,10062,648611376,708823861),
    (25,146767,132483,9062375010,12892401900),
    (4,2838247,2241738,7331771841465,1294399567811),
    (4,4734259,277582,4388036900260,20659499913778)):
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    q=p*p
    assert 0<c<p and state(K,q)==matrix_state(K,q)==(y,w)
    z=2*y*w%q
    assert (500*z**4+180*z*z+o)%q==c*p
    print(o,p,c)
q=4259**2
y,w=state(K,q)
assert (y,w)==matrix_state(K,q)
z=2*y*w%q
assert (2*(500*z**4+180*z*z)+73)%q==4259*4017
print('PASS original e=73 control')
