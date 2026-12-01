from math import gcd,isqrt
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
G=(39480499,2496966)
def mul(A,B,D,p):
 x,z=A;y,w=B
 return ((x*y+D*z*w)%p,(x*w+z*y)%p) if p else (x*y+D*z*w,x*w+z*y)
def pw(k,G,D,p):
 a=(1,0)
 for b in bin(k)[2:]:
  a=mul(a,a,D,p)
  if b=='1':a=mul(a,G,D,p)
 return a
def F(k,q):return 1+4*k-k*k+(20*k-4)*q
def Q(p):return {a*a%p for a in range(p)}
primes=(13,31,19,41)
m=313937;assert m==13*31*19*41
def test(k,p,j):
 z=pw(j,G,250,p)[1]
 return F(k,z*z)%p in Q(p)
def row(p):
 d=3 if p in (13,31) else 2
 period=None
 for n in range(1,2*(p+1)):
  if pw(n,G,250,p)==(1,0):
   period=n;break
 assert period and period%d==0
 vals=[pw(n,G,250,p)[1]**2%p for n in range(period)]
 assert vals[0]==0 and all((v==0)==(i%d==0) for i,v in enumerate(vals))
 assert len(set(vals))==2
 a=[(test(k,p,0),test(k,p,1)) for k in range(p)]
 return tuple(a.count(x) for x in ((False,False),(True,False),(False,True),(True,True)))
assert [row(p) for p in primes]==[(2,4,5,2),(6,9,8,8),(3,6,5,5),(11,9,9,12)]
def survive(p,q):
 return sum(any(test(k,p,j) and test(k,q,j) for j in (0,1)) for k in range(p*q))
assert survive(13,31)==198 and survive(19,41)==381 and m-198*381==238499
assert all(any(test(12,p,j) for j in (0,1)) for p in primes)
assert not any(test(12,13,j) and test(12,31,j) for j in (0,1))
assert not any(test(12,19,j) and test(12,41,j) for j in (0,1))
assert E%6==S%6==0
assert (4+2)*(9+8)*(6+5)*(9+12)==23562
X,Z=pw(8,G,250,0)
assert X*X-250*Z*Z==1
W=100*Z**4+36*Z*Z+5
u,a=W,pow(2,(W-1)//4,W)
assert (a*a+1)%W==0
while a*a>W:u,a=a,u%a
b=isqrt(W-a*a)
assert a*a+b*b==W
ks=[]
for A,B,r in ((a,b,193827),(-a,b,73374),(b,a,279256)):
 k=10*Z*Z+2-A
 assert k%m==r and B*B==F(k,Z*Z)
 ks.append(k)
assert all(F(k,0)%13 not in Q(13) for k in ks[:2])
assert all(test(ks[-1],p,0) for p in primes)
assert pw(E,G,250,17)[1]==0 and pw(S,G,250,17)[1]==0
assert F(ks[-1],0)%17==5 and 5 not in Q(17)
print('PASS: common-phase k obstruction, frozen counts and 3 nonfrozen exact Pell norm charts')
