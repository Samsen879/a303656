from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod

known = (353, 1093, 3557, 2956614893)
F = (73, 1181, 29, 5501, 53, 956353, 5301533)
labels = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
rows = (
    (23,35,38,50), (198,491,690,983), (2,14,15,27),
    (156,2286,3215,5345), (18,26,27,35),
    (56834,97603,858750,899519),
    (1469838,1904494,3397039,3831695),
)

b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
h,R = 185**2,(B//153)**2+(A//104)**2
N1,r = divmod(185*(T*T+1)+306*T,26**2*17)
N2,s = divmod(185*(T*T+1)-306*T,8**2*17)
P = prod(known)
C,t = divmod(N1*N2,P)
assert r==s==t==0 and gcd(C,P)==1 and C%2
assert R==3**45216*C*P and A%104==B%153==0
us = [prod(p for p,e in zip(known,bits) if e)
      for bits in product((0,1),repeat=4)]

def ratios(ds,p):
    return {x*pow(y,-1,p)%p for x in ds for y in ds}

G={}
for j,(p,ds) in enumerate(zip(F,rows),1):
    assert all(p%q for q in range(2,isqrt(p)+1))
    assert gcd(2*h*R*C*P,p)==1 and len(set(ds))==4
    for D in ds:
        U=(h*D+R*pow(D,-1,p))*pow(2,-1,p)%p
        assert all(((U*U-pow(3,e,p))%p==0)==bool((i&j).bit_count()%2)
                   for i,e in enumerate(labels,1))
    # A mandatory hit gives a nonzero degree-four equation in D.
    # Its four verified roots exhaust all possibilities modulo p.
    G[p]=ratios(ds,p)

assert [D for D in range(1,128,4)
        if (h*D+R*pow(D,-1,128))%128==54]==[5,17,37,49,69,81,101,113]
# Together with D % 3 == 1, these are D % 96 in (37,49).

rs,M=sorted(ratios((37,49),96)),96
for p in (1181,5501,956353,5301533):
    inv=pow(M,-1,p)
    rs=[r+M*((s-r)*inv%p) for r in rs for s in G[p]]
    M*=p
alphas={Fraction(v,u) for u in us for v in us}
assert (M,len(rs),len(alphas))==(3162150013900945389024,3888,81)
assert gcd(C,M)==1

V=isqrt(2*b**4+25)
J=isqrt(V*V-h*R)
lo,hi=(V-J+h-1)//h,(V+J)//h
assert hi<5*lo

def short_quotients(r):
    x,y=M,r
    s,t=0,1
    while y:
        # y == r*t (mod M), with t a signed convergent denominator.
        if t>0 and y>t and 2*y*t<M:
            yield y,t
        q,z=divmod(x,y)
        x,y=y,z
        s,t=t,s-q*t

counts=[0]*7
near=[]
for alpha in alphas:
    n,d=alpha.numerator,alpha.denominator
    move=n*pow(d,-1,M)%M
    todo=[(p,d*pow(n,-1,p)%p) for p in (73,29,53)]
    for r in rs:
        for a,bb in short_quotients(r*move%M):
            counts[0]+=1
            if gcd(a,bb)!=1 or gcd(a*bb,M*P)!=1:
                continue
            counts[1]+=1
            if a*d>=5*bb*n or bb*n>=5*a*d:
                continue
            counts[2]+=1
            for i,(p,k) in enumerate(todo,3):
                if bb%p==0 or a*k*pow(bb,-1,p)%p not in G[p]:
                    break
                counts[i]+=1
            else:
                if lo*a*d>hi*bb*n or lo*bb*n>hi*a*d:
                    continue
                counts[6]+=1
                near.append((a,bb,n,d))

assert counts==[2394466,1229064,37444,3073,610,55,55]
assert len(near)==55 and all(gcd(a*bb,C)==1 for a,bb,_,_ in near)
assert min(near,key=lambda t:t[0]*t[1])==(
    410967526195,171154999,2956614893,385829)
print("PASS", M//2, counts, len(near))
