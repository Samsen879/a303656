"""Here after qbench and qmask (DISJOINT §8.10): python3 -I -B -S code/qwide7.py | cmp - code/receipts/qwide7.txt"""
from pathlib import Path
from math import isqrt,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac
from qmask import pilot
from qgrant import read
s='4_16_999979_1000001.txt'
u=4<<30;v=16<<30
primes=fk.primes_upto(max(1000001,isqrt(2*v+1)))
top=[q for q in primes if 999979<=q<1000001]
assert top==[999979,999983]
assert len(primes)==78498 and sum(500001<=q<700001 for q in primes)==15005 and sum(700001<=q<1000001 for q in primes)==21955
assert 2048*1000001<2**32 and 1000001*2**36<2**56
lines=(Path('.work')/('qbench_'+s)).read_text().splitlines()
data=[tuple(map(int,r.split()))for r in lines[:-2]]
assert len(set(data))==len(data)
actual=set(data)
small=allq=0
for q in top:
    l=u//q+1;r=(v-1)//q+1
    good=bytearray(b'\1')*(r-l)
    # Sieve p directly by its least possible divisor, independent of the factor recursion.
    for t in primes:
        if t in (2,q):continue
        a=(-pow(2*q,-1,t)-l)%t
        if a<len(good):good[a::t]=bytes(1+(len(good)-1-a)//t)
    for y in range(l|1,r,2):
        if not good[y-l] or max(fac(y))>q:continue
        p=2*q*y+1
        m=(p-1)//2
        h,g=fk.periods(p)
        d=lcm(h,g)
        if d*d<=p:small+=1;continue
        if d%q==0:
            actual.remove((p,q,m//d,d));allq+=1
assert not actual
print('top',*top,'checked',allq,'small D',small)
pilot(s)
from qmask import get
from hashlib import sha256
def parts(l,r):
    c=[4,6,8,10,12,14,16]
    name=f'4_16_{l}_{r}.txt'
    path=Path('.work/qgrant_'+name)
    mat=Path('.work/qmask_'+name)
    print('rows',l,r,sha256(path.read_bytes()).hexdigest(),sha256(mat.read_bytes()).hexdigest())
    rows=read(path)
    n,k,V=get(mat,list(zip(c,c[1:])))
    lines=path.read_text().splitlines()
    checksum=list(map(int,lines[1].split()[1:]))
    end=list(map(int,lines[-1].split()[1:]))
    return checksum+end[:-1]+[n,k]+sum(V,[]),rows,end[-1]
group=[q for q in primes if q>=992917]
assert len(group)==512
cuts=[*group[::64],1000001]
big,rows,cost=parts(cuts[0],cuts[-1])
slices=[parts(l,r)for l,r in zip(cuts,cuts[1:])]
check=list(map(sum,zip(*(v[0] for v in slices))))
check[7]%=2**64
assert check==big
delta=cost-sum(v[-1] for v in slices)
assert 0<=delta<=6*128*7
def span(n):
    return (1<<max(0,n.bit_length()-18))-1
n=0
for j,(a,b,c,V) in enumerate(rows):
    other=[v[1][j]for v in slices]
    assert [a,b,c]==list(map(sum,zip(*(u[:3]for u in other))))
    for s,w in zip(V,zip(*(u[3]for u in other)),strict=True):
        # Both encodings enclose the same integral sum before final rounding.
        assert sum(w)<=s+span(s) and s<=sum(t+span(t) for t in w)+7
        n+=1
assert n==6*128
print('packets',len(slices),'stats mask scalars',len(big),'rounded entries',n,'sum rounding gain',delta)
print('PASS')
