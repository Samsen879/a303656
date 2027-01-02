"""Here: python3 -I -B -S code/sharedsample.py .work/rare0_256.pack"""
from collections import Counter
from fractions import Fraction as F
from itertools import groupby
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,divisors,fk
from rarecheck import packed

def checkharm(d,x,cs):
    # Nonuniform mass on all divisors, shared by every C in this group.
    u=sorted(set(a for c in cs for a in divisors(c)))
    prob={k:F(2*i+1,len(u)**2) for i,k in enumerate(u)}
    A=sum(max(y*prob[y] for y in divisors(c))/c**2 for c in cs)
    H=sum(prob[y]*sum(F(y,c*c) for c in cs if c%y==0) for y in u)
    assert A<=H<=F(2*d*(x.bit_length()-1),x)

def main(path):
    rows=[]; tot=Counter(); out={j:Counter() for j in range(23,39)}
    powers={c:fac(c) for c in range(33,4096,2)}
    for p,a,b,q in packed(path):
        d0=gcd(a,b);D=(p-1)//(2*d0)
        assert 32<d0<2**20 and D%q==0
        if d0 not in powers:powers[d0]=fac(d0)
        j=p.bit_length()-1
        rows.append((j<<64)+(D<<20)+d0)
        tab=out[j]
        tab['all']+=1
        v=powers[d0]
        B=prod(l**e for l,e in v.items() if D%l==0)
        tab['shared']+=B>1
        tab['mult']+=D%B!=0
        tab['large shared']+=B**3>=d0
        tab['many']+=sum(D%l==0 for l in v)>=2
        big=[l for l in v if l**6>=1<<j]
        tab['large']+=bool(big)
        tab['overlap']+=any(D%l==0 for l in big)
        if big:
            tab['pole']+=int(q*q*(1<<j)>d0**4)
    assert len(rows)==3242249
    rows.sort();examples=[]
    for g,t in groupby(rows,key=lambda n:n>>20):
        cs=[k%(1<<20) for k in t]
        if len(cs)<2:continue
        D=g%(1<<44);j=g>>44;X=1<<j
        assert len(cs)==len(set(cs))
        checkharm(D,X,cs)
        qs=[];large=[]
        for C in cs:
            p=2*D*C+1
            assert fk.is_inert(p) and X<p<2*X and lcm(*fk.periods(p))==D
            q=fk.top_prime(p)
            Q=q**fac(D)[q];qs.append(Q)
            if max(powers[C])**6>=X:large.append(C)
        assert len(set(qs))==1
        tab=out[j];tab['groups']+=1;tab['pairs']+=len(cs)*(len(cs)-1)//2
        tab['dual']+=len(large)*(len(large)-1)//2
        tab['dup']+=len(large)-len(set(max(powers[c]) for c in large))
        tab['shared pair']+=sum(gcd(c,D)>1 for c in cs)>=2
        if len(examples)<4 and len(large)>1:examples.append((j,D,qs[0],large))
    names='all shared mult large_shared many large overlap pole groups pairs dual dup shared_pair'.split()
    print('j',*names)
    for j,row in out.items():
        print(j,*(row[k.replace('_',' ')] for k in names))
        tot.update(row)
    print('total',*(tot[k.replace('_',' ')] for k in names))
    print('first examples j,D,Q,C in large',examples)
    assert tot['groups'] and tot['pairs'] and tot['dual']
    print('PASS')
if __name__=='__main__':main(sys.argv[1])
