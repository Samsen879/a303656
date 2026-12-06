from math import gcd,isqrt,lcm
R=int('325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256')
M=int('1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400')
BETA=(39480499,2496966)
def mul(a,b,D,p):
 x,y=a;z,w=b
 return ((x*z+D*y*w)%p,(x*w+y*z)%p)
def powr(a,n,D,p):
 z=(1,0)
 while n:
  if n&1:z=mul(z,a,D,p)
  n//=2;a=mul(a,a,D,p)
 return z
def primes_of(n):
 a=[]
 for p in range(2,isqrt(n)+1):
  if n%p:continue
  e=0
  while n%p==0:n//=p;e+=1
  a.append((p,e))
 if n>1:a.append((n,1))
 return a
def leg(a,p):
 return 0 if a%p==0 else (1 if pow(a%p,(p-1)//2,p)==1 else -1)
def admissible(d):
 f=primes_of(d)
 return all(e==1 and p not in (2,3,11) and leg(11,p)==1 for p,e in f)
Ds=set()
for b in range(7,1063,8):
 if not admissible(b) or leg(b,11)!=-1:continue
 for a in range(1,1063//b+1,4):
  if 2*a*b>=2126:continue
  if a*b%3==1 and gcd(a,b)==1 and admissible(a) and leg(a,11)==1:Ds.add(2*a*b)
rows=[
(14,15,4,(5,1),(19,79)),(158,7743,616,(13,1),(11,)),
(254,255,16,None,()),(302,4276623,246092,(643,37),(1399,)),
(518,2367,104,(23,1),(13,)),(542,4293183,184408,(163,7),(19,)),
(830,146411,5082,(29,1),(11,)),(878,9314703,314356,(563,19),(7,)),
(1070,2948491,90138,(229,7),(139,167)),(1214,73150798374975,2099470260104,(35,1),(7,)),
(1310,125100021,3456382,(181,5),(41,)),(1358,2999823,81404,(37,1),(17,37)),
(1406,75,2,None,()),(1670,100045691,2448162,(41,1),(3163,)),
(1838,24564830389263,572982049244,(43,1),(113,)),(1934,1935,44,None,())]
assert sorted(Ds)==[r[0] for r in rows]
assert powr(BETA,2*R,250,3)[1]==0 and powr(BETA,2*M,250,3)==(1,0)
for D,a,b,seed,ps in rows:
 assert a*a-D*b*b==1
 lim=isqrt(11*(2*a-2)//(4*D))
 hits=[(isqrt(11+D*k*k),k) for k in range(lim+1) if isqrt(11+D*k*k)**2==11+D*k*k]
 assert hits==([] if seed is None else [seed]),(D,hits)
 gates=[]
 for p in ps:
  assert len(primes_of(p))==1 and primes_of(p)[0]==(p,1)
  assert powr(BETA,4*M,250,p)==(1,0)
  X=((powr(BETA,4*R,250,p)[0]-1)*pow(10,-1,p)+9)%p
  h,k=seed;st=(h%p,k%p);state=st;ok=[];j=0
  while True:
   assert state==mul(st,powr((a,b),j,D,p),D,p)
   if leg(X*X-4*D*state[1]**2,p)>=0:ok.append(j)
   state=mul(state,(a,b),D,p);j+=1
   if state==st:break
   assert j<=2*p*p
  gates.append((j,ok));print(D,p,X,j,ok)
 if ps:
  assert not any(all(j%n in rr for n,rr in gates) for j in range(lcm(*(n for n,rr in gates))))
q=4259**2
assert powr(BETA,2*M,250,q)==(1,0)
z=powr(BETA,2*R,250,q)[1]
t=(500*pow(z,4,q)+180*pow(z,2,q))%q
assert (2*t+73)%q==4259*4017
print('all sixteen frozen joint square classes excluded; e73 remains exact')
