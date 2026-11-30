R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
I=(1,0,0,1)

def mul(a,b,q=None):
    u,v,w,z=a
    x,y,s,t=b
    out=(u*x+v*s,u*y+v*t,w*x+z*s,w*y+z*t)
    return out if q is None else tuple(r%q for r in out)

B=(39480499,250*2496966,2496966,39480499)
Bi=(B[3],-B[1],-B[2],B[0])
assert mul(B,Bi)==I

def power(n,q):
    a,g=I,B
    while n:
        if n&1:
            a=mul(a,g,q)
        g=mul(g,g,q)
        n//=2
    return a

def T(z):
    return 500*z**4+180*z*z

def H(z):
    return 9+50*z*z

def Q(x,y):
    return x*x-x*y+8*y*y

def tr(A):
    a,b,c,d=A
    return Q(a,c)+Q(b,d)

# Aligned control: matrix step beta, target Pell exponent j+1.
S=(16595580,6205703,1951847,729868)
a,b,c,d=S
assert abs(a*d-b*c)==1 and tr(S)==H(B[2])
U=Q(a,c)-Q(b,d)
V=Q(a+b,c+d)-Q(a,c)-Q(b,d)
assert U%5==V%5==0 and U%2==V%2==1
x,y=(U+V)//10,(U-V)//10
assert (x+3*y)**2+(3*x-y)**2==T(B[2])+10

plus=tr(mul(S,B))-H(mul(B,B)[2])
minus=tr(mul(S,Bi))-H(0)
assert plus==110180040672165315568018442171022
assert minus==102001310776329605962327863601242
assert plus>0 and minus>0

# Uniform protected seed bound and unchanged e=73.
assert 20*20*9**2==32400<2**16
assert 39480499+15*2496966>2**26
q=4259**2
assert power(M,q)==I
for k in (0,6721):
    Z=power(2*(R+k*M),q)[2]
    assert (2*T(Z)+73)%q==4017*4259
print("one-hit trace control, protected seed bound, and e=73 verified")
