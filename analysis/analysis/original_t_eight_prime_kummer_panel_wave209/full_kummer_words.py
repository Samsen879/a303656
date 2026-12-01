import rank7_theta_binomial_joint as _base
t,G,J,JX,mul,ev = _base.c.t,_base.c.G,_base.c.J,_base.JX,_base.c.mul,_base.ev

from math import comb, gcd, prod
from sympy import Poly, Symbol, isprime

X = Symbol("X")
g = [sum(comb(j,i)*G[j]*t**(j-i) for j in range(i,28))
     for i in range(28)]
F = mul(g,J)
H = mul([t,-1],mul(G,JX))

def poly(f,p):
    return Poly.from_list(f[::-1],X,modulus=p)

def coeff(f):
    return list(map(int,f.all_coeffs()[::-1]))

def power(a,n,q):
    y = Poly(1,X,modulus=q.get_modulus())
    a = a.rem(q)
    while n:
        if n&1:
            y = (y*a).rem(q)
        a = (a*a).rem(q)
        n //= 2
    return y

def char(a,q,p):
    y = power(a,(p**q.degree()-1)//2,q)
    assert y.is_zero or y.as_expr() in (1,-1)
    return 0 if y.is_zero else int(y.as_expr())

expected = {
    29:(14,[]), 37:(5,[]), 41:(8,[]), 53:(7,[]),
    61:(16,[]), 73:(13,[1]), 89:(22,[]), 97:(13,[48]),
}
for p,(count,keep) in expected.items():
    assert isprime(p) and p%4==1 and t*J[-1]%p
    a = -F[0]%p
    assert a
    h = poly([-F[33-i]*pow(a,32-i,p)%p for i in range(34)],p)
    assert h.degree()==33 and h.LC()==1
    assert h.gcd(h.diff()).degree()==0
    blocks = [q for q,e in h.factor_list()[1] if e==1]
    assert sum(q.degree() for q in blocks)==33
    target = [char(poly([0,1],p),q,p) for q in blocks]
    assert all(target) and -1 in target
    branch = [[char(h.exquo(q) if q==s else q,s,p)
               for s in blocks] for q in blocks]
    passed, matched = [], []
    for k in range(p):
        if k==0:
            if pow(ev(H,0)%p,(p-1)//2,p)==p-1:
                continue
            u = poly([-a*pow(-t,-1,p),1],p)
        else:
            support = poly([-k]+[0]*6+[1],p)
            fs = support.factor_list()[1]
            assert all(e==1 for _,e in fs)
            if any(char(poly(H,p),q,p)==-1 for q,_ in fs):
                continue
            u = poly([comb(7,i)*t**i*a**(7-i)-(k if i==7 else 0)
                      for i in range(8)],p).monic()
        passed.append(k)
        seen = []
        for j,q in enumerate(blocks):
            if u.rem(q).is_zero:
                u = u.exquo(q)
                assert not u.rem(q).is_zero
                seen.append(j)
        word = [char(u,q,p)*prod(branch[j][i] for j in seen)
                for i,q in enumerate(blocks)]
        if word==target:
            assert k and support.gcd(poly(H,p)).degree()==0
            matched.append(k)
    assert (len(passed),matched)==(count,keep)

a,b = 34241009439906,12658413841
assert b==prod((29,37,41,53,61,89)) and gcd(a,b)==1
assert a%4==2 and b%2
assert (a-b)%73==0 and (a-48*b)%97==0
assert (a-pow(2,7,11)*b)%11==0
assert ev(H,2)%11==6 and pow(6,5,11)==10
print("Exact words verified; integral k excluded; CRT control fails at 11.")