from collections import Counter
p=11
def discr(t): return 25-6*t-2*t*t
def pred(t,k):
 q=p**k
 if t%p in (6,8): return 4
 if t%p!=3: return 0
 D=discr(t)%q
 if not D: return 2*p**(k//2)
 v=0
 while D%p==0:
  D//=p
  v+=1
 return 4*p**(v//2) if v%2==0 and pow(D,(p-1)//2,p)==1 else 0
for k in range(1,5):
 q=p**k
 lam=next(i for i in range(1,q) if (2*i*i+1)%q==0)
 iv2=pow(2,-1,q);iv2l=pow(2*lam,-1,q)
 hist=Counter()
 for x in range(1,q):
  if x%p==0: continue
  xi=pow(x,-1,q); u=(x+xi)*iv2%q; y=(x-xi)*iv2l%q
  assert (y*y+2*(u*u-1))%q==0
  hist[(-3*u*u-5*u*y)%q]+=1
 assert sum(hist.values())==10*p**(k-1)
 assert all(hist[t]==pred(t,k) for t in range(q))
 assert len(hist)==2*p**(k-1)+1+sum(5*p**(k-2*n-1) for n in range(1,(k-1)//2+1))
 print(k,len(hist),sum(hist.values()))
assert discr(3)==-11 and discr(36)==-23*121 and discr(157)==-415*121
