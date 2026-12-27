# Replay: python3 -I -B -S code/global_units.py
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,prod,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from newton_box import test,line
from kernel_packet import lattice,det,norm,clean,elt,fk
from rms_window import log

def cells(C):
    for X in list(range(1,151))+[2**j for j in [10,13,20,30,120]]:
        for a in range(1,min(X,10)+1):
            b=4*X//a
            h=1+501+36*X+8*X
            R=10**25*(a+b)**5*h
            assert 2*4*b*R<10**36*X**7
            C['radius']+=1
        depth=(10**37*X**7).bit_length()+2
        assert depth<=250*(X.bit_length())
        assert 2006**4*16*2000*depth<10**21*X.bit_length()
        C['depth']+=1
    C['line']=line()
    for t in [-5,-1,0,2,4]:
        for P in combinations(product(range(3),repeat=2),3):
            if test([(x+t*y,y) for x,y in P]):
                C['polygon']+=1

def pack(C):
    S=defaultdict(list)
    for p in fk.inert_primes(5,20000):
        S[lattice([p])].append(p)
    for (w,v),ps in S.items():
        W=max(map(abs,w))
        V=max(map(abs,v))
        D=abs(det(w,v))
        q=prod(ps)
        # q divides the two differences and any nontrivial short combination.
        assert gcd(clean(elt(w)),clean(elt(v)))%q==0
        T=q.bit_length()-1
        assert T*F(69,100)<6*min(W,V)
        assert W*V<=2*D
        for a,b in [(1,0),(0,1),(1,1),(1,-1),(3,4),(5,-1)]:
            u,r=(a*w[0]+b*v[0],a*w[1]+b*v[1])
            assert max(abs(u),abs(r))>=max(abs(a),abs(b))*D/F(2*max(W,V))
            assert pow(9,u,q)*pow(25,r,q)%q==1
            C['linear']+=1
        C['lattice']+=1
    for j in range(1,80):
        for K in [(1<<j),max(1,j*j),10**j]:
            s=(1+K.bit_length())
            A=8*10**24*(10**21*120000*(20+s)+5100)*2
            assert A<10**54*s
            C['costs']+=1
if __name__=='__main__':
    C=Counter()
    cells(C)
    pack(C)
    print(C)
