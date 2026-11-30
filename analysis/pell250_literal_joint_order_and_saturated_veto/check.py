R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 113851744398377576010476825857319432944468631939054
E = 20*(R+M*K)
D = 2*(73*1319)**2*5046634250198207101
s = 10**56
assert E > 110 and 2000*D < 2**110
assert s*(s+1)*(18*s+4) < 19*s**3 < 9*E
assert (s+1)**2 > 10**112

def power(n,q):
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+10*y*v)%q, (x*v+y*u)%q
    a,g = (1,0),(19,6)
    while n:
        if n & 1:
            a = mul(a,g)
        g = mul(g,g)
        n //= 2
    return a

def N(q):
    _,w = power(E//2,5*q)
    assert w % 5 == 0
    z = w//5
    return (500*z**4+180*z*z+2) % q


from math import gcd
def eliminant(a,b,q):
    u=2*power(a,q)[0]%q
    x,y,z,w=2,0,0,1
    for _ in range(1,b):
        x,y,z,w=z,w,(-3284*w-x)%q,(z-356*w-y)%q
    return ((u-z)**2+356*(u-z)*w+3284*w*w)%q
def vp(n,p):
    n=abs(n)
    assert n
    j=0
    while n%p==0: n//=p; j+=1
    return j

s=10**168
assert 4+18*s<9*E
p,q=73,1319
u,v=74*73,659*1319
assert gcd(u,v)==1
assert power(u,p*p)==power(v,q*q)==(1,0)
a=(E+u*((-2*E)*pow(u,-1,v)%v))%(u*v)
assert (a,u*v,p*p*q*q)==(399320644,4695531842,9271186369)
assert a%u==E%u and a%v==(-E)%v
assert eliminant(a,1,p*p*q*q)==0
d=1319
assert N(d*d)==0 and N(d**3)!=0 and d%4==3 and d*d%4==1
assert gcd(N(d*d)//d,d)!=1 and gcd(N(d**4)//(d*d),d*d)==1
r=4259**2
assert (2*N(r)+69)%r==4017*4259
print("Exact joint opposite-sign relation, saturation countercontrol, and e=73")
