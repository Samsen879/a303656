from hashlib import sha256
from pathlib import Path
from itertools import product
from math import comb,prod
from collections import defaultdict
f=Path(__file__).resolve().parent.parent/'a303656-second-ordinary/frozen-1257/source17.py'
assert sha256(f.read_bytes()).hexdigest()=='96dd3134e583a8f1562da74a92ccfed4672ab8a7c11adf0758fe37eed4cfdc31'
manifest=f.parent/'SHA256SUMS'
assert sha256(manifest.read_bytes()).hexdigest()=='62ce5406cdc213a9ad78229c3d61051fada914afc21ef84d31f9f4b472e56f63'
for line in manifest.read_text().splitlines():
 digest,name=line.split('  ',1)
 if name.startswith('frozen/'):
  assert sha256((f.parent/name).read_bytes()).hexdigest()==digest,name
T=f.read_text()
e={'__file__':str(f)}
s=T.split('from itertools import product',1)[0].replace('motion_text=sys.stdin.read()',"motion_text=''")
exec(compile(s,str(f),'exec'),e)
p=11
a=e['alpha']; raw=e['raw']; level=globals().get('LEVEL',17)
assert level in (17,18)
m=p**level
v=(2417842081807,41258171,7671102,1491850,529727313)
def value(z,L=level):
 w=tuple(x+p**4*y for x,y in zip(v,z))
 return raw(a,w,L)
exec(T[T.index('def polyadd'):T.index('entries=[literal_eval')])
nodes=sorted((z for z in product(range(3),repeat=5) if sum(z)<=2),key=sum)
O=(0,)*5; E=[tuple(int(j==i) for j in range(5)) for i in range(5)]
assert len(nodes)==21
B={}
P=[{} for _ in range(6)]
for t in nodes:
 y,_=value(t)
 y=[*y]
 for c in product(*(range(r+1) for r in t)):
  if c!=t:
   k=prod(comb(ti,ci) for ti,ci in zip(t,c))
   y=[a-k*b for a,b in zip(y,B[c])]
 B[t]=tuple(r%m for r in y)
 h={O:1}
 for i,j in enumerate(t):
  h=polymul(h,({O:1},{E[i]:1},{tuple(2*r for r in E[i]):pow(2,-1,m),E[i]:-pow(2,-1,m)})[j],m)
 for j in range(6): P[j]=polyadd((1,P[j]),(B[t][j],h),mod=m)
def divide(f,w):
 assert all(t%p**w==0 for t in f.values()),(w,f)
 return {e:t//p**w for e,t in f.items()}
R=[P[0],polyadd((1,P[1]),(-6*p,P[0]),mod=m),*P[2:]]
H=[divide(R[0],9),divide(R[1],11)]
assert [[h.get(e,0)%p for e in E] for h in H]==[[5,5,3,7,10],[8,8,7,9,1]]
def heads(t,depth):
 q=p**depth
 W,S=[[h.get(x,0)%q for x in E] for h in H]
 det=pow((W[0]*S[4]-W[4]*S[0])%q,-1,q)
 nonlin=[{e:x%q for e,x in h.items() if e not in E and x%q} for h in H]
 assert all(x%p==0 for g in nonlin for x in g.values())
 rhs=[polyadd(*[(-r[i],t[i-1]) for i in (1,2,3)],mod=q) for r in (W,S)]
 z=[{},*t,{}]
 for _ in range(depth):
  aa,bb=[polyadd((1,f),(-1,comp(g,z,q)),mod=q) for f,g in zip(rhs,nonlin)]
  z=[polyadd((det*S[4],aa),(-det*W[4],bb),mod=q),*t,
     polyadd((-det*S[0],aa),(det*W[0],bb),mod=q)]
 assert all(not comp(f,z,q) for f in H)
 return z
if __name__ == '__main__':
    for j in range(2,6):
     print("ORD",j,min((t for t in range(17) if any(c%p**(t+1) for c in R[j].values())),default=17))
    i,j,k=({z:1} for z in E[:3])
    offset=[min((t for t in range(17) if any(c%p**(t+1) for c in g.values())),default=17) for g in R[2:]]
    def tail(t):
     z=heads(t,3)
     return [comp(divide(f,w),z,p**(17-w)) for f,w in zip(R[2:],offset)]
    g=polyadd((1,i),(1,j),(2,k),mod=p)
    square=polymul(g,g,p)
    old=[{e:t%p for e,t in f.items() if t%p} for f in tail((i,j,k))]
    assert offset==[14,15,16,17]
    assert old==[polyadd((c,square),mod=p) for c in (4,6,3,0)]
    print("G15",old)

    X,Y,h=({z:1} for z in E[:3])
    t=(X,polyadd((-1,X),(-2,Y),(p,h),mod=p**4),Y)
    AA=tail(t)
    gate=[]
    for w,g in zip(offset,AA):
     gate.append({e:c%p for e,c in divide(g,16-w).items() if c%p})
    print("G17",gate,flush=True)

    q=p**8
    y=polyadd((2,h),(1,X),(8,Y),(3,{O:1}),mod=p)
    expect=polyadd((1,polymul(y,y,p)),(6,{O:1}),mod=p)
    assert gate==[expect,{},{},{}]
    def at(g,t,m):
     return sum(c*prod(x**a for x,a in zip(t,e)) for e,c in g.items())%m
    for hh in (0,6,2):
     zz=[at(g,(0,0,hh,0,0),q) for g in heads(t,8)]
     out,x=value(zz)
     res=tuple(e['original'](x,m))
     assert e['F'](x,m)==res
     assert [(i,r) for i,r in enumerate(res) if r]==([(28,4*p**16)] if hh==0 else [])
     print("FINAL9",hh,tuple(w+p**4*k for w,k in zip(v,zz)),
           [(i,r) for i,r in enumerate(res) if r],sha256(repr(x).encode()).hexdigest())
    assert pow(5,(p-1)//2,p)==1

