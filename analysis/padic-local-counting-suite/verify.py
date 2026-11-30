from collections import Counter
from itertools import product

def chi(a,p):
 a%=p
 return 0 if not a else (1 if pow(a,(p-1)//2,p)==1 else -1)
def v(x,p,m):
 x%=p**m
 if not x:return m
 n=0
 while x%p==0:x//=p;n+=1
 return n

# Cubic finite controls and wild image.
p=7;m=4;q=p**m
hist=Counter(pow(x,3,q) for x in range(q))
assert len(hist)==689 and (hist[0],hist[p**3],hist[2*p**3])==(49,147,0)
q=27
wild={(x**3+3*pow(4,-1,q)*x**4+3*pow(5,-1,q)*x**5)%q for x in range(q)}
assert wild=={0,1,5,14,23} and len({x**3%q for x in range(q)})==7

# Binary control counts.
p=11;q=p*p
for f,want in ((lambda x,y:x*y,(110,220,341)),
               (lambda x,y:x*x+y*y,(132,0,121)),
               (lambda x,y:x*x+p*y*y,(242,242,121))):
 h=Counter(f(x,y)%q for x,y in product(range(q),repeat=2))
 assert (h[1],h[p],h[0])==want
assert len({(x*x-p*p*y*y)%q for x,y in product(range(q),repeat=2)})==56

# Ternary exact recurrence checked by an independent convolution of actual residues.
def rec(p,m,d,t,eps,c):
 if m==0:return 1
 t%=p**m
 b=p-eps if t%p else p+(p-1)*eps
 n1=p*p+p*eps*chi(t*pow(c,-1,p),p) if d==0 else p*b
 if m==1:return n1
 reg=(n1-(1 if d==0 else p)*(t%p==0))*p**(2*m-2)
 if t%p:return reg
 if t%(p*p):
  return reg+((1+chi(t//p*pow(c,-1,p),p))*p**(2*m-1) if d==1 else 0)
 return reg+(p**3 if d in (0,1) else p**4)*rec(p,m-2,d if d in (0,1) else d-2,t//(p*p),eps,c)
for p,m in ((3,3),(7,2),(11,2),(11,3)):
 q=p**m
 for eps,d,c in product((-1,1),range(4),(1,2)):
  nonsq=next(a for a in range(2,p) if chi(a,p)==-1)
  sq=Counter(x*x%q for x in range(q))
  if eps==1: bh=Counter(x*y%q for x,y in product(range(q),repeat=2))
  else:
   bh=Counter()
   for a,na in sq.items():
    for b,nb in sq.items():bh[(a-nonsq*b)%q]+=na*nb
  zh=Counter(p**d*c*x*x%q for x in range(q))
  full=Counter()
  for a,na in bh.items():
   for b,nb in zh.items():full[(a+b)%q]+=na*nb
  assert all(full[t]==rec(p,m,d,t,eps,c) for t in range(q))
assert rec(11,3,2,121,-1,1)==1610510
print('tame/wild cube, binary cases, and ternary gap recurrences PASS')

