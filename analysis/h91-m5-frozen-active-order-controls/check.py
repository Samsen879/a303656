from math import gcd, isqrt
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
G=(39480499,2496966)
def mul(x,y,p):
 a,b=x;c,d=y
 return ((a*c+250*b*d)%p,(a*d+b*c)%p)
def ap(n,p):
 q=(1,0)
 for b in bin(n)[2:]:
  q=mul(q,q,p)
  if b=='1':q=mul(q,G,p)
 return q
def W(z,p):return (100*pow(z,4,p)+36*z*z+5)%p
def roots(p,d):
 a,b=ap(E,p);x,y=ap(S,p)
 assert ap(S*d,p)==(1,0)
 L=[]
 for i in range(d):
  if i:assert (a,b)!=ap(E,p)
  if W(b,p)==0:L.append(i)
  a,b=(a*x+250*b*y)%p,(a*y+b*x)%p
 assert (a,b)==ap(E,p)
 return L
for p in (466079,66587,769151):
 assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
p=466079
assert 233039==397*587 and all(all(q%i for i in range(2,isqrt(q)+1)) for q in (397,587))
assert ap(233039,p)==(1,0) and all(ap(d,p)!=(1,0) for d in (397,587))
assert 233039//gcd(233039,S)==397 and roots(p,397)==[89]
assert ap(E+89*S,p)==(91970,463242)
assert W(ap(E+89*S,p*p)[1],p*p)==5281*p
assert W(ap(E+211*S,p)[1],p)==388597
assert 587>397
p=769151
assert roots(p,15383)==[1095,8449] and 15383%5
p=66587
assert roots(p,2561)==[1725] and W(ap(E,p)[1],p)==55745
H=170529307; assert H==p*2561
assert ap(H*S,p*p)==(1,0) and W(ap(E+1725*S,p*p)[1],p*p)==7562*p
assert gcd(E+1725*S,H*S)==gcd(E,S)
p=1439
assert W(ap(E+1197273090626*S,p**5)[1],p**5)==266*p**4
assert (10*W(ap(E,4259**2)[1],4259**2)+23)%4259**2==4259*4017
print("PASS: frozen active-order controls, exact odd subprogression, and finite even ancestor endpoint")
