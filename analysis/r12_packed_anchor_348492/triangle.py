"""Exact three-row worst union where the first two maximum targets are forced."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm

ROWS=((547,7,91),(967,161,161),(599,299,299))

def triple(c,d):
    U=lcm(*(a for p,a,b in ROWS))
    V=lcm(*(b for p,a,b in ROWS))
    H=[]
    positions=[]
    sums=[]
    for p,a,b in ROWS:
        X=[pow(3,c+2*x,p) for x in range(a)]
        Y=[pow(5,d+18*y,p) for y in range(b)]
        hist=Counter((u+v)%p for u,v in product(X,Y))
        H.append(hist)
        sums.append([X,Y])
        t=hist.most_common()
        positions.append((t[0][0],t[0][1]*U*V//(a*b),t[1][1]*U*V//(a*b)))
    union=set()
    hits=[]
    for (p,a,b),(X,Y),(target,mx,_) in zip(ROWS[:2],sums,positions):
        E={(xx,yy) for x,u in enumerate(X) for y,v in enumerate(Y) if (u+v)%p==target
           for xx in range(x,U,a) for yy in range(y,V,b)}
        assert len(E)==mx
        hits.append(E)
        union |= E
    X,Y=sums[2]
    p,a,b=ROWS[2]
    inside=Counter((X[x%a]+Y[y%b])%p for x,y in union)
    extra,t=max((n*U*V//(a*b)-inside[t],t) for t,n in H[2].items())
    best=len(union)+extra
    loose=sum(mx for _,mx,_ in positions)
    # Any triples with a non-top target for the first or second row lose.
    assert all(loose-mx+runner<best for _,mx,runner in positions[:2])
    return (U,V),best,loose,tuple(z[0] for z in positions[:2])+(t,),len(hits[0]&hits[1]),inside[t],tuple(positions)

def three_way_control():
    from itertools import combinations
    hit=[]
    for p,a,b in ROWS:
        X=[pow(3,1+2*x,p) for x in range(a)]
        Y=[pow(5,18*y,p) for y in range(b)]
        hit.append({i*2093+j for x,u in enumerate(X) for y,v in enumerate(Y)
                    if (u+v)%p==4 for i in range(x,2093,a)
                    for j in range(y,2093,b)})
    result=(tuple(map(len,hit)),tuple(len(A&B) for A,B in combinations(hit,2)),
            len(set.intersection(*hit)),len(set.union(*hit)))
    assert result==((13754,4225,7301),(26,22,6),1,25227)
    return result

if __name__=='__main__':
    for c,d in ((1,0),(0,3)):
        print(c,d,triple(c,d))
    print('Three-way positive intersection control:',three_way_control())
