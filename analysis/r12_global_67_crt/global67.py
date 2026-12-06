"""Complete exact replay of the fixed 67-row set, using guard67."""
from collections import Counter
from itertools import product
from sys import argv

import native67
from joint66 import initial
from guard67 import A,B,C,P,M,W,S,ledger,check

CHANGES={
    (1,14):{(0,2,3,6):((0,2,3,6),8546743854)},
    (1,12):{(0,3,4,6):((0,3,4,6),2127672209),
            (0,3,4,7):((0,3,7),6413816275)},
    (1,6):{(1,2,5):((1,1,2,2,2,5,5,5),3179286159),
           (1,5,8):((1,4,5,5,5,8,8,8),10326367153),
           (1,2,7,8):((1,2,2,2,7,8,8,8),10429741946)},
}
NATIVE={
    ((1,14),(0,2,3,6)):(3,),
    ((1,12),(0,3,4,6)):(118,),
    ((1,12),(0,3,4,7)):(6,),
    ((1,6),(1,2,5)):(1,39,58,96,115),
    ((1,6),(1,5,8)):(3,22,60,79,117),
    ((1,6),(1,2,7,8)):(17,36,74,93,131),
}
DIRECT={5:85035465485,7:96353119446,17:96900929297}
SPECIAL6=set(CHANGES[1,6])
UNSPLIT={
    (1,5,8):((1,1,5,5,5,8,8,8),-2971243176),
    (1,2,7,8):((1,1,2,2,2,8,8,8),-2114602159),
}


def targets(phase,E):
    c,d=phase
    X=range(9)
    t7={B.label(c,d,7,x):x for x in range(3)}
    t19={B.label(c,d,19,x):x for x in X}
    assert (len(t7),len(t19))==(3,9)
    out=[]
    for n in range(133):
        u,v=n%7,n%19
        r,j=t7.get(u,0),t19.get(v,-1)
        D=tuple(x for x in X if x%3!=r and x!=j and x!=(4+2*d)%9)
        if d==6 and r==0:
            D={2:(1,5,8),5:(1,2,7,8),8:(1,2,5)}.get(j,D)
        if D==E:
            out.append(n)
    return tuple(out)


def replacement_rows():
    R,_,_=W.base()
    assert (R[7],R[19])==((3,1),(9,1))
    out={}
    for phase,opts in CHANGES.items():
        for E,(D,_) in opts.items():
            assert E in dict(M.branches(*phase))
            ts=targets(phase,E)
            assert ts==NATIVE[phase,E]
            assert all(B.label(*phase,7,x)!=n%7 and B.label(*phase,19,x)!=n%19
                       for n in ts for x in D)
        menu=[]
        for E,(D,_) in opts.items():
            V=(D,)
            if phase==(1,6) and E in UNSPLIT:
                old,_=UNSPLIT[E]
                assert Counter(x%3 for x in old)==Counter(x%3 for x in D)
                assert len(old)==len(D) and Counter(old)-Counter(D)=={1:1}
                V+=(old,)
            menu.append((E,V))
        packs=P.SPECIAL if phase==(1,6) else P.SUPPORT
        F0=ledger(phase,menu,packs)
        for E,(D,expect) in opts.items():
            m,driver=check(phase,D,F0[D])
            assert m==expect
            out[phase,E]=m
            print('guard',phase,E,D,m,driver,flush=True)
            if phase==(1,6) and E in UNSPLIT:
                old,negative=UNSPLIT[E]
                assert check(phase,old,F0[old])[0]==negative
                print('unsplit',E,negative,flush=True)
    return out


def direct_rows(phase):
    menu,T=A.refine_direct(phase)
    assert len(menu)==18
    costs={D:B.margin(T,phase,D,S) for D,_ in menu}
    actual=[]
    for u,v in product(range(7),range(19)):
        actual.append(max((m,D,u,v) for D,m in costs.items() if all(
            B.label(*phase,7,x)!=u and B.label(*phase,19,x)!=v for x in D)))
    assert min(costs.values())==min(actual)[0]==DIRECT[phase[1]]
    print('direct',phase,min(actual),flush=True)
    return [(m,phase,D) for D,m in costs.items()]


def finish(T,menu,guard):
    assert len(S)==67 and S==native67.S and W.SIX<=S<=W.columns().keys()
    assert all((z,E) in dict(menu[1,6]) for E in SPECIAL6 for z in (0,1))
    assert set(guard)=={(p,E) for p,opts in CHANGES.items() for E in opts}
    assert sum(map(len,menu.values()))==342
    assert len(menu[1,0])==76  # replaced by native67.main(True)
    rows=[]
    for phase,U in menu.items():
        if phase==(1,0):
            continue
        if phase[0]==1 and phase[1] in DIRECT:
            assert U==[(None,(None,))]
            rows.extend(direct_rows(phase))
            continue
        for E,V in U:
            if phase==(1,6) and any(E==(z,H) for H in SPECIAL6 for z in (0,1)):
                continue
            if (phase,E) in guard:
                m=guard[phase,E]
            else:
                m=max(B.margin(T,phase,D,S) for D in V)
            rows.append((m,phase,E))
    rows.extend((guard[(1,6),E],(1,6),E) for E in sorted(SPECIAL6))
    assert len(rows)==314
    failures=sorted(x for x in rows if x[0]<=0)
    print('failures:',failures,flush=True)
    print('minimum outside (1,0):',min(rows),flush=True)
    assert not failures and min(rows)==(8375768,(1,9),(0,3,6,7))
    E=(0,3,6,7)
    assert targets((1,9),E)==(123,)
    assert B.margin(T,(1,9),E,S)==8375768
    print('PASS: fixed 67; all 180 original branches, 333 replay leaves',flush=True)


if __name__=='__main__':
    assert not argv[1:]
    guard=replacement_rows()
    native67.main(True)
    T,menu=initial()
    finish(T,menu,guard)
