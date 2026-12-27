# Replay: python3 -I -B -S code/scale_boxes.py
from collections import Counter,defaultdict
from math import comb,prod,gcd,lcm
from fractions import Fraction as F
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_index import tri
from jet_height import kernel
from log_dilation import basis

def g(n):
    return gcd(9**n-1,25**n-1)

def boxes(D,S,L,C):
    N=D[0]*L[0]
    assert all(n*d==N for n,d in zip(L,D))
    bins=defaultdict(list)
    touched=defaultdict(set)
    T=sum(D)
    for u in product(*(tri(d) for d in D)):
        x,y=[sum(v[j]*l for v,l in zip(u,L))//N for j in range(2)]
        bins[x,y].append(u)
        for i,s in enumerate(S):
            for e in tri(s-1):
                touched[i,e,u[:i]+u[i+1:]].add((x,y))
    assert all(len(v)<=4 for v in touched.values())
    C['boxes']+=len(bins)
    C['touch']+=len(touched)
    for (x,y),U in bins.items():
        R=[]
        for (i,(a,b),rest),v in touched.items():
            if (x,y) not in v:continue
            row=[int(u[:i]+u[i+1:]==rest)*comb(u[i][0],a)*comb(u[i][1],b) for u in U]
            assert sum(row)<=6**T
            R.append(row)
        if not R:continue
        for vec in list(kernel(basis(R)))[:2]:
            assert any(vec)
            norm=sum(map(abs,vec))
            for e in product(*(tri(min(2,d)) for d in D)):
                if sum((a+b)*l for (a,b),l in zip(e,L))>=N:continue
                z=sum(q*prod(comb(a,h)*comb(b,j)*9**(a*l)*25**(b*l)
                             for (a,b),(h,j),l in zip(u,e,L)) for q,u in zip(vec,U))
                common=9**(x*N)*25**(y*N)
                M=prod(g(l)**max(0,s-a-b) for (a,b),s,l in zip(e,S,L))
                assert z%(M*common)==0
                assert abs(z)<=common*norm*2**T*225**N
                C['jets']+=1
                if z and sum(a+b<s for (a,b),s in zip(e,S))>=2:
                    C['joint']+=1

def bounds(C):
    # Scaled floor and bin ratios, independent of the chosen G.
    for k in [1,2,3,10,100,500]:
        w=[j+1 for j in range(k)]
        sq=sum(x*x for x in w)
        for base in [12,18,24,120]:
            D=[base*sq+j**2 for j in range(k)]
            from math import isqrt
            S=[isqrt((d*x)**2//(9*sq)) for d,x in zip(D,w)]
            assert all(25*s*s*sq>=d*d*x*x for d,x,s in zip(D,w,S))
            assert 4*sum(F(s*(s+1),(d+1)*(d+2)) for d,s in zip(D,S))<=F(5,9)
            C['ratios']+=1
    assert 18**2*3*10**7<27**7 and 25**69>9**100
    assert 225**100<25**(200-69+50) # 8/3 - .69 > 1.81
    assert 8*10**61*(1+7+20)<10**66
    assert 61*74*101*800<6*10**6*69
    for k in list(range(100,10000))+[10**i for i in [5,8,12,24]]:
        m=2*k
        a=2*m**3*(m+1)
        # ln 2 > .69. Work in bit length bounds to avoid constructing a^m.
        nbits=m.bit_length()
        bands=1+220+3*nbits+4*m*a.bit_length()+(k-1)*(1+4*a.bit_length())
        assert bands<=74*k*(nbits-1)
        C['covers']+=1
    bits=[(g(n)-1).bit_length() for n in range(1,4001)]
    for j in range(1,2001):
        count=sum(x*j>=4*n for n,x in enumerate(bits,1))
        assert count<=6000000*j**6*F(69,100)*((2*j).bit_length()-1)
        C['global_samples']+=1
    assert sum(F(x,4*n)**7 for n,x in enumerate(bits,1))<1
    C['gcds']=len(bits)
if __name__=='__main__':
    C=Counter()
    for d in [(3,2),(4,2),(3,3),(5,2),(4,3),(2,1,1)]:
        for s in [(1,)*len(d),(2,)+(1,)*(len(d)-1)]:
            for mul in [1,3]:
                boxes(d,s,[mul*lcm(*d)//x for x in d],C)
    bounds(C)
    print(C)
