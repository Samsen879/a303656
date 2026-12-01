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

center = [1,6,10,5,4,8,0,3,8,14,14,11,0,12,0,9,13]
q = list(map(Fraction,center))
q[1] = Fraction(739838,20726225533)
q[3] = Fraction(5,7**8)
q[-1] = Fraction(1725)
assert all((a.numerator-a.denominator*b)%16==0 for a,b in zip(q,center))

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

assert [vu(a,7)[0] for a in J]==[16,8,8,5,0,0,0]
assert (vu(J[1],7),vu(J[4],7),vu(F0,7),vu(g[0],7))==(
    (8,2),(0,5),(18,1),(2,2))
assert first(7,8,5,q)==(0,1)
assert vu(q[3],7)==(-8,5)
for i,a in enumerate(q):
    if i and i!=3:
        assert 3*vu(a,7)[0]+8*i>0 and vu(a,7)[0]+2*i>-2
assert -2*pow(5,-1,7)%7==1 and chi(1+5,7)==-1
z = -pow(5,-1,7)%7
assert z==4 and chi(-2*(2+5*z),7)==-1
assert all(chi(-4**3*pow((-u)**3,-1,7),7)==-1 for u in (3,5,6))

p = 863
assert all(p%d for d in range(2,isqrt(p)+1))
assert vu(J[-1],p)==(2,444) and vu(J[-2],p)==(0,589)
r = -444*pow(589,-1,p)%p
assert r==178 and vu(F0,p)[0]==0
assert chi(-F0*r,p)==chi(q[-1].numerator,p)==-1

def jac(a,n):
    a %= n
    s = 1
    while a:
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5):
                s = -s
        if a%4 == n%4 == 3:
            s = -s
        a,n = n%a,a
    return s if n==1 else 0

C,r = divmod(g[0],441*39929)
assert not r and C.bit_length()==832
assert gcd(C,441*39929)==gcd(C,J[0]*g[1])==1
B = lcm(*(a.denominator for a in q))
assert gcd(C,B)==1
assert jac(J[0]*g[1],C//gcd(C,B))==-1
print("Named branch gates passed; cubic support and literal-C denominator gates failed.")
