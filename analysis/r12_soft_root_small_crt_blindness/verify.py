from collections import Counter
labels=[3**c+5**d for d in (5,23) for c in (4,10,16)]
A=11920928998128131
assert all((A-s)%9==0 for s in labels)
b=[(A-s)//9 for s in labels]
roots={p:{j for j in range(p) if any((168*j+t)%p==0 for t in b)} for p in (19,47)}
assert roots=={19:{6,7,14},47:{30,33,34,37,42,45}}
def tab(limit,a):
 n=Counter(sum(j%p in roots[p] for p in roots) for j in range(a,limit,11))
 return tuple(n[i] for i in range(3))
for a in range(11):
 got=tab(19*47*11,a)
 assert got==(656,219,18)
 assert sum(n*3**i*4**(2-i) for i,n in enumerate(got))==13286
 assert sum(n*9**i*16**(2-i) for i,n in enumerate(got))==200930
assert tab(5407,0)==(362,120,10) and tab(5407,10)==(360,121,10)
print('native roots, eleven complete refinements and two genuine endpoints PASS')
