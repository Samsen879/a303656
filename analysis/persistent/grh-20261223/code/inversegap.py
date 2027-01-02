"""Here: bash code/inversegap.sh 40 101 ; python3 -I -B -S code/inversegap.py join 40"""
from pathlib import Path
from math import isqrt
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mainterm import fk
base=Path('code/receipts')
Y=1<<76
def check(path,j,c):
    z,*r,n=path.read_text().splitlines()
    b,u,w,l,h,N,p0,p1=z.split()
    assert b=='bounds' and (int(u),int(w))==(j,c)
    assert j in range(40,44) and c%2 and 101<=c<=143 and c**6<=1<<j
    lo=max(10000*c**3,((1<<(j-1))+c-1)//c)|1;hi=c**5-2
    assert (int(l),int(h),int(N),int(p0),int(p1))==(lo,hi,(hi-lo)//2+1,lo*c*2+1,hi*c*2+1)
    k,a,e,t=n.split()
    assert k=='total' and 0<=len(r)==int(t)<=int(e)<=int(a)<=int(N)
    counts=Counter()
    amount=mx=who=old=0
    for s in r:
        p=int(s);M=p>>1
        assert int(p0)<=p<=int(p1) and p>old and fk.is_inert(p) and M%c==0
        old=p;d=M//c
        assert lo<=d<=hi and pow(9,d,p)==pow(25,d,p)==1
        h,g=fk.periods(p)
        assert d%h==d%g==0
        if h!=d or g!=d:continue
        assert M<c**6 and d**6<M**5 and (h*g)**2>=10000*M**3
        counts[(p>>37)<<6]+=1
        f=isqrt(isqrt(isqrt((Y**8)//(d**7))))
        assert f**8*d**7<=Y**8<(f+1)**8*d**7
        amount+=f
        if f>mx:mx=f;who=p
    print('bounds',j,c,lo,hi,'odd',N,'prime',a,'9',e,'9,25',t)
    for i,v in sorted(counts.items()):print('cell',i,c,v)
    print('fee',j,c,counts.total(),amount,amount+counts.total(),mx+1,who)
def join(j):
    assert j in (40,41,42)
    a=1<<(j-30)
    g=Counter()
    lo=hi=mx=0
    for c in range(101,128,2):
        if not (1<<(j-1))<c**6<=1<<j:continue
        h,*r,t=(base/f'inversegap_{j}_{c}.txt').read_text().splitlines()
        assert h.startswith(f'bounds {j} {c} ')
        for v in r:
            b,i,k,z=v.split()
            assert b=='cell' and int(k)==c
            g[int(i),c]+=int(z)
        b,j1,c1,n,x,y,z,w=t.split()
        assert b=='fee' and int(j1)==j and int(c1)==c and int(n)==int(y)-int(x)
        assert int(n)==sum(v for (i,k),v in g.items() if k==c)
        lo+=int(x);hi+=int(y);mx=max(mx,int(z))
    v=Counter();head=None
    for r in (base/f'inverseview{a}.raw').read_text().splitlines():
        b,s,*t=r.split()
        if int(s)!=j:continue
        if b=='extra':
            i,k,c,m,u,w,d1,d2=map(int,t)
            assert k==i+64 and w==m-u
            v[i,c]+=w
        else:
            assert b=='window' and not head
            head=list(map(int,t))
    assert g==v and v.total()==head[4] and head[16]<=lo<=hi<=head[17] and 1000*mx<999*head[-1]
    def dec(x,y,r):
        return x*10**r//Y,(y*10**r+Y-1)//Y
    print('join',j,g.total(),len(v),'x1e18',*dec(lo,hi,18),'max',*dec(mx-1,mx,18))
    for i in (6,8,10):
        x=head[i]-head[16]+lo;y=head[i+1]-head[17]+hi
        assert head[i]<=x<=y<=head[i+1]
        print('x1e15',i,*dec(x,y,15))
    print('PASS')
if __name__=='__main__':
    if sys.argv[1]=='check':
        j,c=map(int,sys.argv[2:])
        check(Path(f'.work/inversegap_{j}_{c}.raw'),j,c)
    else:
        assert sys.argv[1]=='join'
        join(int(sys.argv[2]))
