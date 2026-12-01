from math import gcd, isqrt, prod

d = 4881
A, B = 3**270, 5**135
c = 7986363
R = A*A+B*B
K = 3**113+5**200-c
C, rem = divmod(R-K,441*39929)
assert rem == 0 and C.bit_length() == 832
assert R-K == 3**113*(3**427-1)+(B-5**100)*(B+5**100)+c
assert C%4 == 1 and gcd(C,prod((2,3,5,7,11,13,449,1627,39929))) == 1
assert gcd(C,R*A*B*(A*A-B*B)) == 1
assert C%3 == 2 and pow(C,813,1627) == 1626

a = 68248115439546959849817435571092475379441525015751864585003434745847789594235503208832147887304406718898971078813839167419831
b = 142991727069295733093077558431480169822414060291263111500248325524833351284140893769883117806547903152781318606457660987374980
x = 126486535191847620663967929100395960554098739324243886260240298197442372808914657019468991688747949101449162963713572879118427
y = 95423245000739644803107651060481140277995385197770424227723410472159704702682958594252363190364843574756710858422206648212562
assert a*a+b*b-32*d == x*x+y*y+d*746**2 == C
assert gcd(C,32*746*d)==1

def norm(z): return z[0]**2+z[1]**2
def bar(z): return z[0],-z[1]

def mul(z,w,n):
    a,b = z
    c,d = w
    return (a*c-b*d)%n,(a*d+b*c)%n

def div(z,w,n):
    return mul(z,mul(bar(w),(pow(norm(w),-1,n),0),n),n)

def ggcd(z,w):
    while w != (0,0):
        a,b = z
        c,d = w
        N = norm(w)
        s = (2*(a*c+b*d)+N)//(2*N)
        t = (2*(b*c-a*d)+N)//(2*N)
        z,w = w,(a-s*c+t*d,b-s*d-t*c)
    return z

def power(z,k,n):
    w = (1,0)
    while k:
        if k&1:
            w = mul(w,z,n)
        z = mul(z,z,n)
        k //= 2
    return w

def extract(n,alpha,eta):
    assert gcd(n,2*norm(alpha))==1 and (norm(eta)+1)%n==0
    r,s = mul(eta,div(bar(alpha),alpha,n),n)
    gamma = mul(alpha,(1+r,s),n)
    assert (norm(gamma)-2*r*norm(alpha))%n==0
    D = gcd(n,r)
    S = gcd(n,pow(D,n.bit_length(),n))
    assert norm(ggcd((n,0),gamma))==D
    g = ggcd((n,0),power(gamma,n.bit_length(),n))
    assert norm(g)==S and gcd(*g)==1
    return D,S,g

qp, qm = div((a,b),(4,4),C), div((x,y),(746,0),C)
assert (norm(qp)-d)%C == (norm(qm)+d)%C == 0
eta = div(qm,qp,C)
assert gcd(C,eta[0]*eta[1])==1
D,S,g = extract(C,(A,B),eta)
assert D == S == norm(g) == 1 and isqrt(C)**2 != C

n = 17**3*19**2
D,S,g = extract(n,(1,2),(439647,1396311))
assert (D,S) == (17,4913)
out = tuple(19*t for t in g)
assert out == (-893,988) and norm(out)==n
print("PASS: literal norm 1; control decodes", out)
