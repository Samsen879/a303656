"""Here after pastfixed.sh 32768 and oldshift.sh 4999: python3 -I -B -S code/oldparam.py"""
from bisect import bisect_left
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from combinedparam import cuts,sigma
which=[0,1,1,2,2,2,3,3,4,4,5,6,6,0,0,0,0,0,0]
def take(p):
    return which[bisect_left(cuts,p)]
def scan():
    from pastfixed import scale,V,src,root
    from fixedcaps import table
    fixed=table(root/'pastfixed.txt')
    assert len(fixed)==17
    ledger=[[0]*10 for x in fixed]
    inp=iter(csv.reader(open('.work/past.csv')))
    next(inp)
    orig=src('pastfixed_32768')
    cap=src('pastorient')
    groups=0
    for t in csv.reader(open(root/'oldshift_4999.csv')):
        q,n,a,b,*stars=map(int,t)
        s,e,h,point,sq=map(int,next(inp))
        f=next(orig);g=next(cap)
        assert (s,e)==(q,n)==f[:2] and a==f[4] and g[:3]==(q,n,1)
        assert len(stars)==7 and stars[0]>=a>=b>=0 and all(i>=j>=0 for i,j in zip(stars,stars[1:]))
        old=min(sq<<88,g[10],g[15],ceil(F(V*a,scale)))
        assert 0<old<point*point*2**28
        j=bisect_left(cuts,q)
        assert 1<=j<=12 and h==e*e
        z=ledger[j-1]
        z[0]+=n;z[1]+=h;z[2]+=old
        for i in range(7):
            z[i+3]+=min(old,ceil(F(V*min(stars[i],b if i==1 else a),scale)))
        groups+=1
    assert next(orig)[0]>4999 and groups==658
    print('groups',groups,'labels',sum(z[0] for z in ledger),'ordered',sum(z[1] for z in ledger))
    print('lo hi k old price; retained upper at k=0..6, denominator 2^148')
    A=B=F(0)
    for idx,r in enumerate(fixed[:12]):
        l,h,labels,cnt=r[:4]
        z=ledger[idx]
        assert z[:4]==[labels,cnt,r[8],r[8]]
        assert l==cuts[idx] and h==cuts[idx+1] and take(l+1)==take(h)
        k=take(h)
        print(l,h,k,*z[2:])
        A+=F(sigma(h)*r[8],V)
        B+=F(sigma(h)*z[3+k],V)
    print('first 12 x1e15 old up, new up, saved down',ceil(A*10**15),ceil(B*10**15),int((A-B)*10**15))
def replace(fixed,price):
    rows=(Path('code/receipts/oldparam.txt')).read_text().splitlines()
    assert len(rows)==15
    fixed=[list(t) for t in fixed]
    price=[list(t) for t in price]
    for t,w,r in zip(fixed[:12],price[:12],rows[2:-1],strict=True):
        l,h,k,a,*b=map(int,r.split())
        assert [l,h]==t[:2]==w[:2] and k==take(h) and t[8]==a==b[0] and 0<=b[k]<=a
        t[8]=b[k]
        w[6]=min(w[6],b[k])
    return fixed,price
if __name__=='__main__':scan()
