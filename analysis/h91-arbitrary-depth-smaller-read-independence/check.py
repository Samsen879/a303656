from math import gcd,isqrt
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
G=(39480499,2496966)
def mul(A,B,m):
 x,z=A;y,w=B
 return ((x*y+250*z*w)%m,(x*w+z*y)%m)
def pp(n,m):
 a=(1,0)
 for b in bin(n)[2:]:
  a=mul(a,a,m)
  if b=='1':a=mul(a,G,m)
 return a
def W(z):return 100*z**4+36*z*z+5
def prime(p):return p>1 and all(p%j for j in range(2,isqrt(p)+1))
assert prime(1523) and prime(761) and 1523==2*761+1 and 761%4==1
assert all(gcd(r*(r-1)*(r+1),761*1523)==1 for r in range(3,1523,4) if prime(r))
assert gcd(811*1621,761*1523)==1
for p in (3,11,23,811):
 u,z=pp(E,p);step=pp(S,p);a=(u,z);seen=set()
 while a not in seen:
  seen.add(a); assert W(a[1])%p
  a=mul(a,step,p)
 assert a==(u,z)
assert pp(S,719**2)==(1,559*719)
assert W(pp(E,1439)[1])%1439 and pp(719*S,1439)==(1,0)
for t,k in ((1343611048053720930,1),(2149360893501550910644,2)):
 assert W(pp(E+S*t,1621**2)[1])%1621**2==1224*1621
 assert W(pp(E+S*t,1523**2)[1])%1523**2==57*1523
 w=W(pp(E+S*t,1439**(k+1))[1])
 assert w%1439**k==0 and w%1439**(k+1)!=0
print("PASS: all smaller inert prime order supports avoid 761 and 1523; actual matched depth-1/2 controls")
