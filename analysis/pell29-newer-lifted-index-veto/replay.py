from math import gcd, isqrt
from fractions import Fraction

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def mul(a,b,q):
    y,w=a
    u,z=b
    return (y*u+29*w*z)%q,(y*z+w*u)%q

def pell(n,q):
    a,g=(1,0),(9801,1820)
    while n:
        if n&1:
            a=mul(a,g,q)
        g=mul(g,g,q)
        n//=2
    return a

def factors(k,q):
    w=pell(R+M*k,q)[1]
    return (1+90*w*w)%q,(13+450*w*w)%q

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

panel=(3019,4799,12211,14519,15971,19207,21143,40151,54011,326983)
assert all(prime(p) and p%4==3 for p in panel)
bad=[]
for k in range(32):
    cut=False
    for p in panel:
        a,b=factors(k,p*p)
        assert a and b and (a%p or b%p)
        cut |= a%p==0 or b%p==0
    if cut:
        bad.append(k)
assert bad==[0,2,7,8,9,10,12,14,17,18,19,20,22,26,27,29,30,31]
print("excluded in [0,32):",bad)

k=1098525
p=19207
assert k==291*3775
a,b=factors(k,p**3)
assert a==5241*p*p and b%p==8
assert pell(M*291*p*p,p**3)==(1,0)

p,t=326983,5839
a,b=factors(k,p*p)
assert a%p==65395 and b==31270*p
assert prime(t) and pell(M,p)!=(1,0)
assert pell(M*t,p*p)==(1,33596195318)
a,g=pell(R,p),pell(M,p)
roots=[]
for b in range(t):
    y,w=a
    assert (1+90*w*w)%p
    if (13+450*w*w)%p==0:
        u=factors(b,p*p)[1]//p
        d=900*y*w*(33596195318//p)%p
        j=-u*pow(d,-1,p)%p
        assert factors(b+t*j,p*p)[1]==0
        roots.append((b,u,d,j))
    a=mul(a,g,p)
assert roots==[(793,296017,160344,59673),(1159,296550,166639,94962)]
assert divmod(k,t)==(188,793) and gcd(291*19207**2,t*p)==1
assert Fraction(2*p,t*(p+1))==Fraction(326983,954629788)
print("lift veto and new root classes:",k,roots)

q=4259**2
assert pell(M,q)==(1,0)
w=pell(R,q)[1]
assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
