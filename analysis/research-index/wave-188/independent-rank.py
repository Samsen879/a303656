from fractions import Fraction as F
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path

here=Path(__file__).resolve().parent
p=run_path(str(here/'sources/1889/predecessor-1885.py'))
E,S,BASE,pell,jac,W,Q,spec,stream=(p[k] for k in
    ('E','S','BASE','pell','jac','W','qset','spec','stream'))
P=prod(Q)
assert sha256(b''.join(stream)).hexdigest()=='5354ec4694f1758659221c4685c13aec201fc864f53310be42b870a5b527d563'
signed={tuple((E//q+(S//q)*t)%q for q in Q):t for t in range(P)}
assert len(signed)==P
zero=(0,)*len(Q)
axes=[zero]+[tuple(c if i==k else 0 for i in range(len(Q)))
              for k,q in enumerate(Q) for c in range(1,(q+1)//2)]

def first(start, period, t):
    return start+(t-start)%period
def representative(start,L,r,label):
    d=1<<L
    residue=signed[label]
    good=[t for t in range(residue,P*d,P) if
          min(L,((E+S*t)&-(E+S*t)).bit_length()-7)==r]
    assert len(good)==(1<<(L-1-r) if r<L else 1)
    return first(start,P*d,good[0])
def newbits(label):
    values=[]
    k=0
    for q,c in zip(Q,label):
        for _ in spec[q]:
            values.append((int.from_bytes(stream[k],'little')>>c)&1)
            k+=1
    return sum(v<<j for j,v in enumerate(values))

def rank(rows):
    basis={}
    for row in rows:
        while row:
            bit=row&-row
            if bit not in basis:
                basis[bit]=row
                break
            row^=basis[bit]
    return len(basis)

for L,start in ((0,317),(3,0),(3,10**20+19)):
    ds=[pell(64<<i)[0] for i in range(L)]
    labels=[zero]*L+axes
    ts=[representative(start,L,r,label) for r,label in
        zip(list(range(L))+[L]*len(axes),labels)]
    assert len(set(ts))==L+39 and min(ts)>=start and max(ts)<start+P*(1<<L)
    if (L,start)==(3,0):
        assert sha256(str(ts).encode()).hexdigest()=='820e8be3096b04e3b807e9966557a9be9fb141150f7b297166d50543b9d59de8'
    A=[]
    for j,(t,label) in enumerate(zip(ts,labels)):
        record=0
        for i,D in enumerate(ds):
            n=(E+S*t)%(256<<i)
            value=jac(W(pell(n,D)[1]),D)
            if i<=j:
                assert value==(-1 if i==j else 1)
                record|=(value<0)<<i
        b=BASE[1]//2
        assert jac(W(pell((E+S*t)%4,b)[1]),b)==-1
        A.append(record|(1<<L)|(newbits(label)<<(L+1)))
    assert rank(A)==L+39
    print('physical rank',L,start,rank(A),'first sample',ts[:4])

# Integer dynamic programming over the four projected affine budgets.
C=[1]*6
for q in Q:
    C=[max(C[b-a]*min(q,2*(a+1)) for a in range(min(b,q//2)+1))
       for b in range(6)]
options=[sum(F(C[5-j-(j<d)],2**j) for j in range(1,d+1))
         for d in range(1,6)]
assert max(options)==128
print('weighted projection values',C,'five-support density numerators',options)
