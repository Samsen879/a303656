"""Six complementary domains on the frozen parent for three c=0 phases."""
from inspect import getsource
from itertools import combinations, product
from math import gcd,prod
from types import SimpleNamespace

from transport9 import G,P,S,W
A,B,C,M=G.A,G.B,G.C,G.M

ORDER=((0,5),(0,7),(0,17))
OLD=(-2256346491,-2331097029,-2420556162)
MINIMA=(12201159164,28431930419,28225137304)
MONO=(-57090111537,-10742601092,-4767524832)
X=tuple(range(9))
ORB=tuple(tuple(sorted((r+s*x)%9 for x in (1,2,4)))
          for r in range(3) for s in (1,-1))
SINGLES=tuple(D for r in range(3)
              for k in (1,2,3)
              for D in combinations(tuple(x for x in X if x%3==r),k))


def label(p,d,x,y=0):
    return (pow(9,x,p)+pow(5,d+18*y,p))%p


def sign_control():
    # Odd x mod 5 and mod 203 are independently read; parity is chosen later.
    assert gcd(5,203)==gcd(9,5*203)==1
    H={pow(81,x,841) for x in range(203)}
    assert len(H)==203 and H=={pow(5,18*y,841) for y in range(203)}
    U={pow(81,x,25) for x in range(5)}
    assert len(U)==5 and not U&{(-u)%25 for u in U}
    assert pow(9,203,841)==840 and pow(9,5,25)==24
    assert pow(5,203,841)==840 and pow(5,18,25)==0
    assert pow(5,18*203,841)==1
    for c,d in ORDER:
        assert c==0 and {pow(5,d,841)*y%841 for y in H}=={(-h)%841 for h in H}
        assert sum(label(841,d,2*x,y)==0
                   for x,y in product(range(203),repeat=2))==203
        assert label(25,d,0,1)==1 and label(25,d,5,1)==24
        assert W.sign_counts()[c,d]==203
    assert P.mask(5*7*29,tuple(map(prod,P.REFINED)))==50
    assert all(m%(5*7*29) for m in tuple(map(prod,P.REFINED)))
    print('sign 203/(5*203^2); attainer targets 24 mod 25 and 0 mod 841',
          flush=True)


def compute(phase,V):
    menu=[(None,V)]
    old=C.scores_for(phase,menu)
    env=dict(vars(P),M=SimpleNamespace(branches=lambda c,d:menu))
    exec(getsource(P.improved),env)
    T=dict(env['improved'](old,keys=[phase]))
    return {D:B.margin(T,phase,D,S) for D in V}


def coverage(d,cost):
    assert len(set(ORB))==6
    assert all(set(ORB[2*r]).isdisjoint(ORB[2*r+1]) and
               set(ORB[2*r]+ORB[2*r+1])=={x for x in X if x%3!=r}
               for r in range(3))
    assert all(pow(5,18,p)==1 for p in (7,19))
    a={label(7,d,x):x for x in range(3)}
    b={label(19,d,x):x for x in X}
    assert len(a)==3 and len(b)==9
    assert all(label(7,d,x)==label(7,d,x%3) for x in X)
    rows=[]
    forced=set()
    for n in range(133):
        r,j=a.get(n%7,0),b.get(n%19,-1)
        subset=ORB[2*r:2*r+2]
        usable=[D for D in subset if j not in D]
        assert usable and all(label(7,d,x)!=n%7 and label(19,d,x)!=n%19
                              for D in usable for x in D)
        actual=[D for D in ORB if all(label(7,d,x)!=n%7 and
                                       label(19,d,x)!=n%19 for x in D)]
        assert set(usable)<=set(actual)
        if len(actual)==1:
            forced.add(actual[0])
        m,D=max((cost[D],D) for D in actual)
        rows.append((m,n,D))
    assert forced==set(ORB)
    return min(rows)


def main():
    sign_control()
    assert len(S)==68 and S==G.S|{223} and W.SIX<=S<=W.columns().keys()
    R,_,_=W.base()
    assert (R[7],R[19])==((3,1),(9,1))
    for phase,old,m,mono in zip(ORDER,OLD,MINIMA,MONO,strict=True):
        assert M.branches(*phase)==[(None,(None,))]
        before=compute(phase,(None,))[None]
        assert before==old
        cost=compute(phase,ORB+SINGLES)
        root=coverage(phase[1],cost)
        assert root[0]==m==min(cost[D] for D in ORB)
        assert max(cost[D] for D in SINGLES)==mono<0
        print(phase,'inherited',before,'worst native',root,
              'best one-class law',mono,flush=True)
        print('orbit margins',tuple(cost[D] for D in ORB),flush=True)
    print('PASS: three phases, 399 native pairs, fixed 68, six shared domains',
          flush=True)

if __name__=='__main__':
    main()
