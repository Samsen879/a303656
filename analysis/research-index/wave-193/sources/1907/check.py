from hashlib import sha256
from math import gcd, isqrt

def square(n):
    return n>=0 and isqrt(n)**2==n

def gauss(C,r):
    assert (r*r+1)%C==0
    a,b,u,v=C,0,r,1
    while u or v:
        D=u*u+v*v
        x=(2*(a*u+b*v)+D)//(2*D)
        y=(2*(b*u-a*v)+D)//(2*D)
        a,b,u,v=u,v,a-x*u+y*v,b-x*v-y*u
    assert a*a+b*b==C
    return tuple(sorted((abs(a),abs(b))))

def residue(C,s,x,y):
    P=s*s-C
    assert gcd(s,C)==1 and (x*x+P*y*y)%C==0
    g=gcd(y,C)
    if g==C:
        return "remove-content"
    d=gcd(C,pow(g,C.bit_length(),C))
    assert gcd(d,C//d)==1
    if not square(d):
        assert 1<g<C
        return "factor",d if d<C else g
    R=C//d
    if R==1:
        return "norm",0,isqrt(C)
    a,b=gauss(R,x*pow(s*y,-1,R)%R)
    k=isqrt(d)
    assert (k*a)**2+(k*b)**2==C
    return "norm",k*a,k*b

def exponent_two(C,P,x,y):
    assert y and gcd(P,C)==1 and x*x+P*y*y==C*C
    g=gcd(x,y)
    assert C%g==0
    d=C//g
    z,w=x//g,y//g
    for e in (1,-1):
        u,r=divmod(d+e*z,2)
        v,t=divmod(d-e*z,2*P)
        if r==t==0 and square(u) and square(v):
            a,b=isqrt(u),isqrt(v)
            assert 2*a*b==abs(w) and a*a+P*b*b==d
            return g,d,a,b
    raise AssertionError("requires the proven odd class number")

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
s=isqrt(C)+452
P=s*s-C
assert rem==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
# P is the previously ECPP-certified 426-bit prime.
assert P%8==7 and P>4*s and gcd(s,C)==1
r=pow(2,(P+1)//4,P)
assert r*r%P==2
r=s*r%P
least=min(r,P-r)
assert least*least>2*C and least//isqrt(2*C)==184
assert (C//(P+1)).bit_length()==407

assert 12**2-137==7
assert exponent_two(137,7,-87,40)==(1,137,5,4)
assert residue(137,12,-87,40)==("norm",4,11)

assert 52**2-2697==7
assert exponent_two(2697,7,-2511,372)==(93,29,1,2)
assert residue(2697,52,-2511,372)==("factor",93)
assert 2697%9==6

assert 16**2-153==103 and 134379**2+103*25272**2==153**5
assert residue(153,16,134379%153,25272%153)==("norm",3,12)

assert 8**2-47==17==1**2+4**2
assert 1137**2+47*52**2==17**5
assert all(not square(17**2-47*y*y) for y in range(1,3))
print("literal primitive obstruction and all controls verified")
