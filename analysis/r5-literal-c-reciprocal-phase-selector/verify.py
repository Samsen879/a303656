from math import gcd

def rows(n,x,y,w):
    assert n>1 and gcd(n,2*x*y*w)==1
    signs = (1,-1)
    real = [w+s*x+t*y for s in signs for t in signs]
    gauss = ([(w+s*x,y) for s in signs]
             + [(w+s*y,x) for s in signs]
             + [(w,x+y),(w,x-y)])
    return ([gcd(n,r) for r in real],
            [(gcd(n,a*a+b*b),a,b) for a,b in gauss])

def saturated(n,g):
    return gcd(n,pow(g,n.bit_length(),n))

def root_block(n,record):
    g,a,b = record
    assert g>1
    S = saturated(n,g)
    r = a*pow(b,-1,g)%g
    assert (r*r+1)%g==0
    for _ in range(n.bit_length().bit_length()):
        r = (r-(r*r+1)*pow(2*r,-1,S))%S
    assert (r*r+1)%S==0
    return S,r

a,b,c = 3**113,5**200,7986363
U,V = 3**61,5**10
X,Y = U**7,V**7
w = c-a-b
C,rem = divmod(a*X+b*Y+w,441*39929)
assert rem==0 and C.bit_length()==832
m = 3**314
x,y,W = 1,m*5**130,m*w
assert gcd(C,2*a*b*U*V*w*m)==1
assert (x*X-m*a)%C==(y*Y-m*b)%C==0
R,G = rows(C,x,y,W)
assert R==[1]*4 and [g for g,_,_ in G]==[1]*6

n = 875
U,V = 2,1
w = n-U**7-V**7
R,G = rows(n,pow(U,-7,n),pow(V,-7,n),w)
assert R==[1,7,5,1]
assert [g for g,_,_ in G]==[5,1,1,1,5,1]
D = saturated(n,R[1])
assert D==7 and gcd(D,n//D)==1 and D%4==3
assert root_block(n,G[0])==(125,68)
print("PASS: literal phase family empty; control extracts 7 and root 68 mod 125")
