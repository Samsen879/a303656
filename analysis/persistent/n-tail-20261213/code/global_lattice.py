# Replay: python3 -I -B -S code/global_lattice.py
from collections import Counter,defaultdict
from itertools import product,combinations
from math import comb, prod,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_height import kernel
from log_dilation import basis
from kernel_packet import lattice,fk
def box(ps,C):
    e=[v for p in ps for v in lattice([p])]
    sizes=[max(map(abs,v)) for v in e]
    N=lcm(*sizes)
    d=[N//x for x in sizes]
    if prod(x+1 for x in d)>500:return
    C['tests']+=1
    C['unequal']+=any(d[j]!=d[j+1] for j in range(0,len(d),2))
    B=defaultdict(dict)
    touched=defaultdict(set)
    for u in product(*(range(t+1) for t in d)):
        ns=[sum(u[i]*v[j] for i,v in enumerate(e)) for j in [0,1]]
        key=tuple(x//N for x in ns)
        B[key][u]=9**(ns[0]%N)*25**(ns[1]%N)
        for j in range(0,len(d),2):
            touched[j,u[:j]+u[j+2:]].add(key)
    assert all(len(v)<=9 for v in touched.values())
    C['bins']+=len(B)
    C['touch']+=len(touched)
    for key,b in B.items():
        if len(b)>90:continue
        rows=[]
        for (j,s),Q in touched.items():
            if key in Q:
                rows.append([int(u[:j]+u[j+2:]==s) for u in b])
        for y in list(kernel(basis(rows)))[:3]:
            assert any(y)
            for r in product(range(2),repeat=len(d)):
                if sum(x*z for x,z in zip(sizes,r))>=N:continue
                a=sum(c*value*prod(comb(x,z) for x,z in zip(u,r))
                      for c,(u,value) in zip(y,b.items()))
                D=prod(p for i,p in enumerate(ps) if r[2*i]+r[2*i+1]==0)
                assert a%D==0
                assert abs(a)<=sum(map(abs,y))*2**sum(d)*225**N
                C['jets']+=1
                if a and D>1:C['nonzero']+=1
                if min(key)<0:C['negative']+=1

def check(C):
    for r in list(range(1,2501))+[10**n for n in range(5,120,2)]:
        k=30000*r*r
        m=2*k
        a=2*m**3*(m+1)
        Ln=m.bit_length()-1
        a0=a.bit_length()
        W=134+12*(Ln+1)+6*m*a0
        bands=1+2*((6*r).bit_length()+W)+k*(1+2*(k.bit_length()+4*a0))
        assert bands<=100*m*Ln
        assert 10**25*(2*k)**5*20*m**4*10<10**40*m**12
        assert m<=60002*r*r and Ln<=16*r.bit_length()
        C['params']+=1
    for k in range(1,500):
        x=1<<(k-1)
        assert 100**4*(8+k)**4<=10**12*x
        C['small']+=1
    assert 100*60002*16*10**56<10**65
    assert 9*2*3<6**3
    for k in (1,2,3,5,20):
        for l in range(4,20):
            # multiplicities floor(x) with x>=4
            assert 5*l>=4*(l+1)
            assert 9*k*l*l<=k*(6*l)**2//4
            C['ratio']+=1

if __name__=='__main__':
    C=Counter()
    for ps in combinations(fk.inert_primes(5,80),2):
        box(ps,C)
    check(C)
    print(C)
