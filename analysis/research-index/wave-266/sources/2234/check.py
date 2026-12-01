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
Q,D=3547,197
assert prime(Q) and prime(D) and D%4==1 and S%D==87
expected={(395,1),(1183,1),(1971,1),(2759,1),(787,-1),(1575,-1),(2363,-1),(3151,-1)}
found={(r,s) for r in range(3,Q,4) for s in (-1,1) if (r-s)%D==0}
assert found==expected
for r,s in found:
 if prime(r):assert r==787 and s==-1 and pow(250,(r-1)//2,r)==1
assert gcd(811*1621,Q*D)==1 and Q%4==3
assert pp(D*S,Q)==(1,0) and pp(S,Q)!=(1,0)
mod=Q*Q;step=pp(D*S,mod)
assert step==(1,790*Q)
assert [t for t in range(D) if W(pp(E+t*S,Q)[1])%Q==0]==[88,166]
for t,c,d,v in ((88,2405,1333,243),(166,285,2214,716)):
 x,z=pp(E+t*S,mod)
 assert W(z)%mod==c*Q and (400*z**3+72*z)*x*(step[1]//Q)%Q==d
 assert (c+d*v)%Q==0
assert (S&-S)==64 and pp(S,127)!=(1,0) and pp(2*S,127)==(1,0)
assert all(W(pp(E+t*S,127)[1])%127 for t in (0,1))
ts=(491207798966110784574768,774346316799941708068046)
for q in (1439,1523,1621):
 z0,z1=[pp(E+t*S,q*q) for t in ts]
 assert z0==z1
 if q==1621:assert W(z0[1])%(q*q)==1224*q
 else:assert W(z0[1])%q
a,b=[W(pp(E+t*S,mod)[1])%mod for t in ts]
assert a%Q!=0 and b%Q==0 and b!=0
print("PASS: no smaller inert reader of 197; both full 3547 phase slopes and matched exact older reads")
