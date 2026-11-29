from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 176461474920910931941810569527860928370828363064621083539311483076163467530
one, beta = (1,0), (39480499,2496966)

def pell(e,n):
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+250*y*v)%n, (x*v+y*u)%n
    a,b = one,beta
    while e:
        if e&1:
            a = mul(a,b)
        b = mul(b,b)
        e //= 2
    return a

def t(k,n):
    y,w = pell(R+M*k,n)
    z = 2*y*w%n
    return (500*z**4+180*z*z)%n

def prime(p):
    return p>1 and all(p%j for j in range(2,isqrt(p)+1))

def chi(a,p):
    v = pow(a%p,(p-1)//2,p)
    return -1 if v==p-1 else v

# p, side sign, C/p^2 mod p, normalized x for D=2117
panel = [
    (3,-1,1,1), (79,-1,28,0), (9887,-1,7103,2),
    (352951,-1,138734,0), (10374487,-1,7091029,0),
    (77171,1,22821,2), (128551,1,81362,0),
]
assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
assert t(K,64)==0 and [(t(K,83)+o)%83 for o in (8,9)]==[72,73]
assert all(prime(r) and r%4==1 for r in (5,29,73))
assert all(d%8==5 for d in (5,29,29*73))

def signs(d):
    return tuple(chi(d,p) for p,_,_,_ in panel)

assert signs(5)==(-1,1,-1,1,-1,1,1)
assert signs(29)==(-1,-1,-1,-1,-1,-1,1)
assert signs(73)==(1,1,1,1,1,-1,1)
assert all(chi(d,79)==chi(d,77171) for d in (1,5,29,145))

D = 29*73
assert signs(D)==tuple(eps for _,eps,_,_ in panel)
for p,eps,c,x in panel:
    assert prime(p) and p%4==3 and 0<c<p
    q = p**3
    C = (t(K,q)+(8 if eps==1 else 9))%q
    assert C==c*p*p
    u = pow(eps*pow(D,-1,p)%p,(p+1)//4,p)
    assert (D*u*u-eps)%p==0
    u += p*(((eps+p*x-D*u*u)//p)*pow(2*D*u,-1,p)%p)
    y = pow((4*eps*c-x*x)%p,(p+1)//4,p)
    Q = D*u*u
    assert (Q-eps)%(p*p)==p*x and y%p
    assert (4*Q*C-(Q-eps)**2-p*p*y*y)%q==0

Z = 24
A = 500*Z**4+180*Z**2+8
B = A+1
assert 7022**2+10802**2==A and 2892**2+12555**2==B
assert A==8*20748961 and B==9*17*113*9601
assert all(prime(p) and p%4==1 for p in (20748961,17,113,9601))
assert (A-8)%64==0 and isqrt(1+250*Z*Z)**2!=1+250*Z*Z

def F(Q):
    return A*Q-((Q-1)//2)**2

good,bad = 20129909,100000037
assert all(prime(d) and d%24==5 for d in (good,bad))
assert good==4130**2+1753**2 and F(good)==56921826**2
assert bad < 4*A+2 < 9*bad
assert F(bad)-118739939**2==27968411
assert 0<27968411<2*118739939+1

p = 4259
assert prime(p) and p%4==3 and pell(M,p*p)==one
assert (2*t(0,p*p)+73)%(p*p)==p*4017
print("PASS: coupled support veto, local class 2117, strict global control, e=73")
