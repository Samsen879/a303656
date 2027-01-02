"""Here: python3 -I -B -S code/allowance.py"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tranches import split,price,small,large,mult,sqhi
from complement import loglo,loghi,fk
import bandprice
from moments import logbounds
from functools import lru_cache
levels=(18,54,52,84,92,100,110,120,138,150,165,178,190,210,235,247,245,230,195,154,0,0,0)
caps=(1423,2639,3352,215,254,238,236,340,283,274,367,548,571,1587,1304,1776,2231,2775,1208,362,60,3,1)
endpoints=(*small,*[2**b for b in large[:-1]],None)
def primary():
    tab=[];u=1<<72
    prev=3
    ps=fk.primes_upto(2**18)[1:]
    log2=loglo(2)
    for t in small:
        v=0
        for q in ps:
            if prev<=q<t:
                low=F((q**256).bit_length()-1,256)*log2
                v+=ceil(F(u,q)/low**2)
        tab.append(F(v,u));prev=t
    for t in endpoints[len(small):]:
        lo=loglo(prev)
        tab.append(1/(prev*lo**2)+1/(2*lo)-(1/(2*loghi(t)) if t else F()))
        prev=t
    assert sum(tab)<1
    return tuple(F(3,2048)*sqhi(s) for s in tab)

@lru_cache(None)
def price_bounds():
    z=split()
    f=tuple(sqhi(m*m*price(row,b)) for m,row,b in zip(mult,z,levels))
    g=primary()
    assert len(endpoints)==len(f)==len(g)==len(caps)==23
    assert tuple(ceil(10**6*t) for t in f)==caps
    assert sum((x+y)**2 for x,y in zip(f,g))<F('.007297677')**2
    return f,g

def rational_mask(B):
    assert B>=15
    X0=F(693,1000)*2**B
    L=F(693*B-367,1000)
    s=F('.694')/(L-3*logbounds(L,12)[1])
    eps=(42+12*(F('.694')*B+1))/X0+2*s*(5+L)/L**3
    return s,eps

def test():
    assert loglo(2)>F('.693') and loglo(F('.693'))>F('-.367') and loghi(2)<F('.694')
    assert F('.693')*15-F('.367')>10 and F('.693')*262-F('.367')>180
    assert F(2,25*3**25)*F(9,8)<F(1,10**12)
    assert F('.694')/(F('9.99999999997')-3*loghi(10))<F('.23')
    assert F('.693')*2**51>10**15 and F(3,13)-F(3,40000)>F('.23069')
    assert loghi(10**15+1)<F('.00031')*10**15
    u,v=rational_mask(15)
    assert u<F('.23') and v<F('.02') and u>0 and v>0
    for B in range(15,1000):
        S,E=rational_mask(B)
        assert 0<S<=u and 0<E<=v
        u,v=S,E
    print('first, last rational tests',*[float(x) for B in (15,262,999) for x in rational_mask(B)],flush=True)
    X=bandprice.read()
    z=bandprice.value(*bandprice.fees(X,0,1152,26,64,F('.18')))
    assert z<F('.001053')
    print('1152 norm',float(z),flush=True)
    a=F(1053+187+132+69+200,10**6)+F(1,10**13)+F(1,10**17)
    assert a<F('.001642')
    print('scalar allowance',float(a),flush=True)

def quota():
    f,g=price_bounds()
    print('q-end b lambda F*1e6 V*1e9 sum*1e9')
    for i,end in enumerate([*small,*['2^%d'%k for k in large[:-1]],'inf']):
        print(end,levels[i],mult[i],caps[i],ceil(g[i]*10**9),ceil((f[i]+g[i])*10**9))
    print('norms*1e9',*(ceil(10**9*sqhi(sum(v*v for v in a))) for a in (f,g,tuple(x+y for x,y in zip(f,g)))))
if __name__=='__main__':test();quota()
