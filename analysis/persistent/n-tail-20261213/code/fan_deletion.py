# python3 -I -B -S code/fan_deletion.py
"""Bound checks for simultaneous removal and local pressure tolerances."""
from decimal import Decimal,localcontext
from collections import Counter

C=Counter()
def run(x):
    with localcontext() as ctx:
        ctx.prec=70;ctx.Emax=2000000000;ctx.Emin=-ctx.Emax
        U=Decimal(10)**x;K=U**100000;D=U**1000000
        for B in [U**100/2,U**100]:
            for q in [U**8000,5*U**8000]:
                for u in [U**43000,5*U**43000]:
                    J=D/(q*B**3*U**20)
                    R=D*U**11/q
                    for s in (1,U**1004):
                        assert s*R/u<=D/(q*U**1000)
                        assert s*D*U**24501/u<=D/U**1000
                    b=D/(q*U**387)+D/(q*U**1000)+D/(q*U**6000)
                    h=D/U**77+2*D/U**1000+2*D/U**6000
                    assert b<J/200
                    assert h<=D/U**76
                    assert 2*B*D*U**21/(q*U**2000)<D/(q*U**1000)
                    assert D*U**21+R<2*J/4*q*U**2000
                    assert h+D/U**5000+D/U**90000+5*K<D/U**10
                    assert R/u<J/200
                    assert 80*B**3*2*J*4+6*K<D/U**19
                    assert 40*B**3*2*J*4*q+6*K<D/U**19
                    assert 4*J*q+D/U**90000+6*K+h<D/U**18
                    C['all cases']+=1
if __name__=='__main__':
    for x in (100,200,300):run(x)
    print(C)
