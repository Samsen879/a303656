from math import isqrt,prod,gcd
N=3**540+5**270+7986363
S=sorted(3**(5+18*u)+5**(200+9*v) for u in range(30) for v in range(19))
P=[p for p in range(3,884,4) if all(p%d for d in range(2,isqrt(p)+1))]
assert len(S)==len(set(S))==570 and len(P)==78
assert S[-1]<N and N%8==5
def val(a,p):
 assert a>0
 e=0
 while a%p==0:a//=p;e+=1
 return e
V=[[val(N-s,p) for s in S] for p in P]
E=[max(row) for row in V]
G=prod(p**max(e,1) for p,e in zip(P,E))
n=N+226*G
assert n%8==3 and N<n<min(3**545+5**200,3**5+5**371)
assert all(val(n-s,p)==e for p,row in zip(P,V) for s,e in zip(S,row))
assert all((n-s)%4==3 for s in S)
assert 10**54*(n-N)<N
print('PASS: h(n)=infinity in the fixed phase; same883 inert table; native mod8 NOT preserved')
a=599897200366067856329526934199224695322220806134214082693321720455211399614784968069852428907134472952975626257745763245963297714
b=286669866991340395471136606258910668277187414441475385063186268622794227145581448166532975043313964296564389381268813176748259071
assert S[18]==3**23+5**209 and N-S[18]==a*a+b*b and gcd(a,b)==1
print('PASS: native N0 has a genuine primitive norm at rank 19')
