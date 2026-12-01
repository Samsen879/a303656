from rank7_theta_trace_corestriction import t, G, J

def ev(cs,x):
    a=0
    for c in reversed(cs): a=a*x+c
    return a

from rank7_theta_trace_corestriction import mul

from math import comb
from sympy import Poly, Symbol

X = Symbol("X")
def P(a,p):
    return Poly.from_list(list(a)[::-1], X, modulus=p)

def factors(f):
    rows = f.factor_list()[1]
    assert all(e==1 for _,e in rows)
    return [g for g,_ in rows]

def chi(a,f):
    p = int(f.get_modulus())
    y,a,n = P([1],p),a.rem(f),(p**f.degree()-1)//2
    while n:
        if n&1:
            y = (y*a).rem(f)
        a = (a*a).rem(f)
        n //= 2
    z = int(y.as_expr())
    assert z in (-1,0,1)
    return z

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
assert [sorted(f.degree() for f in factors(P(G,p)))
        for p in (2,5)] == [[8,19],[10,17]]
assert P(J,73).is_irreducible

from collections import Counter
from itertools import product
from math import comb, prod

JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]

def census(p):
    Tp,Gp,Jp = P([-t,1],p),P(G,p),P(JX,p)
    H = -Tp*Gp*Jp
    gs,js = factors(Gp),[f for f,e in Jp.factor_list()[1]]
    assert Gp.gcd(Gp.diff()).degree()==0
    if p==11:
        assert H.gcd(H.diff()).degree()==0
    else:
        g1,g2,g3,g20 = sorted([f for f in gs if f!=Tp],
                                key=lambda f:f.degree())
        q = P([2,2,1],7)

    def cf(f):
        return [int(a)%p for a in f.all_coeffs()[::-1]]

    def trim(a):
        a = [x%p for x in a]
        while a and a[-1]==0:
            a.pop()
        return a

    def rem(a,f):
        a = trim(a)
        while len(a)>=len(f):       # f is monic
            j,b = len(a)-len(f),a[-1]
            for i,x in enumerate(f):
                a[j+i] -= b*x
            a = trim(a)
        return a

    def power(a,k,f):
        y = [1]
        a = rem(a,f)
        while k:
            if k&1:
                y = rem(mul(y,a),f)
            a = rem(mul(a,a),f)
            k //= 2
        return y

    def bit(B,f):
        U,m = B,0
        while U.rem(f).is_zero:
            U = U.exquo(f)
            m += 1
        return chi(U,f)*(chi(-H.exquo(f),f)**m if m else 1)

    G0 = cf(Gp)
    fields = []
    for g in gs:
        f = cf(g)
        qsize = p**g.degree()
        odd,k = qsize-1,0
        while odd%2==0:
            odd //= 2
            k += 1
        ns = ([0,1] if g.degree()%2==0 else
              [3 if p==7 else 2])
        assert power(ns,(qsize-1)//2,f)==[p-1]
        b = cf(Gp.exquo(g))
        idem = rem(mul(b,power(b,qsize-2,f)),G0)
        fields.append((f,odd,k,ns,idem))

    def root(a,f,odd,k,ns):
        if not a:
            return []
        x = power(a,(odd+1)//2,f)
        y = power(a,odd,f)
        z = power(ns,odd,f)
        while y!=[1]:
            j,v = 0,y
            while v!=[1] and j<k:
                v = rem(mul(v,v),f)
                j += 1
            assert j<k
            w = power(z,2**(k-j-1),f)
            z = rem(mul(w,w),f)
            x = rem(mul(x,w),f)
            y = rem(mul(y,z),f)
            k = j
        assert rem(mul(x,x),f)==a
        return x

    best,checks = {},0
    for a in product(range(p),repeat=(4 if p==7 else 3)):
        U = P([*a,1],p)
        if any(e%2 and chi(H,f)==-1 for f,e in U.factor_list()[1]):
            continue
        if p==7:
            B = Tp*U
            if U.rem(Tp).is_zero or any(bit(B,f)!=1 for f in (q,g2,g20)):
                continue
            if bit(B,g1)!=bit(B,g3):
                continue
            eps = -bit(B,g1)
        else:
            B = U
            eps = bit(B,Tp)
            if any(bit(B,f)!=-eps for f in gs) or any(bit(B,f)!=1 for f in js):
                continue

        rho = 1 if eps==1 else (3 if p==7 else 2)
        choices = []
        for f,odd,k,ns,idem in fields:
            r = root(rem([-rho*v for v in cf(B)],f),f,odd,k,ns)
            w = rem(mul(r,idem),G0) if r else []
            choices.append([w,[-v for v in w]] if w else [[]])

        best[a] = min(
            len(trim([sum(w[i] if i<len(w) else 0 for w in row)
                      for i in range(27)]))-1
            for row in product(*choices)
        )
        checks += prod(map(len,choices))

    return best,checks

d7,n7 = census(7)
d11,n11 = census(11)
assert Counter(d7.values())=={23:1,24:8,25:36,26:25} and n7==1016
assert Counter(d11.values())=={25:4,26:3} and n11==176
assert [a for a,d in d7.items() if d==23]==[(3,3,0,2)]
assert d11[(9,9,8)]==25

w7 = [0,6,2,4,4,2,2,3,5,5,6,5,5,0,1,6,5,1,0,0,3,6,4,2]
w11 = [6,0,8,6,9,10,10,1,5,1,6,1,5,9,3,9,3,4,6,2,0,5,9,8,6,9]
assert (P(w7,7)**2+P([-2,1],7)*P([3,3,0,2,1],7)).rem(P(G,7)).is_zero
assert (P(w11,11)**2+P([9,9,8,1],11)).rem(P(G,11)).is_zero
