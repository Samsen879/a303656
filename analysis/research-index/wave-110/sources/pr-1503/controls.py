def mul(a,b):
    x,y=a; u,v=b
    return x*u-y*v, x*v+y*u
def norm(a):
    return a[0]**2+a[1]**2
def omega_square(a,b):
    return (a*a-3*b*b,2*a*b+b*b)
def decompose(a,b,c,d):
    A,B=(a,c),(b,d)
    s,t,v=mul(A,A),mul(A,B),mul(B,B)
    return tuple(s[i]+t[i]+3*v[i] for i in range(2))
assert (-4)*(-11)*44==1936
assert norm(decompose(-2,-0,-1,1))==5
assert tuple(sum(x) for x in zip(omega_square(-2,1),omega_square(-1,-1)))==(-1,0)
P,Q,b,d = -57,25,3,7
a,c=(P-b)//2,(Q-d)//2
Z=4
D=b*b+d*d
C=P*d-Q*b
assert P*b+Q*d==4
assert P*P+Q*Q-11*D==200*Z*Z+36
assert C*C-200*D*Z*Z==11*D*D+36*D-16
assert (4*b+C*d-b*D)%(2*D)==(4*d-C*b-d*D)%(2*D)==0
v=decompose(a,b,c,d)
assert v==(546,-597) and mul((99,-348),(2,1))==v
assert norm((99,-348))==500*Z**4+180*Z**2+25==130905
print("relative prime and unit controls passed; Z=4 Gaussian pair (99,-348)")

