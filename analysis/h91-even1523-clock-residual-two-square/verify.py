from math import gcd

p,q,l,h = 199,6367,1523,761
S = 157081129293072600000
J = 13*S
j0,n0 = 136817663614266234600099,10995679050515117110960
j,n1 = j0+p*J*3976,n0+p*S*150*3976
D,M,k0 = p*p*q*q*S,h*l*l,426+h*442
n2,N = n1+D*k0,D*M
G,B = (7969,2520),(39480499,12484830)

def mul(a,b,m):
    x,y = a
    u,v = b
    return (x*u+10*y*v)%m, (x*v+y*u)%m

def pw(a,k,m):
    w = (1,0)
    while k:
        if k&1: w = mul(w,a,m)
        a,k = mul(a,a,m),k//2
    return w

def Q(m):
    A = tuple(x*pow(31,-1,m)%m for x in G)
    y = mul(pw(A,j,m),pw(B,n2,m),m)[1]
    z = (y*pow(5,-1,m))**2%m
    return (100*z*z+36*z+5)%m

assert G[0]**2-10*G[1]**2==31**2 and B[0]**2-10*B[1]**2==1
assert 2*G[0]%31==4
assert k0==336788 and M==1765161569
for m,v in ((p**3,190*p*p),(q**3,4648*q*q),(l**3,1487*l*l),(8,5),(11,9)):
    assert pw(B,N,m)==(1,0) and Q(m)==v
assert pow(-11,(h-1)//2,h)==h-1
assert gcd(356,49286)==2 and gcd(49286,356**2-1)==1
assert 49286-2==4*3**2*37**2 and 356==4*89
print('Three even local valuations, the 761 unit, and the quartic divisor exclusions verified.')
