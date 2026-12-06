from math import gcd, isqrt, lcm

C, rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832
T = 39929*C
root = isqrt(T)
O = [(1,0)]
for p,r in zip(
    (3,37,41,1627,67362697,114399845016951322909879911366867541743002035181),
    (1,22,14,554,57403127,62116241460059386400502626236697586857177715760),
):
    assert (r*r-T)%p == 0
    O += [(a*p,b+a*((c-b)*pow(a,-1,p)%p))
          for a,b in O for c in (r,-r)]

def anchor(j,i):
    D,R = O[j]
    a,b,x0,x1,y0,y1 = -R,D,0,1,1,0
    for _ in range(i+1):
        q = (root+a)//b
        x0,x1,y0,y1 = x1,q*x1+x0,y1,q*y1+y0
        a = q*b-a
        b,e = divmod(T-a*a,b)
        assert not e and b > 0
    x,y = D*x1+R*y1,y1
    g = gcd(x,y)
    x,y = x//g,y//g
    m = x*x-T*y*y
    return m,-x*pow(y,-1,abs(m))%abs(m)

(m,r0),(neg_n,r1) = anchor(644,20267),anchor(695,564)
n = -neg_n
assert m > 0 and n > 0 and m%2 == n%3 == 0
M,G,g = m*n,gcd(m,n),gcd(3*m,2*n)
w = g//gcd(g,6*(r0+r1))
assert w == 41428058655
d,D = m//2+n//3,4*T*w*w
A,ra = divmod(d,G)
B,rb = divmod(d*d-D,10665*w*w)
assert ra == rb == 0 and d%w == 0
assert (A.bit_length(),B.bit_length()) == (402,1135)
assert gcd(A,B) == gcd(A*B,2*3*5*7*T*w*M) == 1
h = lcm(m//gcd(m,2),n//gcd(n,3))
assert gcd(2*h,A*B) == 1
assert (d//w)**2-4*T == 10665*B
rho = (d//w)*pow(2,-1,B)%B
assert (rho*rho-T)%B == 0 and gcd(2*rho,B) == 1
assert 3*m+2*n == 6*G*A and (M+6*(m//2)**2)%A == 0

# Match A and B to the old finite-root resultant support.
c0,c1 = 2*w*r0,3*w*r1
delta = 3*c0+2*c1
assert delta%g == 0
v0 = m*((delta//g)*pow(3*m//g,-1,2*n//g)%(2*n//g))
v1,e = divmod(delta-3*v0,2)
assert e == v1%n == 0

def normalized(base,step,width,den):
    coeff = (step*step,2*base*step,base*base-T*width*width)
    assert all(x%den == 0 for x in coeff)
    f = tuple(x//den for x in coeff)
    assert gcd(*f) == 1
    return f

a0,b0,c0 = normalized(v0-c0-m,2*h,2*w,12*w*m)
a1,b1,c1 = normalized(v1-c1-n,-3*h,3*w,3*w*n)
lead,slope = gcd(a0,a1),b0*c1-b1*c0
res = abs((a0*c1-a1*c0)**2-(a0*b1-a1*b0)*slope)

def strip(n,k):
    return n//gcd(n,pow(k,n.bit_length(),n))

K = strip(res,lead)*strip(gcd(lead,slope),gcd(b0,b1))
assert K == 3*5*79*A*A*B and gcd(K,C) == 1

def jacobi(a,n):
    assert n > 0 and n%2
    a,j = a%n,1
    while a:
        while not a%2:
            a //= 2
            if n%8 in (3,5):
                j = -j
        a,n = n,a
        if a%4 == n%4 == 3:
            j = -j
        a %= n
    return j if n == 1 else 0

assert (jacobi(T,A),jacobi(-6,A)) == (-1,-1)
assert A%24 == 23 and T%3 == 1
r = pow(-6*T,(A+1)//4,A)
assert gcd(r*r+6*T,A) == 1

def word(x,p):
    assert x
    j = 0
    while not x%p:
        j += 1
        x //= p
    return j,jacobi(x,p)

# Controls for a fixed local class, using f+ times M in place of f+/M.
for p,d,D,M,s,U in (
    (13,13,3,7,13,9),       # A odd depth, selected
    (13,169,3,7,1,230),     # A even depth, omitted
    (11,121,3,5,11,6),      # A even depth, selected
    (11,2,125,6,11,22),     # B even depth, selected
    (11,2,125,5,1,5),       # B even depth, omitted
):
    for f in ((U-d)**2-D,M*((U+d)**2-D)):
        v,c = word(s*f,p)
        assert v%2 == 0 and c == 1

# Genuine whole-p-adic veto when both characters are negative.
assert jacobi(2,13) == jacobi(-6,13) == -1
for U in range(13):
    assert jacobi(((U-13)**2-2)*7*((U+13)**2-2),13) == -1

print("PASS: actual support identities, B orientation, and local controls")
