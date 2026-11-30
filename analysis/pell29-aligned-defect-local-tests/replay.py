from fractions import Fraction

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def pell(n,q):
    def mul(a,b):
        y,w=a
        u,z=b
        return (y*u+29*w*z)%q,(y*z+w*u)%q
    a,g=(1,0),(9801,1820)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def f(y,w,r):
    return 13*y*y+9*w*w+448*w*y*r+(4453*w*w+9*y*y)*r*r

def character(a,p):
    return pow(a%p,(p-1)//2,p)

assert pell(R,16)==pell(M,16)==(1,0)
assert [(5+2**(2*j))%8 for j in (0,1,2)]==[6,1,5]
assert [(1+5*2**(2*j))%8 for j in (1,2)]==[5,1]

p=47
assert pell(R,p**3)==(8789,54764)
assert pell(M,p**3)==(1,16*p*p)
assert 8789%p==0 and 8789%p**2
assert character(4453,p)==p-1
assert [r for r in range(p) if f(0,9,r)%p==0]==[6,41]
y,w=pell(R,p*p)
assert [r for r in range(p*p) if f(y,w,r)%(p*p)==0]==[1028,1886]
for r,res in ((6,1786),(-6,564)):
    assert r%4==2 and f(y,w,r)%(p*p)==res and res%p==0

r=1886
assert r%4==2
assert (448*9*r)%p!=0 and (2*4453*81*r)%p!=0
for k,unit,chi in ((0,21,1),(2,15,46)):
    y,w=pell(R+M*k,p**3)
    assert f(y,w,r)%p**3==unit*p*p and character(unit,p)==chi
assert Fraction(p-1,2*p)/(1-Fraction(1,p*p))==Fraction(47,96)

q=4259**2
assert pell(M,q)==(1,0)
w=pell(R,q)[1]
assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
print("47^2 roots 1028, 1886; 1886 passes at k=0 and fails at k=2")
