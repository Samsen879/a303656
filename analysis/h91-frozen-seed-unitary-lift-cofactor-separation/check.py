from math import gcd,isqrt
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
G=(39480499,2496966)
def mul(A,B,m):
 x,z=A;y,w=B
 return ((x*y+250*z*w)%m,(x*w+z*y)%m) if m else (x*y+250*z*w,x*w+z*y)
def pw(n,m=0):
 a=(1,0)
 for b in bin(n)[2:]:
  a=mul(a,a,m)
  if b=='1':a=mul(a,G,m)
 return a
def W(z):return 100*z**4+36*z*z+5
M=W(pw(8)[1]);R=M+1
assert M.bit_length()==827 and gcd(M,10)==1 and R%3==E%3==S%3==0
assert pw(R,M)==(1,0) and gcd(S,R)==390 and (8-E)%390==56
assert gcd(S,6567*R)==12870 and (8+4213*R-E)%12870==7466
F=[1,0,356,0,49286,0,356,0,1]
def red(f,g):
 f=[v%M for v in f]
 while f and not f[-1]:f.pop()
 inv=pow(g[-1],-1,M)
 while len(f)>=len(g):
  d=len(f)-len(g);v=f[-1]*inv
  for k,a in enumerate(g):f[k+d]=(f[k+d]-v*a)%M
  while f and not f[-1]:f.pop()
 return f
def mp(f,g):
 r=[0]*(len(f)+len(g)-1)
 for i,u in enumerate(f):
  for j,v in enumerate(g):r[i+j]=(r[i+j]+u*v)%M
 return red(r,F)
h=[1]
for b in bin(R//3)[2:]:
 h=mp(h,h)
 if b=='1':h=mp(h,[0,1])
h[0]=(h[0]-1)%M
g=F
degrees=[len(h)-1]
while h:
 g,h=h,red(g,h)
 if h:degrees.append(len(h)-1)
assert degrees==[6,4,2,0] and len(g)==1 and gcd(g[0],M)==1
p=1621
assert 39*39+10*10==p and all(p%d for d in range(2,isqrt(p)+1))
x,z=pw(E+511*S,p*p)
assert W(z)%(p*p)==1192*p and pw(811*S,p*p)==(1,1227*p)
assert (400*z**3+72*z)*x*1227%p==1224
for t,j in ((43494,1),(99954639,2)):
 assert (t-511)%811==0 and W(pw(E+S*t,p**(j+1))[1])%p**(j+1)%p**j==0
 assert W(pw(E+S*t,p**(j+1))[1])%p**(j+1)!=0
assert gcd(811*p,719*1439)==1 and 1439%4==3
assert all(1439%d for d in range(2,isqrt(1439)+1))
assert W(pw(E+205*S,1439**2)[1])%1439**2==276*1439
assert pw(719*1439*S,1439**2)==(1,0)
t=466836
assert t%719==205 and t%811==511
assert W(pw(E+t*S,p*p)[1])%(p*p)==1478*p
assert W(pw(E+t*S,1439**2)[1])%1439**2==1312*1439
print("PASS: full composite-modulus bezout veto; arbitrary unitary 1621 lifts; exact inert cofactor fixture")
