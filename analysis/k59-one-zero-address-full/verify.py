from hashlib import sha256
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
from runpy import run_path

base=Path("a303656-k59-fixed-key/verify17.py")
assert sha256(base.read_bytes()).hexdigest()=="6cc52f02b9e795963294892e300f4a4c4db8b6a75ea7803d40e669d9c31a61b3"
old=run_path(str(base))
p=11; m=p**19
raw,alpha,ev,add,mul,comp=(old[s] for s in ("raw","a","e","polyadd","polymul","comp"))
normal=base.read_text().split("def divide",1)[1].split("if __name__",1)[0]
v0=(2417842081807,41258171,7671102,1491850,529727313)
d0=(64,2,74,6,33); d1=(7,0,4,9,0)
def units(n):
 return [(0,)*i+(1,)+(0,)*(n-1-i) for i in range(n)]
O7=(0,)*7; E7=units(7)
nodes=sorted((t for t in product(range(5),repeat=7)
              if 4*t[0]+5*t[1]+6*sum(t[2:])<=18),key=sum)
assert len(nodes)==128
P=[{} for _ in range(6)]; B={}
for t in nodes:
 i,j,*z=t
 v=tuple(x+p**2*i*a+p**3*j*b+p**4*c for x,a,b,c in zip(v0,d0,d1,z))
 val=list(raw(alpha,v,19)[0])
 for u in product(*(range(n+1) for n in t)):
  if u==t: continue
  factor=prod(comb(a,b) for a,b in zip(t,u))
  val=[a-factor*b for a,b in zip(val,B[u])]
 B[t]=[a%m for a in val]
 h={O7:1}
 for r,n in zip(E7,t):
  g={O7:1}
  for u in range(n):
   g=mul(g,{r:1,O7:-u},m)
  h=mul(h,add((pow(factorial(n),-1,m),g),mod=m),m)
 P=[add((1,f),(a,h),mod=m) for f,a in zip(P,B[t])]
assert sha256(repr([sorted(f.items()) for f in P]).encode()).hexdigest()==(
 "45b599f4ffdc34ea2ffe6af392ec91666de0a2ea7791e5875ff641fd2284134b")

q=p**10
O=(0,)*5; E=units(5)
A,Bb,T=({r:1} for r in E[:3])
total=0; census=[]
affine=(normal.replace("if e not in E and x%q","if e not in E and e!=O and x%q")
 .replace("rhs=[polyadd(*[","rhs=[polyadd((-h.get(O,0),{O:1}),*[")
 .replace("for r in (W,S)]","for r,h in zip((W,S),H)]"))
def setup(S,code):
 env=dict(p=p,m=m,O=O,E=E,P=S,polyadd=add,comp=comp)
 exec("def divide"+code,env)
 return (env[n] for n in ("R","heads","divide"))
for i,j in product(range(p*p),range(p)):
 S=[comp(f,[{O:i},{O:j}]+[{r:1} for r in E],m) for f in P]
 R,heads,divide=setup(S,affine)
 g=comp(divide(R[2],14),heads([A,Bb,T],1),p)
 ds=[c for c in range(p) if sum(a*c**r[1] for r,a in g.items() if sum(r)==r[1])%p==0]
 assert len(ds)==1
 z=[f.get(O,0) for f in heads([{O:b} for b in (0,ds[0],0)],7)]
 v=tuple(x+p**2*i*a+p**3*j*b+p**4*c for x,a,b,c in zip(v0,d0,d1,z))
 rows,node=raw(alpha,v,16)
 assert not any(rows) and tuple(ev["original"](node,p**16))==ev["F"](node,p**16)==(0,)*33
 key=tuple(x%p**4 for x in v)
 S=[comp(f,[{r:1,O:c} for r,c in zip(E,z)],m) for f in S]
 R,heads,divide=setup(S,normal)
 def gate(t,level):
  z=heads(t,level-14)
  return [{r:k%p for r,k in divide(comp(divide(f,w),z,p**(level-w)),level-1-w).items() if k%p}
          if level>w else {} for f,w in zip(R[2:],(14,15,16,17))]
 def chart(a,b,h):
  return [a,add((-1,a),(-2,b),(p,h),mod=q),b]
 lead=add((1,A),(1,Bb),(2,T),mod=p)
 assert gate([A,Bb,T],15)[0]==add((4,mul(lead,lead,p)),mod=p)
 f,*tail=gate(chart(A,Bb,T),17)
 assert not any(tail)
 L={r[:2]+(0,)+r[3:]:3*c%p for r,c in f.items() if r[2]==1}
 assert L.get(E[0])==1 and L.get(E[1])==8 and set(L)<={O,E[0],E[1]}
 u=(9+i-2*j)%p; c=2*(u*u-1)%p
 yvar=add((2,T),(1,L),mod=p)
 assert f==add((1,mul(yvar,yvar,p)),(c,{O:1}),mod=p)
 ys=[y for y in range(p) if (y*y+c)%p==0]
 census.append((i,j,key,tuple(ys)))
 for y in ys:
  total+=1
  h0=add((6*y,{O:1}),(-6,L),mod=q)
  g,*tail=gate(chart(A,Bb,add((1,h0),(p,T),mod=q)),18)
  assert not any(tail) and set(g)<={O,*E[:3]}
  if y:
   assert g.get(E[2])==4*y%p
   inv=pow(g[E[2]],-1,p)
   k=add((-inv,{r:c for r,c in g.items() if r!=E[2]}),(p,T),mod=q)
   t=chart(A,Bb,add((1,h0),(p,k),mod=q))
   pivot=2
  else:
   assert E[2] not in g and g[E[0]]
   inv=pow(g[E[0]],-1,p)
   a=add((-inv*g.get(O,0),{O:1}),(-inv*g.get(E[1],0),Bb),(p,A),mod=q)
   h=comp(add((1,h0),(p,T),mod=q),[a,Bb,T,{},{}],q)
   t=chart(a,Bb,h)
   pivot=0
  f,r29,r30,r31=gate(t,19)
  carry=(4+7*c+5*u*y)%p
  assert carry and [r29,r30,r31]==[{O:carry},{},{}]
  assert f.get(E[pivot]) and all(not r[pivot] or r==E[pivot] for r in f)
  digit=-f.get(O,0)*pow(f[E[pivot]],-1,p)%p
  for k in ((digit,(digit+1)%p) if (i,j) in ((1,0),(1,4),(120,10)) else ()):
   x=[0]*5;x[pivot]=k
   z=[sum(co*prod(a**b for a,b in zip(x,r)) for r,co in h.items())%q
      for h in heads(t,10)]
   v1=tuple(a+p**4*b for a,b in zip(v,z))
   assert tuple(x%p**4 for x in v1)==key
   _,node=raw(alpha,v1,19)
   val=tuple(ev["original"](node,m))
   assert val==ev["F"](node,m) and all(b%p**18==0 for b in val)
   nz=[(i,b//p**18) for i,b in enumerate(val) if b]
   lead=(f.get(O,0)+f[E[pivot]]*k)%p
   assert nz==([(28,lead)] if lead else [])+[(29,carry)]
   assert all((ev["original"](node[:i]+(node[i]+p**18,)+node[i+1:],m)[29]-val[29])%m==0
              for i in range(32))
   print("RAW19",i,j,y,k,v1,nz,sha256(repr(node).encode()).hexdigest())
assert len({t[2] for t in census})==1331 and total==1210
assert sha256(repr(census).encode()).hexdigest()==(
 "c800426791f9f4cb22d05735f21d8b9e7c7c1c5bebd4739770cd220a916fa2bd")
print("TOTALS",p**40,10*p**41,10*p**43,0)
