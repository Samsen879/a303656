"""Rebuild seven inherited and two guarded deficits for the same row set."""
from inspect import getsource
from types import SimpleNamespace

from global67 import targets
from transport9 import G,P,S,column

B,C,M=G.B,G.C,G.M
PROBES={
    (1,12):{(3,4,6,7):(-5038724686,(3,6,7)),
            (0,4,6,7):(-3739055909,(0,6,7))},
    (0,17):{None:(-2420556162,None)},
    (0,7):{None:(-2331097029,None)},
    (0,5):{None:(-2256346491,None)},
    (1,6):{(1,3,4,6):(-1223060869,(1,3,6)),
           (0,1,4,6):(-108822464,(0,1,6))},
}

def probe():
    for phase,expected in PROBES.items():
        V=dict(M.branches(*phase))
        menu=[(e,V[e]) for e in expected]
        if phase==(1,6):
            table=C.refined(phase,menu)
        else:
            old=C.scores_for(phase,menu)
            env=dict(vars(P),M=SimpleNamespace(branches=lambda c,d:menu))
            exec(getsource(P.improved),env)
            table=dict(env['improved'](old,keys=[phase]))
        for e,v in menu:
            m,D=max((B.margin(table,phase,d,S),d) for d in v)
            assert (m,D)==expected[e]
            ns=targets(phase,e) if e is not None else None
            assert e is None or ns
            if ns:
                assert all((pow(3,phase[0]+2*x,7)+pow(5,phase[1],7))%7!=n%7
                           and (pow(3,phase[0]+2*x,19)+pow(5,phase[1],19))%19!=n%19
                           for n in ns for x in e)
            print(phase,e,ns,D,m,flush=True)

def guarded():
    for phase,e,n,expect in (
        ((1,14),(0,2,3,6),3,(-6115057923,(10,14,51))),
        ((1,12),(0,3,4,6),118,(-2513531344,(6,0,0))),
    ):
        assert targets(phase,e)==(n,)
        assert all((pow(3,phase[0]+2*x,7)+pow(5,phase[1],7))%7!=n%7
                   and (pow(3,phase[0]+2*x,19)+pow(5,phase[1],19))%19!=n%19
                   for x in e)
        frozen=G.ledger(phase,[(e,(e,))],P.SUPPORT)[e]
        hit=min((m,s) for s,m in column(phase,e,frozen,S))
        assert hit==expect
        print('guarded',phase,e,n,hit,flush=True)

if __name__=='__main__':
    probe()
    guarded()
