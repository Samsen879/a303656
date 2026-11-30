from hashlib import sha256
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
from runpy import run_path

base=Path("a303656-k59-fixed-key/verify17.py")
assert sha256(base.read_bytes()).hexdigest()=="6cc52f02b9e795963294892e300f4a4c4db8b6a75ea7803d40e669d9c31a61b3"
old=run_path(str(base))
p=11;m=p**19
raw,alpha,ev,add,mul,comp=(old[s] for s in ("raw","a","e","polyadd","polymul","comp"))
normal=base.read_text().split("def divide",1)[1].split("if __name__",1)[0]
v0=(2417842081807,41258171,7671102,1491850,529727313)
d=(7,0,4,9,0)
centers=[
 v0,
 (5113037896624,41258171,7764272,1503829,170931816885),
 (4728024949118,41258171,7696391,1515808,2896367758707),
 (3504155804125,41258171,7789561,1527787,1604043305848),
 (3737938484553,41258171,7721680,1539766,2014344871357),
 (3306183866368,41258171,7814850,1551745,2093547000649),
 (3750837224187,41258171,7746969,1563724,2296719425599),
 (3144438579500,41258171,7840139,1575703,264759397435),
 (3677349334778,41258171,7772258,1587682,2654119588191),
 (4782664816389,41258171,7865428,1599661,1019853745795),
 (2428102983084,41258171,7797547,1611640,1997173525891),
]
def units(n):
 return [(0,)*i+(1,)+(0,)*(n-1-i) for i in range(n)]
O6=(0,)*6
E6=units(6)
nodes=sorted((t for t in product(range(4),repeat=6) if sum(t)<=3),key=sum)
assert len(nodes)==84
P=[{} for _ in range(6)]; B={}
for t in nodes:
 j,*z=t
 v=tuple(x+p**3*j*s+p**4*b for x,s,b in zip(v0,d,z))
 val=list(raw(alpha,v,19)[0])
 for u in product(*(range(n+1) for n in t)):
  if u==t: continue
  factor=prod(comb(a,b) for a,b in zip(t,u))
  val=[a-factor*b for a,b in zip(val,B[u])]
 B[t]=[a%m for a in val]
 h={O6:1}
 for r,n in zip(E6,t):
  g={O6:1}
  for u in range(n):
   g=mul(g,{r:1,O6:-u},m)
  h=mul(h,add((pow(factorial(n),-1,m),g),mod=m),m)
 P=[add((1,f),(a,h),mod=m) for f,a in zip(P,B[t])]
assert sha256(repr([sorted(f.items()) for f in P]).encode()).hexdigest()==(
 "f1f841a70c644bcdd11083541b2a605931943c17865321ee8f6618c373034db8")
q=p**10
O=(0,)*5; E=units(5)
A,Bb,T=({r:1} for r in E[:3])
total=0; keys=set()
for j,v in enumerate(centers):
 shift=[b-a-p**3*j*c for a,b,c in zip(v0,v,d)]
 assert not any(r%p**4 for r in shift)
 rows,node=raw(alpha,v,16)
 assert not any(rows) and tuple(ev["original"](node,p**16))==ev["F"](node,p**16)==(0,)*33
 key=tuple(x%p**4 for x in v)
 assert key not in keys
 keys.add(key)
 S=[comp(f,[{O:j}]+[{r:1,O:c//p**4} for r,c in zip(E,shift)],m) for f in P]
 if j==0:
  assert [{r:c%p**17 for r,c in f.items() if c%p**17} for f in S]==old["P"]
 env=dict(p=p,m=m,O=O,E=E,P=S,polyadd=add,comp=comp)
 exec("def divide"+normal,env)
 R,heads,divide=(env[n] for n in ("R","heads","divide"))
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
 u=(9-2*j)%p
 c=2*(u*u-1)%p
 yvar=add((2,T),(1,L),mod=p)
 assert f==add((1,mul(yvar,yvar,p)),(c,{O:1}),mod=p)
 ys=[y for y in range(p) if (y*y+c)%p==0]
 print("KEY",j,key,"branches",ys)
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
  print("CARRY",j,y,carry)
  digit=-f.get(O,0)*pow(f[E[pivot]],-1,p)%p
  for k in ((digit,(digit+1)%p) if j in (1,4) else ()):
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
   print("RAW19",j,y,k,v1,nz,sha256(repr(node).encode()).hexdigest())
assert len(keys)==11 and total==10
print("TOTALS",11*p**37,10*p**39,10*p**41,0)
