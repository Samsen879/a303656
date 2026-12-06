from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X, J, Z = 2**23, 432*49, 2**17
p,q,r,e = 67,79,199,179
m, s,t = p*q*r,3**15+5**3,3**3+5**7
h, n = (t-s)//4,s-4*m
B = n%J

def prime(a):
    return a>1 and all(a%d for d in range(2,isqrt(a)+1))

assert len({p,q,r,e})==4 and all(prime(a) for a in (p,q,r,e))
assert all(a%12==7 and (4*a)**3>=X and a**3<=X for a in (p,q,r))
assert e%4==3 and gcd(m*e,J*h)==1
assert X<8*m and 6*m<=X and max(s,t)<=2*X
assert X<n<=2*X and n%216==4 and (s-t)%16==0
assert all((n-a)%7 or (n-a)%49==0 for a in (s,t))

def cell(L,U):
    return range(B+J*((L-B)//J+1),U+1,J)

full, pos = cell(X,2*X),cell(max(X,s,t),2*X)
assert all((v-a)%4==0 and ((v-a)//4)%12==5
           for v in full for a in (s,t))

def roots(rows,c):
    return [[v for v in rows if (v-a)%m==0 and
             (c==1 or (v-(a if side==0 else b))%c==0)]
            for a,b in ((s,t),(t,s)) for side in range(1 if c==1 else 2)]

a0,a1 = roots(full,1),roots(full,e)
assert a0==[[n],[]] and a1==[[],[n],[],[]]
assert not any(roots(pos,1)+roots(pos,e))
assert (n-s)//(4*m)==-1 and (m+h)%e==0

good = [a for a in range(11,Z//p+1,4) if prime(a) and h%a]
def coeff(c,z):
    ps = (p,q,r) if c==1 else (p,q,r,e)
    ds = [prod(a for a,i in zip(ps,mask) if i)
          for mask in product((0,1),repeat=len(ps))]
    ds = [d for d in ds if gcd(d,m)>1]
    def lam(d):
        if d>z:
            return F(0)
        vals = {1:F(1)}
        for a in good:
            if d%a:
                for b,w in tuple(vals.items()):
                    if b*a<=z//d:
                        vals[b*a] = w*F(2,a-2)
        return prod(F(-a,a-2) for a in ps if d%a==0)*sum(vals.values())
    w = {d:lam(d) for d in ds}
    ans = sum(w[a]*w[b] for a in ds for b in ds if lcm(a,b)==m*c)
    if c!=1:
        base = [d for d in ds if d%c]
        assert ans==sum(w[a*da]*w[b*db] for a in base for b in base
                        if lcm(a,b)==m for da,db in ((c,1),(1,c),(c,c)))
    return ans  # 公共正分母 V_h(z)^2 省略

def sign(x):
    return (x>0)-(x<0)

assert coeff(1,p*q)<0 and coeff(e,p*q)==0
print(n,B,len(full),len(pos))
print([len(v) for v in a0],[len(v) for v in a1])
for z in (p*q-1,p*q,Z):
    a,b = coeff(1,z),coeff(e,z)
    print(z,sign(a),sign(b),b==-a)
print(1-F(1,e-1),1-F(2,e))

