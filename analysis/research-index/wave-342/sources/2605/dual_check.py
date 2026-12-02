from pathlib import Path
pbase = Path(__file__).resolve().with_name("check.py")
exec(compile(pbase.read_bytes(),"<pinned #2598 checker>","exec"))
p, d = 1954987, 31**200
assert p % 4 == 3 and all(p % i for i in range(2,isqrt(p)+1))
assert (jac(10,p),jac(11,p),jac(-11,p)) == (1,-1,1)
o, step = 11*1559, 10*L*D
assert all(1559%i for i in range(2,isqrt(1559)+1))
assert power(eps,step*o,p) == (1,0)
assert all(power(eps,step*(o//i),p) != (1,0) for i in (11,1559))

R = lcm(T,om,op)
Q, P = 1559*R, p*p
assert gcd(R,o) == 11 and Q == lcm(R,o) and gcd(p,Q) == 1
def V(b):
    return 100*b**4 + 36*d*b*b + 5*d*d

a,b = original(T,P)
assert (a,b) == (752320022450,1193897285927)
assert (a*a-250*b*b-d) % P == 0
assert V(b) % P == 777518*p
assert (11*(a*b+w*d)+100*b*b+18*d) % p == 1665874
assert F(a,b) % p == 1677497 and jac(F(a,b),p) == -1

r,s = 1657988,1484189
assert r*s % p == 1
assert (-r-s-767441) % p == 356
assert (2+767441*(r+s)) % p == 49286
assert jac(767441**2-4,p) == -1
h = pow(10,(p+1)//4,p)
assert h*h % p == 10
assert (a+5*b*h)**2 * pow(d,-1,p) % p == r
assert pow(s*pow(r,-1,p)%p,1559,p) != 1

assert power(eps,step*Q,p) == (1,0)
assert (V(original(T+Q,P)[1])-V(b)) % P == 141221*p
j = -777518*pow(141221,-1,p) % p
assert j == 76798 and V(original(T+Q*j,P)[1]) % P == 0
assert jac(F(*original(T+Q*j,p)),p) == -1

assert 9109 == 55**2+78**2 == 100+36*39+5*39**2
u = 17 + Fraction(1,39)*39
assert 11*u*u+(200+36*39)*u-16*39**2 == 90**2
f = F(17,1)
assert isqrt(f)**2 != f
print("PASS offset-independent dual norm, actual prime veto and exact lift")
