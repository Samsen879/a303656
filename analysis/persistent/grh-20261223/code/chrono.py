"""Here: python3 -I -B -S code/chrono.py > .work/chrono128.txt"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys,struct
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import read,total,exact,fk,band
from wide import R,cuts,prefix
from bill import merge

def one(i,q):
    fmt='<'+str(3+2*len(cuts))+'Q'
    s=next(t for t in range(len(cuts)-1) if cuts[t]<=q<cuts[t+1])
    with open(f'.work/p{i}.pack','rb') as f:
        v,l,h,*offsets=struct.unpack(fmt,f.read(struct.calcsize(fmt)))
        assert v==2026122601 and h==(i+1)*R
        f.seek(offsets[s]);data=iter(f.read(offsets[s+1]-offsets[s]))
    def readnum():
        x=0
        for k in range(0,49,7):
            a=next(data);x+=(a&127)<<k
            if a<128:return x
        raise ValueError
    t=1
    for v in data:
        if v>=128:
            t+=2*readnum()+2
            if t>q:break
            m=l//(4*t)
            v-=128
        m+=readnum()
        A,B=v%11,v//11
        if A==10:A+=readnum()
        if B==10:B+=readnum()
        if t==q:
            p=(4*m+2)*t+1
            assert l<p<h and p%4==3 and not (p//2)%(2*A+1) and not (p//2)%(2*B+1)
            yield p,t,p//2//(2*A+1),p//2//(2*B+1)

def blocks():
    cells={};D={}
    for p in Path('code/receipts').glob('fee128_*_*.csv'):
        _,_,a,b=read(p)
        merge(cells,a);merge(D,b)
    assert total(cells)[0]==285236105247603 and total(D)[0]==5432816255
    # First merge the two halves of (2^31,2^32].
    n=defaultdict(int);tab=defaultdict(lambda:[0,F(),F()])
    j=lambda i:23+i-(i>=9)
    for (_,b),(v,x,y) in D.items():n[j(b)]+=v
    for (k,a,b,_),(v,x,y) in cells.items():
        r=tab[k,j(a),j(b)];r[0]+=v;r[1]+=x;r[2]+=y
    before=total(tab)
    S=10**32
    for p in (5415470351,8705089891):
        q=fk.top_prime(p);k=band(q)
        a=p,q,*fk.periods(p)
        J=p.bit_length()-1
        n[31]-=1;n[J]+=1
        count=diag=0
        for i in range(1<<(J-30)):
            for b in one(i,q):
                z=b[0]
                l=z.bit_length()-1
                same=p==z
                assert l<=J and (not same or b==a)
                diag+=same
                assert same or j(prefix(z))==l
                src=tab[k,min(31,j(prefix(z))),max(31,j(prefix(z)))]
                dst=tab[k,l,J]
                r=1 if same else 2
                v=int(exact(a,b)*S)
                src[0]-=r;src[1]-=F((v+1)*r,S);src[2]-=F(v*r,S)
                dst[0]+=r;dst[1]+=F(v*r,S);dst[2]+=F((v+1)*r,S)
                count+=r
        assert diag==1
        print('move',p,q,31,'to',J,'ordered',count)
    after=total(tab)
    assert before[0]==after[0] and before[1]>=after[1] and before[2]<=after[2]
    assert sum(n.values())==5432816255
    for v,x,y in tab.values():assert v>=0 and x<=y and (x>=0 or v==0)
    print('j labels terms total lo hi inner lo hi both cross lo hi ; by top lower and upper all x1e18')
    def inter(t):return [int(t[1]*10**18),ceil(t[2]*10**18)]
    seq=[]
    for i in range(23,38):
        z=total(tab,lambda k:k[2]==i)
        u=total(tab,lambda k:k[2]==i==k[1])
        v=total(tab,lambda k:k[2]==i and k[1]<i)
        col=[total(tab,lambda k:k[2]==i and k[0]==s) for s in range(6)]
        print(i,n[i],z[0],*inter(z),*inter(u),*inter(v),*(s for c in col for s in inter(c)))
        if i>=31:seq.append((z,col[3],col[4],col[5]))
    for x,y in zip(seq,seq[1:]):
        for i in (0,1):assert x[i][1]>y[i][2]
        for i in (2,3):assert x[i][2]<y[i][1]
    print('strict j=31..37 total and 101..997 decrease, 1009..9973 and >=10007 increase')
if __name__=='__main__':blocks()
