from math import gcd, isqrt

def mul(x,y):
    a,b=x; c,d=y
    return a*c-b*d,a*d+b*c
def norm(x):
    return x[0]**2+x[1]**2
def sub(x,y):
    return x[0]-y[0], x[1]-y[1]
def div(x,y):
    a,b=mul(x,(y[0],-y[1]))
    n=norm(y)
    assert a%n==b%n==0
    return a//n,b//n

T,b,c=3**34884,3**46189,3**11305
A,B=(b*b-c*c)//2,(b*b+c*c)//2
a,j,C=(52,-13),(16,4),(13,-4)
L1=div((13*(T+1),4*(T-1)),(104,-26))
L2=div((13*(T-1),4*(T+1)),(32,8))
K1=(10522,-53347)
K2=mul((8,-17),mul((2,33),(34,-49)))
Q1,Q2=div(L1,K1),div(L2,K2)
assert sub(mul(mul(a,K1),Q1),mul(mul(j,K2),Q2))==C
N1,N2=norm(L1),norm(L2)
N,P=N1*N2,norm(K1)*norm(K2)
assert N%2 and gcd(N1,N2)==1
assert P==4057639809179963429 and norm(j)==272 and norm(C)==185

h,R=185**2,(B//153)**2+(A//104)**2
assert R==3**45216*N
V=isqrt(2*b**4+25)
J=isqrt(V*V-h*R)
lo,hi=(V-J+h-1)//h,(V+J)//h
assert (lo%2**32,hi%2**32)==(3880551174,2156302209)
assert 10**8*N>P*hi*c**4
assert 272*lo*150**2>71**2*N1*c*c
assert 544*lo*25**2>16**2*N1*c*c
assert 9*544*lo>N1*(2*c+42)**2
print("PASS", P, norm(Q1).bit_length(), norm(Q2).bit_length())
