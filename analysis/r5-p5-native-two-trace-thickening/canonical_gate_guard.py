#!/usr/bin/env python3
"""Independent exact guard: universal trace identities and actual C^2 saturation.
This checks the unconditional small gcd, NOT the missing full-B Bezout input.
Python standard library only; no imports from the construction programs.
"""
from math import gcd
import json
E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g=gcd(E,S);e=E//g;B=S//g
assert g==600836544 and B%2 and gcd(e,B)==1 and g%5 and E%5
assert g.bit_length()==30 and B.bit_length()==772
assert 39480499**2-250*2496966**2==1
assert 27*B>4*2**774
# Laurent polynomials in four formal variables; integer coefficients only.
z4=(0,0,0,0)
def add(*ps):
 out={}
 for p in ps:
  for a,c in p.items():out[a]=out.get(a,0)+c
 return {a:c for a,c in out.items() if c}
def scale(c,p):return {a:c*v for a,v in p.items() if c*v}
def mul(p,q):
 out={}
 for a,c in p.items():
  for b,d in q.items():
   n=tuple(x+y for x,y in zip(a,b));out[n]=out.get(n,0)+c*d
 return {a:c for a,c in out.items() if c}
def sub(p,q):return add(p,scale(-1,q))
one={z4:1};two=scale(2,one)
x,y,z,t=[{tuple(int(i==j) for i in range(4)):1} for j in range(4)]
f1=sub(x,two);f2=sub(y,t);f3=sub(z,t)
P=sub(sub(mul(y,z),x),two);Q=sub(sub(scale(2,z),y),t)
fricke=sub(add(mul(x,x),mul(y,y),mul(z,z)),add(mul(mul(x,y),z),scale(4,one)))
assert sub(sub(mul(f3,f3),add(mul(f1,P),mul(f2,Q))),fricke)=={}
u=x;ui={(-1,0,0,0):1};v=y;vi={(0,-1,0,0):1}
xx=add(u,ui);yy=add(v,vi);zz=add(mul(u,v),mul(ui,vi))
assert sub(add(mul(xx,xx),mul(yy,yy),mul(zz,zz)),add(mul(mul(xx,yy),zz),scale(4,one)))=={}
x2=mul(u,u);x3=mul(x2,u);x4=mul(x3,u)
quartic=add(x4,scale(356,x3),scale(49286,x2),scale(356,u),one)
assert quartic==mul(x2,add(mul(xx,xx),scale(356,xx),scale(49284,one)))
# Independent binary 2x2 companion matrices for D_n modulo F and K.
def radd(a,b,K):return ((a[0]+b[0])%K,(a[1]+b[1])%K)
def rmul(a,b,K):
 return ((a[0]*b[0]-49284*a[1]*b[1])%K,
         (a[0]*b[1]+a[1]*b[0]-356*a[1]*b[1])%K)
def matmul(a,b,K):
 return tuple(tuple(radd(rmul(a[i][0],b[0][j],K),rmul(a[i][1],b[1][j],K),K) for j in range(2)) for i in range(2))
def dickson(n,K):
 a=(((1,0),(0,0)),((0,0),(1,0)))
 p=(((0,1),(-1%K,0)),((1,0),(0,0)))
 while n:
  if n&1:a=matmul(a,p,K)
  p=matmul(p,p,K);n//=2
 return radd(a[0][0],a[1][1],K)
def pell(n,K):
 def m(a,b):return ((a[0]*b[0]+250*a[1]*b[1])%K,(a[0]*b[1]+a[1]*b[0])%K)
 a=(1,0);p=(39480499%K,2496966%K)
 while n:
  if n&1:a=m(a,p)
  p=m(p,p);n//=2
 return a
def norm(a,K):return (a[0]*a[0]-356*a[0]*a[1]+49284*a[1]*a[1])%K
rows=[]
for m in (1,5,17,59,1003,B):
 assert B%m==0
 c=pow(e,-1,m);C=2000*(5 if m%5==0 else 1);K=C*C
 Dm=dickson(m,K);Dc=dickson(c,K);tg=2*pell(2*g,K)[0]%K
 f=( (Dm[0]-2)%K,Dm[1] );h=( (Dc[0]-tg)%K,Dc[1] )
 residues=[norm(f,K),norm(h,K),(f[1]*h[0]-f[0]*h[1])%K]
 assert gcd(K,*residues)==C
 rows.append({'m':'B' if m==B else m,'C':C,'K':K,'norm1_norm2_delta_modK':residues,'gcd':C})
N=10000
assert c%N==1187 and gcd(c,10)==1
assert h==(13323982,54180009) and norm(h,N*N)==3890000
u_mod=norm(h,N*N)//N;b_fixed=pow(h[1],-1,N);v_fixed=pow(u_mod,-1,N)
T_E_mod=(2+1000*pell(E,N)[1]**2)%N
assert (u_mod,b_fixed,v_fixed,T_E_mod)==(389,8889,8509,4002)
assert (h[0]+h[1]*T_E_mod)%N==0
print(json.dumps({'status':'PASS' ,'g':g,'e_B_coprime':True,'B_bits':B.bit_length(),
 'canonical_denominator_log2_lower_above_power2':774,
 'formal_laurent_identities':3,
 'full_linear_phase_constants':{'N':N,'f2_mod_N_squared':h,'u_mod_N':u_mod,
 'inverse_B2_mod_N':b_fixed,'inverse_u_mod_N':v_fixed,'T_E_mod_N':T_E_mod},'canonical_small_gcd_controls':rows,
 'full_B_Bezout_claim':False,'large_prime_factor_explicitly_found':False},indent=2))
