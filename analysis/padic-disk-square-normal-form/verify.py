from collections import Counter
def roots(p,m,d):
 q=p**m;d%=q
 if not d: return p**(m//2)
 v=0
 while d%p==0: d//=p;v+=1
 return 2*p**(v//2) if v%2==0 and pow(d,(p-1)//2,p)==1 else 0
for p in (3,11):
 for k in range(1,6):
  q=p**k
  for r,s,case in ((1,3,'square'),(2,3,'simple')):
   xs=range(0,q,p**r)
   values=Counter(((p*x*x+x**4) if case=='square' else (p*x+x*x))%q for x in xs)
   if k<=s:
    assert values=={0:p**max(0,k-r)}
   else:
    assert not any(y%p**s for y in values)
    for d in range(p**(k-s)):
     expected=p**(s-r)*(roots(p,k-s,d) if case=='square' else 1)
     assert values[p**s*d]==expected
  assert (p+1)%p==1
 print(p,'five finite levels across both normal forms')

