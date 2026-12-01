from fractions import Fraction
from math import gcd, lcm

def jac(a,n):
    assert n > 0 and n % 2
    a %= n
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5):
                s = -s
        if a % 4 == n % 4 == 3:
            s = -s
        a,n = n % a,a
    return s if n == 1 else 0

def saturated(n,x):
    z = gcd(n,x)
    while True:
        w = gcd(n,z*z)
        if w == z:
            return z
        z = w

def layers(n,b):
    out = []
    for x in b:
        keep = saturated(n,x)
        out.append(n//keep)
        n = keep
    assert n == 1
    return out

t = 5**10
g0 = t**27-t**20+3**540-3**113+7986363
g1 = 27*t**26-20*t**19
j0 = 501228532251972**2 + 1005558538971546**2
assert j0 == (2*21**8)**2 * 25*13*17*39929
C,r = divmod(g0,441*39929)
A = j0*g1
assert r == 0 and C.bit_length() == 832 and C % 16 == 1
assert gcd(C,A) == 1 and jac(A,C) == -1

center = [1,6,10,5,4,8,0,3,8,14,14,11,0,12,0,9,13]
q = list(map(Fraction,center))
q[1] = Fraction(739838,20726225533)
q[2] = Fraction(10,C)
q[4] = Fraction(68,7**12)
q[16] = Fraction(1725)
assert all((x.numerator-x.denominator*y)%16==0
           for x,y in zip(q,center))
assert gcd(C,10*20726225533*7)==1

B = lcm(*(x.denominator for x in q))
b = [int(B*x) for x in q]
assert gcd(*b)==1 and C//gcd(C,B)==1
assert jac(A,C//gcd(C,B))==1
blocks = layers(C,b)
assert blocks[2]==C and sum(x!=1 for x in blocks)==1
assert jac(A,blocks[2])==-1

assert layers(3**5*5**4*13,[3*5,5,1])==[13,3**5,5**4]
print("literal C: scalar gate passed; directed even layer m=2 failed")

# Check the same simple branch gates independently for the new candidate.
from math import comb, gcd, isqrt, lcm
from fractions import Fraction

t = 5**10
g = [comb(27,i)*t**(27-i) -
     (comb(20,i)*t**(20-i) if i<=20 else 0) for i in range(28)]
g[0] += 3**540-3**113+7986363
J = [1262378016842056331057095518900,11537212789122740103355209,
     96681450538372321944,73537484158587515568781932781316410294422,
     1112708390335816053880288912559075518,3232120046333129426631037033169,
     5381284837157576560703925766973939987866125002085904]
F0 = g[0]*J[0]
assert J[0] == (2*21**8)**2*25*13*17*39929

def vu(a,p):
    if not a:
        return 10000,0
    a = Fraction(a)
    x,y,v = a.numerator,a.denominator,0
    while x%p == 0:
        x //= p
        v += 1
    while y%p == 0:
        y //= p
        v -= 1
    return v,x*pow(y,-1,p)%p

def chi(a,p):
    assert a%p
    return 1 if pow(a,(p-1)//2,p)==1 else -1

def first(p,e,r,a):
    z = [vu(c,p) for c in a]
    v = min(w+i*e for i,(w,u) in enumerate(z))
    u = sum(u*pow(r,i,p) for i,(w,u) in enumerate(z) if w+i*e==v)%p
    assert u
    return v,u


for p,i,e,r,vk,ck in [
    (3,0,2,2,20,1),(7,0,2,1,20,-1),(5,1,2,1,4,1),
    (13,1,1,11,2,-1),(17,1,1,15,2,1),
    (39929,0,1,889,3,-1),(39929,1,1,4386,3,-1),
]:
    assert all(p%d for d in range(2,isqrt(p)+1))
    f = (g,J)[i]
    h,s = vu(f[0],p)
    hd,z = vu(f[1],p)
    vf,uf = vu(F0,p)
    assert (h,hd)==(e,0) and -s*pow(z,-1,p)%p==r
    assert (vf+e,chi(-uf*r,p))==(vk,ck)
    v,a = first(p,e,r,q)
    assert (v+vk)%2==0 and chi(a,p)==ck

assert (vu(J[1],7),vu(J[4],7),vu(F0,7))==((8,2),(0,5),(18,1))
assert -2*pow(5,-1,7)%7==1 and vu(q[4],7)==(-12,5)
assert all(3*vu(a,7)[0]+8*i > -4 for i,a in enumerate(q) if i!=4)
# rho^3/7^8=1 in the cubic disk; q(rho) has extension valuation -4,
# and the cubed Kummer multiplier has nonsquare unit -1 after a square power.
assert chi(-1*5,7)==1
p=863
assert vu(J[-1],p)==(2,444) and vu(J[-2],p)==(0,589)
r=-444*pow(589,-1,p)%p
assert r==178 and vu(F0,p)[0]==0
assert chi(-F0*r,p)==chi(q[-1].numerator,p)==-1
print("named simple, cubic, and far branch checks replayed")
