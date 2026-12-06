from fractions import Fraction as Q
from math import isqrt
import sys

class Rational:
    def add(self,a,b): return a+b
    def neg(self,a): return -a
    def mul(self,a,b): return a*b
    def inv(self,a): return 1/a
    def zero(self): return Q(0)
    def con(self,a): return Q(a)
    def sqrt(self,a):
        if a<0: return None
        n,d=isqrt(a.numerator),isqrt(a.denominator)
        return Q(n,d) if n*n==a.numerator and d*d==a.denominator else None

class Quadratic:
    def __init__(self,k,d): self.k=k;self.d=d
    def add(self,a,b): return tuple(map(self.k.add,a,b))
    def neg(self,a): return tuple(map(self.k.neg,a))
    def zero(self): return self.k.zero(),self.k.zero()
    def con(self,a): return self.k.con(a),self.k.zero()
    def gen(self): return self.k.zero(),self.k.con(1)
    def lift(self,a): return a,self.k.zero()
    def mul(self,a,b):
        x,y=a;u,v=b;k=self.k
        return (k.add(k.mul(x,u),k.mul(self.d,k.mul(y,v))),
                k.add(k.mul(x,v),k.mul(y,u)))
    def norm(self,a):
        u,v=a;k=self.k
        return k.add(k.mul(u,u),k.neg(k.mul(self.d,k.mul(v,v))))
    def inv(self,a): return self.mul((a[0],self.k.neg(a[1])),self.lift(self.k.inv(self.norm(a))))
    def sqrt(self,a):
        k=self.k;u,v=a
        if v==k.zero():
            t=k.sqrt(u)
            if t is not None: return t,k.zero()
            t=k.sqrt(k.mul(u,k.inv(self.d)))
            return None if t is None else (k.zero(),t)
        t=k.sqrt(self.norm(a))
        if t is None: return None
        for sign in (t,k.neg(t)):
            w=k.sqrt(k.mul(k.add(u,sign),k.con(Q(1,2))))
            if w is not None and w!=k.zero():
                b=(w,k.mul(v,k.inv(k.mul(k.con(2),w))))
                assert self.mul(b,b)==a
                return b
        return None

def gates(a,A,B,C):
    q=Rational()
    hfield=Quadratic(q,Q(1)-Q(750,a))
    zfield=Quadratic(hfield,hfield.con(Q(-3,a)))
    Y2=zfield.lift((Q(1,2),Q(1,2)))
    assert hfield.norm((Q(1,2),Q(1,2)))==Q(750,4*a)
    assert hfield.sqrt(hfield.con(Q(-3,a))) is None
    assert zfield.sqrt(Y2) is None
    L=Quadratic(zfield,Y2);assert L.sqrt(L.con(-1)) is None
    h=L.lift(zfield.lift(hfield.gen())); z=L.lift(zfield.gen()); y=L.gen()
    m=L.mul;c=L.con;add=L.add
    s=m(z,L.inv(m(c(2),m(y,add(y,c(1))))))
    s2=m(s,s);D=add(c(1),m(c(-250),s2));N=m(c(4),m(s,add(c(1),m(c(250),s2))))
    assert m(z,m(D,D))==N
    assert add(m(c(a),m(N,N)),m(c(3),m(m(D,D),m(D,D))))==L.zero()
    si=(s[0],zfield.neg(s[1]))
    assert m(s,si)==c(Q(1,250))
    W=add(s,si)
    assert W==m(c(2),m(z,L.inv(add(h,c(-1)))))
    delta=lambda s:add(add(m(c(A),m(s,s)),m(c(B),s)),c(C))
    norm=L.lift(L.norm(delta(s)))
    Aq=Q(A,250)
    rhs=add(c((Aq-C)**2+Q(B*B,250)),add(m(c(B*(Aq+C)),W),m(c(A*C),m(W,W))))
    assert norm==rhs
    ans=L.sqrt(L.neg(delta(s)))
    if ans is not None: assert m(ans,ans)==L.neg(delta(s))
    return ans is not None

for a in (10,50):
    assert gates(a,0,0,-1)
    assert not gates(a,0,0,1)
for z in map(Q,range(-6,7)):
    e=1+Q(100,3)*z*z
    assert (10*z*z+3)*(50*z*z+3)==Q(9,20)*(e+9)*(e+1)
print('Two octic towers, involution/norm arithmetic and lower-level norm identity PASS')
if len(sys.argv)==4:
    abc=[Q(x) for x in sys.argv[1:]]
    print({a:gates(a,*abc) for a in (10,50)})
