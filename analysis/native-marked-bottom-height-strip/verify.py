from math import isqrt

Q = 103*131*151
P = 127*Q
G = 72*P*P
D = 16*Q*Q
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)

marks = ((64,16),(27,2),(103,0),(127,73),(131,0),(151,0))
classes = [x for x in range(13716)
           if all(D*x%m==a for m,a in marks)]
assert classes==[4613]
assert list(range(4613,32045,13716))==[4613,18329]
assert 4613==7*659 and 659%7

# True first remainder at the same native target.
mu = 18329
x,y = 4*Q*52,4*Q*125
N = D*mu
assert x*x+y*y==N
assert all(N%m==a for m,a in marks)

p = 19427
assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
assert G%p and D%p
M = G*p*p
H_mod = (pow(3,C,M)+pow(5,C,M))%M
h1_mod = (pow(3,K+U,M)+pow(5,U,M))%M
diff = (H_mod-h1_mod)%M
assert diff%G==0
delta = diff//G
assert delta==186188897
assert (N+delta)%(p*p)==p*13773
assert (-13773*pow(D,-1,p))%p==13535

gap = G*D*32045
assert gap==10260347446069236552913756007251743360
assert C>100 and gap<5**100  # The excluded strip lies within H<n<=2H.
print("PASS: first norm shell fails at the second label")
