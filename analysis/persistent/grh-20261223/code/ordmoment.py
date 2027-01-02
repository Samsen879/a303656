"""Here: python3 -I -B -S code/ordmoment.py | cmp - code/receipts/ordmoment.txt"""
from collections import Counter
from functools import cache
from pathlib import Path
from math import gcd
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk
r=Path(__file__).parent/'receipts'
S=10**12
Z=10**8
def ends(i):
    if i<256:
        assert i%2
        return i,i
    t=i//128-1
    b=i%128+128
    return (b<<t)+1,((b+1)<<t)-1
def index(n):
    t=max(0,n.bit_length()-8)
    i=128*t+(n>>t)
    l,h=ends(i)
    assert l<=n<=h and l%2==h%2==1
    return i
@cache
def floorpow(n,a):
    v=S**10*n**a
    z=0
    for k in reversed(range((v.bit_length()+9)//10)):
        t=z+2**k
        if t**10<=v:z=t
    assert z**10<=v<(z+1)**10
    return z
def check(lo,hi):
    lines=list(csv.reader((r/f'ordmoment_{lo}_{hi}.csv').open()))
    older=list(csv.reader((r/f'axiscredit_{lo}_{hi}.csv').open()))
    assert lines[0]==older[0]
    counts={int(k):int(n) for k,n,*_ in older[1:] if k!='0'}
    assert sum(counts.values())==sum(map(int,lines[0][1:]))
    totals=Counter(); checked=Counter(); moment=Counter(); sub=Counter()
    for row in lines[1:]:
        j,q,i,*arr=map(int,row)
        assert q in [0,1] and len(arr)==3 and j in counts
        l,h=ends(i)
        assert index(l)==index(h)==i and 0<=max(arr[1:])<=arr[0]
        X=2**j
        if q==1:
            if h**3<=X:assert arr[1]==0
            if l**3>X:assert arr[1]==arr[0]
            if h*h*10000<=X//2:assert arr[2]==0
            if l*l*10000>X:assert arr[2]==arr[0]
        for t,c in enumerate(arr):
            totals[j,q,t]+=c
            assert (j,q,i,t) not in checked
            checked[j,q,i,t]=c
            for a in ([6,9] if q else [18,19,20]):
                moment[j,a,t,0]+=c*floorpow(l,a)
                moment[j,a,t,1]+=c*(floorpow(h,a)+1)
    for row in csv.reader((r/'sel.csv').open()):
        p,q,h,g=map(int,row)
        if not (lo<<31)<p<=(hi<<31):continue
        assert fk.is_inert(p) and fk.periods(p)==(h,g) and fk.top_prime(p)==q
        M=p//2;A=M//h;B=M//g;C=gcd(A,B);P=A*B
        j=p.bit_length()-1;X=1<<j
        assert M==h*A==g*B and M*C==P*gcd(h,g) and M%2
        for u,m in enumerate([C,P]):
            for t,c in enumerate([1,P**3>X,P**2*10000>M]):
                sub[j,u,index(m),t]+=c
    assert sum(v for (j,q,i,t),v in sub.items() if (q,t)==(0,0))==int(older[-1][1])
    assert sub<=checked
    print('blocks',lo,hi,'all',sum(counts.values()),'fibrekit',older[-1][1])
    print('j counts N big both; 1e8, lower upper: all C^1.9 C^2 P^.6 P^.9; big C^1.8 C^1.9 C^2 P^.6 P^.9 max(C^1.9,P^.6); both P^.6')
    for j,n in counts.items():
        assert n==totals[j,0,0] and all(totals[j,0,t]==totals[j,1,t] for t in range(3))
        v=2**j*S
        out=[]
        def append(a,b):
            assert a<=b
            out.extend([Z*a//v,(Z*b+v-1)//v])
        for t,exps in enumerate([[19,20,6,9],[18,19,20,6,9],[6]]):
            for a in exps:
                append(moment[j,a,t,0],moment[j,a,t,1])
            if t==1:
                append(max(moment[j,19,t,0],moment[j,6,t,0]),moment[j,19,t,1]+moment[j,6,t,1])
        print(j,*(totals[j,0,t] for t in range(3)),*out)
if __name__=='__main__':
    check(0,32)
    check(32,256)
