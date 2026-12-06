from math import gcd,isqrt,lcm

def jacobi(a,n):
    s=1
    a%=n
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                s=-s
        if a%4==n%4==3:
            s=-s
        a,n=n%a,a
    return s if n==1 else 0

def rows(S,D,eps):
    return [jacobi((S//D if D%p==0 else D)*2**eps,p)
            for p in range(3,S+1,2) if S%p==0 and
            all(p%j for j in range(2,isqrt(p)+1))]

assert rows(105,5,0)==[-1,1,-1]
assert rows(5,5,0)==[1]
assert 5**2+20==5*3**2 and 5**2-20==5
assert rows(239,1,1)==[1]
assert 169**2+239==2*120**2 and 169**2-239==2*119**2

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
assert rem==0 and C.bit_length()==832
u,a=N,pow(2,(N-1)//4,N)
assert (a*a+1)%N==0
while a*a>N:
    u,a=a,u%a
b=isqrt(N-a*a)
assert a*a+b*b==N and gcd(a,b)==gcd(b*c,C)==1
P=669637
F=3*79*4787
R,r=divmod(b,10*4787*P)
assert r==0 and R.bit_length()==381
assert gcd(R,2*5*F*P)==gcd(R,C)==1
assert b*c==4*25*F*P*R and pow(2,R-1,R)!=1
R_signs=tuple(jacobi(R,p) for p in (3,79,4787,P,C))
assert R_signs==(1,1,1,-1,1)
assert (jacobi(2,R),jacobi(P,R))==(-1,-1)
for eps in (0,1):
    for eta in (0,1):
        H_signs=((-1)**eps,(-1)**eta,(-1)**(eps+eta),
                 (-1)**(eps+eta),(-1)**eta)
        assert H_signs!=R_signs
        assert (R_signs[2]*H_signs[2])*(R_signs[3]*H_signs[3])==-1
        forced_FP=H_signs[0]*H_signs[1]*H_signs[2]*H_signs[3]
        assert forced_FP*jacobi(2**eps*P**eta,R)==1

M=lcm(*range(1,50001))
assert [gcd(pow(x,M,R)-1,R) for x in (2,a,c)]==[1,1,1]

def matmul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return ((a*e+b*g)%R,(a*f+b*h)%R,
            (c*e+d*g)%R,(c*f+d*h)%R)

for t in (3,c):
    A=(t,R-1,1,0)
    W=(1,0,0,1)
    for bit in bin(M)[2:]:
        W=matmul(W,W)
        if bit=="1":
            W=matmul(W,A)
    assert gcd(W[0]+W[3]-2,R)==1
print("literal restrictions, aggregate countercontrol, and smooth-order stops verified")
