from math import gcd, isqrt, lcm
from fractions import Fraction as F

p,q,L = 199,6367,42333984
B = (39480499,12484830)

def A(m):
    return tuple(t*pow(31,-1,m)%m for t in (7969,2520))

def mul(a,b,m):
    x,y = a; u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def pw(a,k,m):
    out = (1,0)
    while k:
        if k&1: out = mul(out,a,m)
        a,k = mul(a,a,m),k//2
    return out

def Z(y,m):
    return (y*pow(5,-1,m))**2%m

def Q(xy,m):
    z = Z(xy[1],m)
    return (100*z*z+36*z+5)%m

def at(j,n,m):
    return Q(mul(pw(A(m),j,m),pw(B,n,m),m),m)

rows = [(11,12,11,(3,9)), (23,24,1,(6,18)), (47,48,38,(7,17,31,41)),
        (p,99,45,(16,41,58,83)), (q,6368,549,(671,2513,3855,5697))]
assert 7969**2-10*2520**2==31**2 and B[0]**2-10*B[1]**2==1
for ell,t,e,roots in rows:
    assert ell%4==3 and all(ell%i for i in range(2,isqrt(ell)+1))
    if ell!=11: assert pow(11,(ell-1)//2,ell)==ell-1
    assert pw(B,t,ell)==(1,0) and A(ell)==pw(B,e,ell)
    assert all(pw(B,t//i,ell)!=(1,0) for i in (2,3,11,199) if t%i==0)
    if ell!=q:
        assert tuple(i for i in range(t) if not Q(pw(B,i,ell),ell))==roots
    else:
        assert all((100*z*z+36*z+5)%q==0 for z in (6353,523))
        assert pow(25*523,(q-1)//2,q)==q-1
        assert len({i%32 for i in roots})==4
    for i in roots:
        x,y = pw(B,i,ell)
        assert Q((x,y),ell)==0
        if ell in (11,23): assert x==0
        else: assert (200*Z(y,ell)+36)*2*x*y%ell

assert pw(B,48,47**2)==(1,11*47)
assert pw(B,99,p*p)==(1,16*p) and pw(A(p*p),99,p*p)==(1,45*p)
assert pw(B,6368,q*q)==(1,1307*q) and pw(A(q*q),6368,q*q)==(1,2296*q)
assert L%lcm(48,99,32)==0 and gcd(L,47*p*q)==1
assert (45*(L//99)%p,16*(L//99)%p,(17-37*549)%p)==(17,37,2)
assert pw(B,L*p,q*q)==(1,5203*q)
assert [at(j,n,p*p)//p for j,n in ((3,178),(3+L,178),(3,178+L))]==[150,32,139]
assert (5697-549*3-178)//32*pow(L//32,-1,p)%p==45
for r,s,a,b in ((62,36,167*p*p,2570*q),(0,86,70*p*p,34252571)):
    assert at(3+L*r,178+L*s,p**3)==a
    assert at(3+L*r,178+L*s,q*q)==b

survive = extra = F(0)
for j in range(96):
    for n in range(96):
        if (j-n)%6==3 or (j+n)%12==6: continue
        s = F(1,48) if (38*j+n)%48 in rows[2][3] else F(1)
        if n%3: s *= 1-F(2,33)*F(199,200)
        survive += s
        if (549*j+n)%32 in {31,17,15,1}: extra += s

D4 = 1-survive/96**2
D5 = D4 + extra/96**2*F(q,p*(q+1))
assert extra/96**2==F(1601087,22809600)
assert (D4,D5)==(F(8030773,22809600),F(185219030023,525546455040))

# Independent complete orbit check and explicit exact output.
assert tuple(i for i in range(6368) if not Q(pw(B,i,q),q)) == rows[-1][3]
print('Four-prime exact veto density:', D4)
print('Five-prime exact veto density:', D5)
print('Independent gain:', D5-D4)
print('Complete 6367 root orbit verified')
