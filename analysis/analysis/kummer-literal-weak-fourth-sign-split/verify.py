from math import gcd, isqrt

def jacobi(a,n):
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

def gate(n,b,c):
    assert n%4==1 and gcd(2*b*c*(b*b-c*c),n)==1
    assert jacobi(b*c,n)==-1

def split(n,b,c,w):
    gate(n,b,c)
    assert (pow(w,4,n)-(b*c)**2)%n==0
    d = gcd(w*w-b*c,n)
    e = n//d
    assert 1<d<n and gcd(d,e)==1 and d%4==e%4==3
    return d,e

def double(P,b,c,n):
    x,y = P
    A,B = b*b+c*c,b*b*c*c
    assert (y*y-x*(x+b*b)*(x+c*c))%n==0
    inv = pow(2*y,-1,n)
    s = (3*x*x+2*A*x+B)*inv%n
    z = (s*s-A-2*x)%n
    w = (x*x-B)*inv%n
    assert z==w*w%n
    return (z,(s*(x-z)-y)%n),w

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c = 2370
N = C-c*c
assert r==0 and C.bit_length()==832
u,a = N,pow(2,(N-1)//4,N)
assert (a*a+1)%N==0
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b==N and gcd(a,b)==1
gate(C,b,c)

R,w = double((2442,1465),1,54,2921)
assert R==(1089,1837) and double(R,1,54,2921)[0]==(0,0)
assert w==2126 and split(2921,1,54,w)==(23,127)

assert 28913==3**2+2**2+170**2==29*997==32**2+167**2
gate(28913,2,170)
assert pow(340,14,29)==28
assert all((z**4-340**2)%29 for z in range(29))
print("literal gate and both exact controls passed")
