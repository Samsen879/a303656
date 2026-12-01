from math import gcd,isqrt
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
def mul(A,B,m):
 x,z=A;y,w=B
 return ((x*y+250*z*w)%m,(x*w+z*y)%m)
def pp(n,m):
 a=(1,0)
 for b in bin(n)[2:]:
  a=mul(a,a,m)
  if b=='1':a=mul(a,(39480499,2496966),m)
 return a
def W(z):return 100*z**4+36*z*z+5
def sG(x):return any(x%d==0 and x//d>=0 and isqrt(x//d)**2==x//d for d in (1,10,-1,-10))
ap,bp=180**2+40**2*11,176**2+40**2*11
assert (ap,bp)==(50000,48576) and not any(sG(x) for x in (-11,ap,bp,ap*bp))
assert (50**2,900,81)==(25*100,25*36,25*5-44)
assert pp(E,11)[1]==pp(S,11)[1]==0 and gcd(E,S)>0
P,Q=1621,1523
assert Q%4==3 and all(Q%j for j in range(2,isqrt(Q)+1))
assert pow(10,(P-1)//2,P)==P-1
D=761; mod=Q*Q
clock=pp(D*S,mod)
assert clock[0]%Q==1 and clock[1]%Q==0
assert pp(D*Q*S,mod)==(1,0) and pp(S,Q)!=(1,0)
roots=[a for a in range(D) if W(pp(E+a*S,Q)[1])%Q==0]
assert roots==[92,341]
for a,k,slope,u in ((92,57,1489,584),(341,1417,34,899)):
 x,z=pp(E+a*S,mod)
 assert W(z)%mod==k*Q and (k+slope*u)%Q==0
 assert (400*z**3+72*z)*(x*clock[1]//Q+z*(clock[0]-1)//Q)%Q==slope
m1,m2,m3=811*P,719*1439,761*Q
assert gcd(m1,m2)==gcd(m1,m3)==gcd(m2,m3)==1
for t,c in ((951483960716575272,0),(1398772157116266209,92)):
 assert t%m2==0 and t%m3==c and t%m1==43494
 assert W(pp(E+S*t,P**2)[1])%(P**2)==1224*P
 assert W(pp(E+S*t,1439**2)[1])%1439**2==277187
 value=W(pp(E+S*t,mod)[1])%mod
 assert (value==57*Q if c else value%Q!=0)
print('PASS: irreducibility norm tests, full 1523 clock, and both exact matched refinements')
