"""Three-candidate obstruction and a one-domain weighted 65-row replay."""
from collections import Counter
from itertools import combinations
from sys import argv

import joint64 as A

B,P,W=A.B,A.P,A.W
E0=(1,B.E10)
E6=(1,(1,2,5))
E14=(1,2,4,7)
D0=(1,A.D10)
D6=(1,1,2,2,2,5,5,5)
S=B.S|{179,283}

def old_obstruction(T,menus):
    cases=((1,0,E0),(1,6,E6),(1,14,E14))
    for n,targets in ((3322,(4,16,0)),(17063,(4,1,0))):
        assert (n%7,n%19,n%151)==targets
    assert (98%7,98%19)==(0,3)
    assert (B.label(1,0,7,0),B.label(1,0,19,2))==(4,16)
    assert (B.label(1,6,7,0),B.label(1,6,19,8))==(4,1)
    assert tuple(x for x in range(9) if B.label(1,6,7,x)!=4
                 and B.label(1,6,19,x)!=1)==(1,2,4,5,7)
    assert set(E6[1])<=set((1,2,4,5,7))
    assert tuple(x for x in range(9) if x!=5 and B.label(1,14,7,x)!=0
                 and B.label(1,14,19,x)!=3)==E14
    V=dict(menus[1,0])[E0]
    assert len(V)==15
    # A 65-set must use a view whose smallest possible charge is below budget.
    def headroom(D):
        b,w=T[1,0,D]
        return b-1-sum(sorted(w.values())[:65])
    assert tuple(D for D in V if headroom(D)>=0)==(D0,)
    assert headroom(D0)==1115145977
    b,w=T[1,0,D0]
    rows=sorted(w,key=lambda p:(w[p],p))
    G=set(rows)
    assert len(G)==80 and S<=G
    slack=headroom(D0)
    # To omit an inside row costs at least its replacement by row 66.
    must={p for p in rows[:65] if w[rows[65]]-w[p]>slack}
    # To insert an outside row costs at least its exchange with row 65.
    never={p for p in rows[65:] if w[p]-w[rows[64]]>slack}
    free=sorted(G-must-never)
    assert must==(B.S-{3187})|{179}
    assert (len(must),len(never),free)==(63,14,[167,283,3187])
    results=[]
    for pair in combinations(free,2):
        Q=must|set(pair)
        margins=tuple(max(B.margin(T,(c,d),D,Q)
                          for D in dict(menus[c,d])[E]) for c,d,E in cases)
        assert min(margins)<0
        results.append((pair,margins))
    assert results==[
        ((167,283),(169050392,-4355756053,-2829702720)),
        ((167,3187),(1115145978,110348937,-356722034)),
        ((283,3187),(323853476,-732674902,846073367))]
    return results

def redistribute(T,menus):
    assert set(D6)==set(E6[1]) and tuple(D6.count(x) for x in E6[1])==(2,3,3)
    labels=Counter(B.label(1,6+18*y,163,r+9*x)
                   for r in D6 for x in range(9) for y in range(3))
    assert sum(labels.values())==216 and max(labels.values())==6
    # Keep exactly the zero row-151 case. Its guard discounts rows 31 and 271.
    _,zero=A.case_tables(6,[(E6[1],(D6,))])
    T[1,6,(1,D6)]=zero[1,6,D6]
    menus[1,6]=[(E,V+((1,D6),) if E==E6 else V) for E,V in menus[1,6]]
    assert B.margin(T,(1,6),(1,D6),S)==8915178482

def main(dump=False):
    T,menus,_=A.build()
    results=old_obstruction(T,menus)
    assert len(S)==65 and P.W.SIX<=S
    assert (A.S-S,S-A.S)==({167},{3187,283})
    bad=[(p,E) for p,Bs in menus.items() for E,V in Bs
         if max(B.margin(T,p,D,S) for D in V)<=0]
    assert bad==[((1,6),E6)]
    redistribute(T,menus)
    rows=[(max((B.margin(T,p,D,S),D) for D in V),p,E)
          for p,Bs in menus.items() for E,V in Bs]
    assert len(rows)==287 and min(rows)==((228527166,None),(0,15),None)
    bound=B.excess(T,(1,0),dict(menus[1,0])[E0],66)
    assert bound==(3536490653,D0,56688605867,60225096520)
    missing=P.W.columns().keys()-S
    assert len(missing)==15 and max(missing)==523
    if dump:
        print('margin\tc\td\tdomain_or_target_case\tchosen_D')
        for (m,D),(c,d),E in rows:
            print(m,c,d,E,D,sep='\t')
    else:
        print('Old 65-row obstruction:',results)
        print('Weighted zero-case margin:',B.margin(T,(1,6),(1,D6),S))
        print('PASS: 65 rows; all 180 original branches covered by 287 leaves')
        print('Minimum margin:',min(rows))
        print('66 cheapest excess, D, budget, charge:',bound)

if __name__=='__main__':
    from sys import argv
    assert argv[1:] in ([],['--map'])
    main(dump=bool(argv[1:]))

