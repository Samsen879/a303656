from math import isqrt
from itertools import product

ps, t = (3,7,11,23,47), 7590
extra = [{11},{23},{47},{11,23},{11,47},{23,47}]
menu = [[(34915,5060),(23530,2530)], [(2761,5060),(14146,2530)],
        [(6601,5060),(40756,2530)], [(37675,5060),(26290,2530)],
        [(41515,5060),(52900,2530)], [(9361,5060),(43516,2530)]]
A,B,C = [3**(t+i)+5**(t+j) for i,j in ((3,0),(1,2),(7,1))]
S = [[3**(t+7+e)+5**(t+1+h) for e,h in row] for row in menu]
for r,row in enumerate(S):
    for s in row:
        assert {p for p in ps if (s-C)%p == 0} == extra[r] | {3,7}
    assert [((s-C)//3%3, (s-C)//7%7) for s in row] == [
        (1,(r+3)%6+1), (2,r+1)]

for x,y in product((1,2),range(1,7)):
    assert sum(all(x==(s-C)//3%3 or y==(s-C)//7%7 for s in row)
               for row in S) == 1

K, X = 1+(B-A)//2, 5**120994
j = (K+isqrt(2*(X-A)-K*K))//2
assert max(A,B,C,*sum(S,[])) < X
for step, omit in ((41092208873,0), (20307014366,-1)):
    u, v = j+step, K-j-step
    n = A+u*u+v*v
    assert X < n < 2*X and n-B == (u-1)**2+(v-1)**2
    assert all((n-C)%p**2 == p for p in ps[1:])
    assert (n-C) % (9 if omit == 0 else 27) == (3 if omit == 0 else 9)
    for r,row in enumerate(S):
        mask = extra[r] | {3,7}
        ok = any(all((n-s)%p**2 in range(p,p**2,p) if p in mask
                     else (n-s)%p != 0 for p in ps) for s in row)
        assert ok == (r != omit)

# Independent reconstruction for every single deletion, from a simple root.
roots=(0,0,5,4,18)
modprod=1
for p in ps:
    modprod *= p*p
for single in range(6):
    digits=[1,single+1]
    selected=[]
    for i,row in enumerate(S):
        if i==single: continue
        chosen=next(s for s in row if digits[0]!=(s-C)//3%3 and digits[1]!=(s-C)//7%7)
        selected.append((i,chosen))
    for p in ps[2:]:
        bad={(s-C)//p%p for _,s in selected if (s-C)%p==0}
        digits.append(next(d for d in range(1,p) if d not in bad))
    U=0
    for p, x, digit in zip(ps,roots,digits):
        fx=A+x*x+(K-x)**2
        assert (fx-C)%p==0 and (4*x-2*K)%p
        y=x+p*(((C+p*digit-fx)//p)*pow(4*x-2*K,-1,p)%p)
        m=modprod//(p*p)
        U+=y*m*pow(m,-1,p*p)
    u=j+1+(U-j-1)%modprod
    v=K-u
    n=A+u*u+v*v
    assert X<n<2*X and n-B==(u-1)**2+(v-1)**2
    for i,s in selected:
        mask=extra[i]|{3,7}
        assert all((n-s)%p**2 in range(p,p**2,p) if p in mask
                   else (n-s)%p!=0 for p in ps)
    assert all((n-C)%p**2==p*d for p,d in zip(ps,digits))
print("all six literal deletion witnesses, isolated projections, and boundary control pass")
