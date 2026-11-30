from math import prod

ps = (103,127,131,151)
P = prod(ps)
G, R0 = 72*P*P, (P+1)//2
C,U,V = 20186395111860173428050,696150,156026934144900
K = C-U*R0

def shift(i,m):
    if i == 0:
        return (pow(3,C,m)+pow(5,C,m))%m
    j,l = ((R0-1,R0),(R0,R0-1))[i-1]
    return (pow(3,C-U*j,m)+pow(5,C-V*l,m))%m

def delta(i,m):
    a,r = divmod((shift(0,G*m)-shift(i,G*m))%(G*m),G)
    assert r == 0
    return a

assert shift(0,8)==2 and shift(0,9)==1
assert 22*pow(G//9,-1,27)%27==2
for ell,off,expected in zip(ps,(0,127**2,0,0),
                            ((85,40),(1,122),(15,70),(30,36))):
    m=ell**3
    assert tuple((off+shift(0,m)-shift(i,m))%m for i in (1,2)) == \
           tuple(j*ell*ell for j in expected)
assert (delta(1,5),(delta(2,5)-delta(1,5))%5)==(0,4)
assert all((4-1-s*s)%5 for s in range(5))

# 0.99*5**C/G < b*b < 1.01*5**C/G, and R/g < 100.
assert C>U+3 and C>3000 and 100*3**10<5**10
assert 500000*G>101*5**32 and 100000*G<99*5**32
assert 202*5**32<100*10000*G
# T>3**K/G, T<3**C/G, lambda>1e10 and lambda**2<b.
assert 2*(U+V)<K-1 and 6*K>5*C
assert 243**1000>2*G*10**20*125**1000
assert G>8 and 81<125

# Positive control with two factors sharing g=5.
H,h1,h2=3**8+5**6,3**7+5**4,3**2+5**3
s,X,Y,k,v,p,q,n=8,125,64,-28,25,-185,-135,42254
T=(h1-h2)//2
assert 2*X+1+s*s+2*s*Y==T
assert (p,q)==(Y+k*s-v,Y+k*s+v)
assert p%5==q%5==0
assert (n-H,n-h1,n-h2)==(2*((X+k)**2+v*v),
        2*(X*X+Y*Y),2*((X+1)**2+(Y+s)**2))
assert H<n<=2*H and (n-H)//2%3==2
# Negative control: the same mark requires nonzero v.
# If both factors share 125, then |v| >= 125, beyond full height.
assert 2*125**2>H
print("PASS: native strip bounds, positive shared-factor control, strict height rejection")
